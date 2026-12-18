"""The directory tree a panel can become: DOS Navigator's ``THTreeView``.

What Manager > Directory tree (Ctrl+T) puts in place of the passive panel.
It is :class:`~navml.widgets.dialog.tree_view.TreeView` over the filesystem,
rooted at ``/``, with the two rows ``TTreeInfoView`` kept under it: the path
of the directory under the cursor, and how many files it holds in how many
bytes -- ``12 files with 34,567 bytes``, as ``MakeDown`` wrote it.

**It reads lazily**, where DOS Navigator read the drive's whole tree on
opening: a branch is read when it is opened, and whether an unopened one has
anything in it is asked of the rows being painted.  ``THTreeView`` was the
collapsible kind already -- ``Parital`` on -- so the ``[+]`` and ``[-]`` it
draws are the original's, not a concession.  **It opens on the active
panel's directory**, every branch above it open, and follows the panel from
then on; what the panel does in return is ``Manager``'s to say.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from navkit.i18n import tr_n
from navkit.reactive import computed
from navkit.screen import Surface

from navml.background import Background, Outcome
from navml.widgets.dialog.tree_view import TreeNode, TreeView
from navml.widgets.menu.context_menu import ContextMenuHost

#: Where the file counts under the tree are taken: a directory of a hundred
#: thousand files, or one on a dead mount, is counted without the screen
#: waiting for it.
_COUNTS = Background("nav-count", workers=2)

#: Where a place is walked down to, for :func:`show_path`: one at a time, the
#: latest call's landing the only one that moves the cursor.
_PATHS = Background("nav-tree-path", workers=1)


def _listed(name: str, hidden: bool) -> bool:
    """Whether a directory called *name* is listed: a dot-directory only if *hidden*."""
    return hidden or not name.startswith(".")


def _elsewhere(data: Any) -> bool:
    """Whether a node's directory is on a drive other than the disk."""
    from navigator.lib.drives import Location

    return isinstance(data, Location) and not data.is_local


def list_place(place: Any, hidden: bool, *, files: bool = False) -> list[tuple[str, bool]]:
    """What *place* holds, as ``(name, is_directory)``: its directories by
    name, case folded, then -- with *files* -- its files the same way.

    On the disk through ``os.scandir``; on another drive through its
    ``children``, a round trip, so only ever on a thread
    (:attr:`TreeView.load_in_background`).  An entry that cannot be told is
    left out, and a dot-entry is listed only if *hidden*.
    """
    import stat

    from navigator.lib.drives import drive_of

    found: list[tuple[str, bool]] = []
    if _elsewhere(place):
        for name, st in drive_of(place).children(place):
            if isinstance(st, OSError) or not _listed(name, hidden):
                continue
            is_dir = stat.S_ISDIR(st.st_mode)
            if is_dir or files:
                found.append((name, is_dir))
    else:
        with os.scandir(place) as scan:
            for item in scan:
                if not _listed(item.name, hidden):
                    continue
                try:
                    is_dir = item.is_dir()
                except OSError:
                    continue
                if is_dir or files:
                    found.append((item.name, is_dir))
    found.sort(key=lambda entry: (not entry[1], entry[0].lower()))
    return found


def _drive_directories(location: Any, hidden: bool) -> list[str]:
    """The directories in *location*, on its drive (:func:`list_place`)."""
    return [name for name, _ in list_place(location, hidden)]


def _subdirectories(node: TreeNode) -> list[TreeNode]:
    """A directory's subdirectories, in the panel's order: by name, case folded."""
    path: Any = node.data
    hidden: bool = node.show_hidden
    return [directory_node(path / name, name, hidden=hidden) for name, _ in list_place(path, hidden)]


def _has_subdirectory(node: TreeNode) -> bool:
    """Whether a directory holds any directory: reads only as far as the first."""
    if _elsewhere(node.data):
        return bool(_drive_directories(node.data, node.show_hidden))
    with os.scandir(node.data) as scan:
        for item in scan:
            if not _listed(item.name, node.show_hidden):
                continue
            try:
                if item.is_dir():
                    return True
            except OSError:
                continue
    return False


