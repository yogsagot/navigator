"""A project's files as a tree: the left side of ``ProjectWindow`` (a departure).

DOS Navigator had no projects.  This is :class:`~navml.widgets.dialog.tree_view.TreeView`
rooted at the project's folder -- on the disk or on any drive -- with its
files as leaves after its directories, each kind by name, case folded, as
:func:`~navigator.widgets.tree.directory_tree.directory_tree.list_place` lists
them.  A branch is read on a thread when it is opened, and whether an
unopened one holds anything is probed on one.

Enter or a double click on a file emits :class:`ChosenEvent`, for the window
to open it in a tab; on a directory it opens or closes the branch.  Ctrl+R
reads the tree again, keeping open what was open and the cursor where it
was; Ctrl+H lists dot-files or not.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navkit.reactive import computed

from navml.widgets.dialog.tree_view import ChosenEvent, TreeNode, TreeView
from navml.widgets.menu.context_menu import ContextMenu, ContextMenuHost
from navigator.widgets.manager.commands import Rescan, ToggleHidden
from navigator.widgets.tree.directory_tree.directory_tree import _listed, list_place


def _entries(node: TreeNode) -> list[TreeNode]:
    """A directory's directories, then its files (on a thread)."""
    place: Any = node.data
    hidden: bool = node.show_hidden
    return [project_node(place / name, name, directory=is_dir, hidden=hidden)
            for name, is_dir in list_place(place, hidden, files=True)]


def _has_entries(node: TreeNode) -> bool:
    """Whether a directory holds anything listed: reads as far as the first."""
    import os

    from navigator.widgets.tree.directory_tree.directory_tree import _elsewhere

    if _elsewhere(node.data):
        return bool(list_place(node.data, node.show_hidden, files=True))
    with os.scandir(node.data) as scan:
        return any(_listed(item.name, node.show_hidden) for item in scan)


def project_node(place: Any, name: str | None = None, *, directory: bool = True,
                 hidden: bool = False) -> TreeNode:
    """A node for *place*: a branch read when opened, or a file's leaf."""
    label = name if name is not None else (place.name or str(place))
    if directory:
        node = TreeNode(label, loader=_entries, probe=_has_entries, data=place)
    else:
        node = TreeNode(label, children=[], data=place)
    node.is_file = not directory
    node.show_hidden = hidden
    return node


def relative_names(root: Any, place: Any) -> tuple[str, ...]:
    """*place*'s names below *root*, or ``()`` when it is not below it."""
    root_path, path = getattr(root, "path", root), getattr(place, "path", place)
    try:
        return tuple(path.relative_to(root_path).parts)
    except ValueError:
        return ()


class ProjectTree(ContextMenuHost, TreeView):
    """A folder's directories and files, the folder itself at the top."""

    load_in_background = True
    probe_in_background = True

    keys = {
        "ctrl+r": Rescan,
        "ctrl+h": ToggleHidden,
    }

    def __init__(self, **kwargs: Any) -> None:
        kwargs.setdefault("framed", False)
        super().__init__(**kwargs)
        #: Whether dot-files and dot-directories are listed.
        self.show_hidden = False
        #: The project's folder: a ``Path``, or a ``Location`` on another drive.
        self.place: Any = None

    def use_place(self, place: Any, *, hidden: bool | None = None) -> None:
        """Root the tree at *place*, its first level open."""
        self.place = place
        if hidden is not None:
            self.show_hidden = hidden
        root = project_node(place, hidden=self.show_hidden)
        root.expanded = True
        self.root = root

    @computed
    def selected_place(self) -> Any:
        """The place under the cursor, a file's or a directory's, or None with nothing selected."""
        node = self.selected_node
        return node.data if node is not None else None

    def row_tooltip(self, index: int, item: Any) -> str:
        place = item.node.data
        return str(place) if place is not None else super().row_tooltip(index, item)

    # -- what is open ------------------------------------------------------------

    def open_branches(self) -> list[tuple[str, ...]]:
        """The open directories below the root, as names from it -- what a
        project keeps, and :meth:`reopen` opens again."""
        found: list[tuple[str, ...]] = []

        def walk(node: TreeNode, names: tuple[str, ...]) -> None:
            if not node.loaded:
                return
            for child in node.children():
                if child.expanded and not getattr(child, "is_file", False):
                    found.append(names + (child.name,))
                    walk(child, names + (child.name,))

        if self.root is not None:
            walk(self.root, ())
        return found

    def reopen(self, branches: list[tuple[str, ...]], cursor: tuple[str, ...] | None = None) -> None:
        """Open *branches* again as each is read, and put the cursor on
        *cursor* once it is there (names from the root, as
        :meth:`open_branches` gives them)."""
        wanted = {tuple(names) for names in branches}
        root = self.root
        if root is None:
            return

        def visit(node: TreeNode, names: tuple[str, ...]) -> None:
            for child in node.children():
                here = names + (child.name,)
                if getattr(child, "is_file", False):
                    if cursor is not None and here == tuple(cursor):
                        self.select(child)
                    continue
                if cursor is not None and here == tuple(cursor):
                    self.select(child)
                if here in wanted:
                    self.expand(child)
                    self.when_loaded(child, lambda child=child, here=here: visit(child, here))

        self.when_loaded(root, lambda: visit(root, ()))

    def reload(self) -> None:
        """Read the tree again, keeping what was open and the cursor."""
        if self.place is None:
            return
        branches = self.open_branches()
        node = self.selected_node
        cursor = tuple(node.names()[1:]) if node is not None else None
        self.use_place(self.place)
        self.reopen(branches, cursor)

    def set_show_hidden(self, shown: bool) -> None:
        """Show hidden files and directories with *shown*, or hide them, reading the tree again on a change.
        """
        if shown != self.show_hidden:
            self.show_hidden = shown
            self.reload()

    # -- keys, the mouse and the menu ----------------------------------------------

    async def on_rescan(self, command: Rescan) -> bool:
        """Ctrl+R: the tree read again, keeping what was open and the cursor."""
        self.reload()
        return True

    async def on_toggle_hidden(self, command: ToggleHidden) -> bool:
        """Ctrl+H: hidden files and directories shown, or hidden again."""
        self.set_show_hidden(not self.show_hidden)
        return True

    def checks(self, command: Any) -> bool | None:
        if isinstance(command, ToggleHidden):
            return self.show_hidden
        return super().checks(command)

    async def choose(self) -> bool:
        """A file goes out as :class:`ChosenEvent`; a directory opens or closes."""
        node = self.selected_node
        if node is None:
            return False
        if getattr(node, "is_file", False):
            await self.emit(ChosenEvent(node))
        else:
            self.toggle(node)
        return True

    def prepare_context(self, x: int, y: int) -> None:
        index = self.row_at(y)
        if index is not None:
            self.cursor = index

    def context_menu(self) -> ContextMenu | None:
        from navml.widgets.dialog.commands import QuickSearch

        # No *Open*: Enter and a double click open a file, and the caption's
        # letter is *Re-read*'s in several languages.
        menu = ContextMenu()
        menu.add_item(tr("~R~e-read"), Rescan)
        menu.add_item(tr("Quick s~e~arch"), QuickSearch)
        menu.add_item(tr("~H~idden files"), ToggleHidden)
        return menu


__all__ = ["ProjectTree", "project_node", "relative_names"]