def directory_node(path: Path, name: str | None = None, *, hidden: bool = True) -> TreeNode:
    """A node for *path*, whose children are read when it is opened.

    *hidden* says whether dot-directories are listed below it, and is handed
    down to every node its loader makes -- the panel's ``show_hidden``.
    """
    node = TreeNode(
        name if name is not None else str(path),
        loader=_subdirectories,
        probe=_has_subdirectory,
        data=path,
    )
    node.show_hidden = hidden
    return node


def directory_root(hidden: bool = True, at: Any = None) -> TreeNode:
    """The filesystem from ``/``, its first level open and nothing yet read
    below -- or, *at* a place on another drive, that drive from its top."""
    if _elsewhere(at):
        from pathlib import PurePosixPath

        from navigator.lib.drives import Location

        root = directory_node(Location(at.site, PurePosixPath("/"), at.outer), "/", hidden=hidden)
    else:
        root = directory_node(Path("/"), "/", hidden=hidden)
    root.expanded = True
    return root


def _walk_down(root: TreeNode, place: Any) -> tuple[list[str], list[list[TreeNode]], dict[int, TreeNode]]:
    """On a thread: *place*'s names below *root* (resolved, on the disk), the
    directories of each level on the way down, and -- for a dot-directory on
    the way that the tree hides -- the one node to graft in at that level."""
    from navigator.lib.drives import Location

    hidden = root.show_hidden
    if _elsewhere(place):
        names = [part for part in place.normalized().path.parts if part != "/"]
    else:
        if isinstance(place, Location):
            place = place.local
        names = list(Path(place).resolve().parts)
        if names and names[0] == root.name:
            names = names[1:]
    levels: list[list[TreeNode]] = []
    grafts: dict[int, TreeNode] = {}
    here = root.data
    for depth, name in enumerate(names):
        try:
            children = _subdirectories(directory_node(here, hidden=hidden))
        except OSError:
            break
        levels.append(children)
        target = here / name
        if not any(child.name == name for child in children):
            # A dot-directory the tree hides, on the panel's way: that one
            # directory grafted in; anything else not there ends the walk.
            if _listed(name, hidden) or _elsewhere(target) or not Path(target).is_dir():
                break
            grafts[depth] = directory_node(target, name, hidden=hidden)
        here = target
    return names, levels, grafts


def show_path(tree: TreeView, path: Any) -> None:
    """Put *tree*'s cursor on *path*, opening every branch on the way down.

    **The walk is on a thread**, for the disk as for another drive: resolving
    the path and reading each directory above it may wait on a dead mount,
    a huge directory or a server.  The cursor lands when the walk does (at
    once with no loop running); only the latest call's walk moves it, so a
    panel moving fast leaves the tree where it stopped.

    **A dot-directory on the way is grafted in** when the tree hides them: a
    panel inside ``~/.config`` with its dot-files hidden still has a tree
    that can show where it is.  The graft is that one directory, not its
    dot-siblings, and it stays until the branch is read again.
    """
    root = tree.root
    if root is None:
        return
    generation = getattr(tree, "_show_generation", 0) + 1
    tree._show_generation = generation

    def landed(outcome: Outcome) -> None:
        if tree.root is not root or tree._show_generation != generation:
            return  # another tree, or another place asked for, since
        try:
            names, levels, grafts = outcome.result()
        except OSError:
            names, levels, grafts = [], [], {}
        node = root
        for depth, (name, children) in enumerate(zip(names, levels)):
            if not node.loaded:
                node.set_children(children)
            child = next((c for c in node.children() if c.name == name), None)
            if child is None and depth in grafts:
                child = grafts[depth]
                node.set_children(sorted(node.children() + [child], key=lambda c: c.name.lower()))
            if child is None:
                break
            node = child
        tree._landed_generation = generation
        tree.refresh()
        tree.select(node)

    _PATHS.run(tree, _walk_down, root, path, done=landed)


def count_files(path: Path) -> tuple[int, int]:
    """How many files *path* holds directly, and their bytes together.

    What ``TDirRec`` carried as ``NumFiles`` and ``Size``: files only, and
    only this directory's own -- not its subdirectories'.
    """
    files = size = 0
    if _elsewhere(path):
        import stat

        from navigator.lib.drives import drive_of

        try:
            for _, st in drive_of(path).children(path):
                if not isinstance(st, OSError) and not stat.S_ISDIR(st.st_mode):
                    files += 1
                    size += st.st_size
        except OSError:
            pass
        return files, size
    try:
        with os.scandir(path) as scan:
            for item in scan:
                try:
                    if not item.is_dir():
                        files += 1
                        size += item.stat().st_size
                except OSError:
                    continue
    except OSError:
        pass
    return files, size


def files_line(files: int, size: int) -> str:
    """``MakeDown``: ``3 files with 1,024 bytes``, ``1 file with 1 byte``."""
    total = tr_n("{n:,} byte", "{n:,} bytes", size)
    return tr_n("{n} file with {total}", "{n} files with {total}", files, total=total)


def reread_trees(app: Any) -> None:
    """DN's ``GlobalMessage(evCommand, cmRereadTree, ...)``, sent once a copy,
    an erase, a new directory, a list file or a split had changed the
    directories (``FILECOPY.PAS:2416``, ``ERASER.PAS:485``, ``:574``,
    ``FBB.PAS:553``): every tree on the screen -- each manager's Ctrl+T one,
    shown or not, and Disk > *Directory tree* windows -- read again, its
    cursor kept (:meth:`DirectoryTree.reload`).  The trees that answered it
    are not in the 1.51 source; ``Reread`` is taken as what they did."""
    root = getattr(app, "root", None)
    if root is None:
        return
    found: list[DirectoryTree] = []
    waiting = [root]
    while waiting:
        widget = waiting.pop()
        if isinstance(widget, DirectoryTree):
            found.append(widget)
        waiting.extend(widget.children)
    for tree in found:
        if tree.application is not None:
            tree.reload()


class DirectoryTree(ContextMenuHost, TreeView):
    """The filesystem as a tree, with the directory under the cursor described."""

    #: The two rows ``TTreeInfoView`` paints under the tree.
    parts = ("info",)

    #: Whether a branch has anything in it is asked on a thread: one stuck
    #: automount under ``/`` would otherwise stop the whole tree painting.
    probe_in_background = True
    #: And a branch opened is read on one -- on the disk too: a dead mount or
    #: a directory of a hundred thousand entries stops nothing but its rows.
    load_in_background = True

    #: Rows kept under the tree for the path and the file count.
    INFO_ROWS = 2

    def row_tooltip(self, index: int, item: Any) -> str:
        """A directory's whole path: the info lines name only the cursor's,
        and a row shows its last part alone."""
        path = item.node.data
        return str(path) if path is not None else super().row_tooltip(index, item)

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        #: Whether dot-directories are listed -- the panel's ``show_hidden``,
        #: which whoever puts the tree up hands it through
        #: :meth:`set_show_hidden`.
        self.show_hidden = True
        self.root = directory_root()
        #: The place :meth:`show` was last asked for, as asked -- what
        #: following a panel compares with, since where it lands is found on
        #: a thread (:func:`show_path`).
        self.asked: Any = None
        #: ``count_files`` per path, cleared by :meth:`reload`: counting runs
        #: when the cursor stops on a directory, not on every repaint -- and on
        #: a thread, the line left blank until the count is in.
        self._counts: dict[Path, tuple[int, int]] = {}
        self._counting: set[Path] = set()
        #: What builds the right-click menu, given by whoever holds the tree
        #: (the file manager, for Ctrl+T's); None offers none, and the click
        #: goes on out -- to the Tree window's own menu, say.
        self.menu: Any = None

    def context_menu(self) -> Any:
        return self.menu() if self.menu is not None else None

    def prepare_context(self, x: int, y: int) -> None:
        """A right click on a row puts the cursor there, as a left click does."""
        if self.menu is None:
            return
        index = self.row_at(y)
        if index is not None:
            self.cursor = index

    @computed
    def rows(self) -> int:
        """The listing rows, less the two the info band takes."""
        return max(0, self.height - 2 * self.inset - self.header - self.INFO_ROWS)

    @property
    def walking(self) -> bool:
        """Whether a walk :func:`show_path` started has not landed yet: the
        cursor rests where the walk began (``/``, after :meth:`reload`), not
        where it was asked to go -- nothing to send a panel to."""
        return getattr(self, "_show_generation", 0) != getattr(self, "_landed_generation", 0)

    @computed
    def selected_path(self) -> Any:
        """The directory under the cursor: a ``Path``, or a ``Location`` on
        another drive."""
        node = self.selected_node
        return node.data if node is not None else None

    def show(self, path: Any) -> None:
        """Put the cursor on *path*, opening every branch on the way down --
        on another drive, a tree of that drive; read on threads either way."""
        self.asked = path
        self.use_drive_of(path)
        show_path(self, path)

    def use_drive_of(self, path: Any) -> None:
        """The tree rooted on *path*'s drive, if it is not already."""
        here = self.root.data if self.root is not None else None
        same = (_elsewhere(path) and _elsewhere(here) and here.site == path.site
                and here.outer == path.outer) or (not _elsewhere(path) and not _elsewhere(here))
        if not same:
            self._counts.clear()
            self._counting.clear()
            self.root = directory_root(self.show_hidden, at=path)

    def reload(self) -> None:
        """Read the tree again: ``Reread``, keeping the cursor where it was."""
        here = self.selected_path
        self._counts.clear()
        self._counting.clear()
        self.root = directory_root(self.show_hidden, at=here)
        if here is not None:
            self.show(here)

    def file_changed(self, directory: Any) -> None:
        """A file in *directory* written (``cmRereadTree`` from ``FileChanged``):
        what that can change of a tree is the count shown for the directory,
        so that is read again; the directories, and what is open, stay."""
        self._counts.pop(directory, None)
        self._counting.discard(directory)
        self.invalidate()

    def set_show_hidden(self, shown: bool) -> None:
        """List dot-directories or not, re-reading the tree if that changes it."""
        if shown != self.show_hidden:
            self.show_hidden = shown
            self.reload()

    # -- painting --------------------------------------------------------------

    def render(self, surface: Surface) -> None:
        super().render(surface)
        path = self.selected_path
        inset = self.inset
        if path is None or self.height < 2 * inset + self.INFO_ROWS:
            return
        if path not in self._counts and path not in self._counting:
            self._counting.add(path)
            _COUNTS.run(self, count_files, path,
                        done=lambda outcome, path=path: self._counted(path, outcome))
        counted = self._counts.get(path)
        style, inner = self.part_style("info"), self.inner_width
        top = self.height - inset - self.INFO_ROWS
        text = str(path)
        if len(text) > inner - 1:
            text = "..." + text[-(inner - 4):] if inner > 4 else text[:inner]
        # ``TTreeInfoView.Draw`` starts its text one column in: ``B[1]``.
        count = files_line(*counted) if counted is not None else ""
        for offset, line in enumerate((text, count)):
            surface.fill(inset, top + offset, inner, 1, " ", style)
            surface.draw_text(inset + 1, top + offset, line, style, max(0, inner - 1))

    def _counted(self, path: Path, outcome: Outcome) -> None:
        if path in self._counting:
            self._counting.discard(path)
            self._counts[path] = outcome.result()
            app = self.application
            if app is not None and app.is_running:
                # Not when answered on the spot, from inside ``render``.
                self.invalidate()
