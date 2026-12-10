"""The handlers behind ``project_window.nml``: a project's tabs, its tree and its divider.

A departure, asked for -- DOS Navigator had no projects.  A project is a
folder, on the disk or on any drive, opened from File > Projects; its window
is an :class:`~navigator.widgets.editor.edit_window.EditWindow` with the
folder's tree on the left and a strip of tabs over the text.

**One editor, many texts.**  The window keeps the one ``FileEditor`` an Edit
window has, so everything that reads ``window.editor`` -- the info line, the
find bar, the *Editor* menu, F2, Ctrl+F2 -- works on the tab shown.  A tab
switched away from is parked (:meth:`FileEditor.park`): its buffer with the
undo history and save point, its cursor, block, markers, modes and file lock
are kept in its :class:`ProjectTab`, and :meth:`FileEditor.resume` puts them
back.  A file from another drive is a fetched copy, as F4's there is: its
``use_set`` and ``unsent`` go with the tab.

**What is kept** is the project's record (``navigator_plugin_projects.projects``):
the tabs, which is shown, the tree's width and what of it is open -- written
when a tab opens or closes and when the window closes, and read back when
the project is opened again.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Any

from navkit.events import DoubleClickEvent, MouseClickEvent
from navkit.glyphs import GLYPHS_UNICODE
from navkit.i18n import tr
from navkit.reactive import bind, effect
from navkit.screen import Surface

from navml.widgets.dialog.tree_view import ChosenEvent
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.tab_strip.commands import CloseAllTabs, CloseOtherTabs, CloseTab
from navigator.lib.editor.document import Document
from navigator.widgets.editor.edit_window import EditWindow, FileSaved
from navigator_plugin_projects.project_tree import relative_names

#: The narrowest the tree and the text may be made by the divider.
MIN_TREE = 8
MIN_TEXT = 12


@dataclass(eq=False)
class ProjectTab:
    """One open file of a project: where it is, and -- while another tab is
    shown -- everything :meth:`FileEditor.park` kept of it."""

    #: The file: a ``Path``, or a ``Location`` on another drive.
    place: Any
    #: :meth:`FileEditor.park`'s state; None while the tab is the one shown.
    parked: dict[str, Any] | None = None
    #: The fetched copy of a file from another drive, and whether its last
    #: save is still to go back there (``EditWindow.use_set``/``unsent``).
    use_set: Any = None
    unsent: bool = False
    #: *Split preview* and its width, the window's while the tab is shown.
    preview: bool = False
    preview_width: int = 0
    #: The saved-desktop state to put back once the tab is first shown.
    restore: dict[str, Any] = field(default_factory=dict)

    @property
    def name(self) -> str:
        """The file's name, its last path component."""
        return PurePosixPath(str(getattr(self.place, "path", self.place))).name or str(self.place)

    def modified(self) -> bool:
        """Whether the parked tab's text is unsaved or its last save has still to go back to its drive;
        False for the tab shown, which the editor answers for."""
        if self.parked is None:
            return False
        return bool(self.parked["buffer"].modified) or self.unsent


def same_place(one: Any, other: Any) -> bool:
    return str(one) == str(other)


class ProjectWindow(EditWindow):
    """A folder's tree, its open files' tabs, and the text of the one shown."""

    follows_file_place = False
    #: Its files are kept together: go-to-definition in its editor opens the
    #: file in a tab here (``open_file``), not in a window of its own.
    keeps_files = True

    def __init__(self, place: Any, **kwargs: Any) -> None:
        super().__init__(path=None, document=Document(), **kwargs)
        #: The project's folder: a ``Path``, or a ``Location`` elsewhere.
        self.place = place
        #: The open files, in the strip's order.
        self.project_tabs: list[ProjectTab] = []
        #: Where the divider was taken hold of, while it is held.
        self._divider: int | None = None
        self.tree.use_place(place)
        self.title = bind(lambda _o: self._title(), yielding=True)

    def mounted(self) -> None:
        super().mounted()
        effect(self, ProjectWindow._follow_tabs)

    # -- names -------------------------------------------------------------------

    def project_name(self) -> str:
        """The project folder's name."""
        path = getattr(self.place, "path", self.place)
        return PurePosixPath(str(path)).name or str(self.place)

    def _mark(self) -> str:
        return "☼ " if self.editor.glyphs >= GLYPHS_UNICODE else "* "

    def _title(self) -> str:
        """``Project - `` and the folder, then the file shown; marked while
        any tab's text is unsaved."""
        self.editor.revision
        title = tr("Project - {name}").format(name=self.project_name())
        tab = self.current_tab()
        if tab is not None:
            title += " - " + ("/".join(relative_names(self.place, tab.place)) or tab.name)
        return (self._mark() + title) if self.unsaved() else title

    def list_name(self) -> str:
        return self._title()

    def short_name(self) -> str:
        name = self.project_name()
        return (self._mark() + name) if self.unsaved() else name

    def _follow_tabs(self) -> None:
        """The strip's captions, each marked while its text is unsaved."""
        self.editor.revision
        _ = (self.editor.modified, self.unsent, self.current)
        tabs = tuple(
            TabItem(tab.name, marked=self._tab_unsaved(index), tooltip=str(tab.place))
            for index, tab in enumerate(self.project_tabs)
        )
        if tabs != self.tabs.items:
            self.tabs.items = tabs
        self.tabs.reveal(self.current)

    def refresh_tabs(self) -> None:
        """Makes the strip's captions and the title be worked out again."""
        self.editor.revision += 1

    # -- the tabs ----------------------------------------------------------------

    def current_tab(self) -> ProjectTab | None:
        """The tab shown, or None with none open."""
        index = self.current
        return self.project_tabs[index] if 0 <= index < len(self.project_tabs) else None

    def _tab_unsaved(self, index: int) -> bool:
        if index == self.current:
            return bool(self.editor.modified or self.unsent)
        return self.project_tabs[index].modified()

    def unsaved(self) -> bool:
        return any(self._tab_unsaved(index) for index in range(len(self.project_tabs)))

    def must_ask(self) -> bool:
        return self.unsaved()

    def views_of_text(self) -> list[EditWindow]:
        return []

    def index_of(self, place: Any) -> int:
        """Which tab holds *place*, or -1 when none does."""
        for index, tab in enumerate(self.project_tabs):
            if same_place(tab.place, place):
                return index
        return -1

    def _park(self) -> None:
        """The tab shown put away, its text kept."""
        tab = self.current_tab()
        if tab is None:
            return
        self.find_bar.close()
        tab.parked = self.editor.park()
        tab.use_set, tab.unsent = self.use_set, self.unsent
        self.use_set, self.unsent = None, False
        tab.preview, tab.preview_width = bool(self.preview), int(self.preview_width)

    def _show(self, index: int) -> None:
        """Tab *index*'s text in the editor, which takes the keyboard."""
        tab = self.project_tabs[index]
        if tab.parked is not None:
            self.editor.resume(tab.parked)
            tab.parked = None
        self.use_set, self.unsent = tab.use_set, tab.unsent
        tab.use_set, tab.unsent = None, False
        self.preview_width = tab.preview_width
        self.preview = tab.preview and self.can_preview()
        self.current = index
        self.refresh_tabs()
        self.editor.focus()

    def select_tab(self, index: int) -> None:
        """Show tab *index*, parking the one shown."""
        if not 0 <= index < len(self.project_tabs) or index == self.current:
            return
        self._park()
        self._show(index)

    def step_tab(self, delta: int) -> None:
        """Ctrl+Tab and Ctrl+Shift+Tab: the next tab, or the one before, round."""
        count = len(self.project_tabs)
        if count > 1:
            self.select_tab((self.current + delta) % count)

    def move_tab(self, old: int, new: int) -> None:
        """A tab dragged from *old* to *new*, the one shown following it."""
        tabs = self.project_tabs
        if not (0 <= old < len(tabs) and 0 <= new < len(tabs)) or old == new:
            return
        shown = self.current_tab()
        tabs.insert(new, tabs.pop(old))
        self.current = tabs.index(shown) if shown is not None else -1
        self.refresh_tabs()
        self.remember_project()

    def switch_focus(self) -> None:
        """Alt+F1: the keyboard to the tree, or back to the text."""
        if self.tree.focused or self.current < 0:
            if self.current >= 0:
                self.editor.focus()
            else:
                self.tree.focus()
        else:
            self.tree.focus()

    # -- opening -----------------------------------------------------------------

    async def open_file(self, place: Any, *, restore: dict[str, Any] | None = None,
                        show: bool = True) -> bool:
        """*place* in a tab -- the one it has, or a new one after the tab
        shown.  Read on a thread; a file from another drive is fetched first.
        False, said already, if it cannot be."""
        index = self.index_of(place)
        if index >= 0:
            if show:
                self.select_tab(index)
            return True
        from navigator.widgets.editor.loading import load_document

        app = self.application
        use = None
        local = getattr(place, "local", place) if _is_local(place) else place
        if not _is_local(place):
            from navigator.widgets.drives.use_file import materialize

            use = await materialize(app, [place])
            if use is None:
                return False
            local = use.local_for(place)
        try:
            document = await load_document(app, local)
        except OSError as error:
            if use is not None:
                from navigator.lib.drives import usefile

                usefile.discard(use)
            await self._say(tr("Cannot open {path}: {error}").format(path=place, error=error.strerror or error))
            return False
        if document is None:
            return False
        tab = ProjectTab(place, restore=dict(restore or {}))
        self._park()
        position = self.current + 1 if self.current >= 0 else len(self.project_tabs)
        self.project_tabs.insert(position, tab)
        self.editor.file_type = ""
        self.preview, self.preview_width = False, 0
        self.editor.use_document(local, document)
        self.use_set, self.unsent = use, False
        self.current = position
        self.recall_history()
        if tab.restore:
            self.restore_desktop_state(tab.restore)
        self.refresh_tabs()
        self.editor.focus()
        self.remember_project()
        return True

    async def on_file_saved(self, event: FileSaved) -> bool:
        """A file written: after *Save as* the tab is the new file's, and a
        file the tree may not list yet -- *Save as*, a new file, ^K W's block
        -- reads the tree again.  The event goes on to the panels."""
        tab = self.current_tab()
        renamed = (tab is not None and self.use_set is None and _is_local(tab.place)
                   and event.path == self.editor.path and str(tab.place) != str(event.path))
        if renamed:
            tab.place = event.path
            self.refresh_tabs()
            self.remember_project()
        if (renamed or event.land or event.path != self.editor.path) and relative_names(self.place, event.path):
            self.tree.reload()
        return False

    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        """Enter or a double click on a file in the tree: open it in a tab."""
        node = event.node
        if node is None or not getattr(node, "is_file", False):
            return False
        await self.open_file(node.data)
        return True

    # -- closing -----------------------------------------------------------------

    async def _ask_tab(self, index: int) -> bool:
        """Before tab *index* closes: its text saved, lost or kept (False)."""
        if not self._tab_unsaved(index):
            return True
        self.select_tab(index)
        return await EditWindow.ask_to_close(self)

    def _release_current(self) -> None:
        """The tab shown let go of: its record, its lock, its copy."""
        tab = self.current_tab()
        if tab is None:
            return
        self.find_bar.close()
        self.remember_history()
        self.editor.unlock_file()
        self.editor._leave_buffer()
        if self.use_set is not None:
            from navigator.widgets.drives.use_file import let_go

            use, self.use_set = self.use_set, None
            let_go(self.application, use)
        self.unsent = False
        self.project_tabs.remove(tab)
        self.current = -1

    def _release(self, index: int) -> None:
        """Tab *index* closed, without a question; the one shown after it
        is its neighbour, or none."""
        if index != self.current:
            shown = self.current_tab()
            self._park()
            self._show(index)
        else:
            shown = None
        self._release_current()
        if shown is not None and shown in self.project_tabs:
            self._show(self.project_tabs.index(shown))
        elif self.project_tabs:
            self._show(min(index, len(self.project_tabs) - 1))
        else:
            self.editor.use_document(None, Document())
            self.editor.unlock_file()
            self.preview = False
            self.tree.focus()
        self.refresh_tabs()

    async def close_tab(self, index: int) -> bool:
        """Close tab *index* (-1: the one shown), asking first about an unsaved text."""
        if index < 0:
            index = self.current
        if not 0 <= index < len(self.project_tabs):
            return False
        tab = self.project_tabs[index]
        if not await self._ask_tab(index):
            return False
        self._release(self.project_tabs.index(tab))
        self.remember_project()
        return True

    async def close_tabs(self, keep: int | None = None) -> None:
        """Close every tab, or every one but *keep*; stops at a Cancel."""
        kept = self.project_tabs[keep] if keep is not None and 0 <= keep < len(self.project_tabs) else None
        for tab in list(self.project_tabs):
            if tab is kept or tab not in self.project_tabs:
                continue
            if not await self.close_tab(self.project_tabs.index(tab)):
                break
        if kept is not None and kept in self.project_tabs:
            self.select_tab(self.project_tabs.index(kept))

    async def on_close_tab(self, command: CloseTab) -> bool:
        """Closes *command*'s tab (-1: the one shown), asking first when its text is unsaved."""
        self.spawn(self.close_tab(command.index))
        return True

    async def on_close_all_tabs(self, command: CloseAllTabs) -> bool:
        """Closes every tab, asking first about the unsaved ones."""
        self.spawn(self.close_tabs())
        return True

    async def on_close_other_tabs(self, command: CloseOtherTabs) -> bool:
        """Closes every tab but *command*'s (the one shown when it names none)."""
        self.spawn(self.close_tabs(keep=command.index if command.index >= 0 else self.current))
        return True

    async def on_tab_selected(self, event: TabSelected) -> bool:
        """A tab clicked in the strip: that file shown."""
        self.select_tab(event.index)
        return True

    async def on_tab_closing(self, event: TabClosing) -> bool:
        """A tab's close mark clicked: that tab closed."""
        self.spawn(self.close_tab(event.index))
        return True

    async def on_tab_moved(self, event: TabMoved) -> bool:
        """A tab dragged along the strip: the open files reordered to match."""
        self.move_tab(event.old, event.new)
        return True

    def enables(self, command: Any) -> bool:
        if isinstance(command, (CloseTab, CloseAllTabs)):
            return bool(self.project_tabs)
        if isinstance(command, CloseOtherTabs):
            return len(self.project_tabs) > 1
        return super().enables(command)

    async def ask_to_close(self) -> bool:
        """Every unsaved tab asked about in turn, each shown first; a Cancel
        keeps the window open."""
        for tab in list(self.project_tabs):
            if tab in self.project_tabs and not await self._ask_tab(self.project_tabs.index(tab)):
                return False
        return True

    def close(self) -> None:
        if self.parent is not None:
            self.remember_project()
        while self.project_tabs:
            if self.current < 0:
                self._show(0)
            self._release_current()
        self.editor.unlock_file()
        self.editor._leave_buffer()
        Window_close(self)

    async def save_unsaved(self) -> None:
        """Ctrl+F2 from another window: each changed tab written."""
        shown = self.current_tab()
        for tab in list(self.project_tabs):
            index = self.project_tabs.index(tab)
            if self._tab_unsaved(index):
                self.select_tab(index)
                await self.save()
        if shown is not None and shown in self.project_tabs:
            self.select_tab(self.project_tabs.index(shown))

    async def save_all(self) -> None:
        await self.save_unsaved()
        await super().save_all()

    # -- the project's record ------------------------------------------------------

    def tab_states(self) -> list[dict[str, Any]]:
        """Each tab as the record keeps it: where, and the editor's state."""
        found = []
        for index, tab in enumerate(self.project_tabs):
            if index == self.current:
                state = self.desktop_state()
            elif tab.parked is not None:
                parked = tab.parked
                state = {key: parked[key] for key in ("line", "col", "top", "left", "file_type")}
                state["margins"] = list(parked["margins"])
                state["marks"] = ",".join("" if m is None else f"{m[0]}:{m[1]}" for m in parked["markers"])
                state.update({name: bool(parked[name]) for name in self.DESKTOP_MODES if name in parked})
                state.update(preview=tab.preview, preview_width=tab.preview_width)
            else:
                state = dict(tab.restore)
            found.append({"place": str(tab.place), "state": state})
        return found

    def remember_project(self) -> None:
        """Puts this project first in File > Projects' list, as it is now."""
        from navigator_plugin_projects import projects

        projects.remember(self)

    # -- the divider ---------------------------------------------------------------

    def divider_column(self) -> int:
        """The divider's column between the tree and the text, in the window."""
        return 1 + self.tree_width

    def divider_hit(self, x: int, y: int) -> bool:
        """Whether window cell (*x*, *y*) is on the divider."""
        return x == self.divider_column() and 1 <= y < self.height - 1

    def clamp_tree(self, width: int) -> int:
        """*width* kept between :data:`MIN_TREE` and what leaves the text (and a split preview) its narrowest."""
        # The text keeps MIN_TEXT columns, and a split preview its own too.
        preview = 2 * self.MIN_PREVIEW + 1 if self.preview else 0
        most = max(MIN_TREE, self.width - 3 - MIN_TEXT - preview)
        return max(MIN_TREE, min(most, width))

    def default_tree_width(self) -> int:
        """The tree's width before the divider is moved: a quarter of the window, clamped."""
        return self.clamp_tree(max(MIN_TREE, self.width // 4))

    def tooltip_at(self, x: int, y: int) -> str:
        if self.divider_hit(x, y):
            return "\n".join((tr("Drag to resize the tree"), tr("Double-click to reset its width")))
        return super().tooltip_at(x, y)

    async def dispatch_mouse(self, event: MouseClickEvent) -> bool:
        """The divider before the tree, the text or the frame."""
        local = event.translated(-self.x, -self.y)
        if (
            event.action == "press" and event.button == "left"
            and not isinstance(event, DoubleClickEvent)
            and self.divider_hit(local.x, local.y)
        ):
            desktop = self.desktop
            if desktop is not None and not self.active:
                desktop.activate(self)
            self._divider = local.x - self.divider_column()
            app = self.application
            if app is not None:
                app.capture_mouse(self)
            self.invalidate()
            return True
        return await super().dispatch_mouse(event)

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        if self._divider is None:
            return await super().on_mouse_click(event)
        if event.action == "release":
            self._divider = None
            self.invalidate()
            self.remember_project()
        elif event.action == "move":
            width = self.clamp_tree(event.x - self._divider - 1)
            if width != self.tree_width:
                self.tree_width = width
        return True

    async def on_double_click(self, event: DoubleClickEvent) -> bool:
        if self._divider is None:
            return await super().on_double_click(event)
        self._divider = None
        app = self.application
        if app is not None and app.mouse_capture is self:
            app.release_mouse()
        self.tree_width = self.default_tree_width()
        self.invalidate()
        self.remember_project()
        return True

    def render_after(self, surface: Surface) -> None:
        """The divider: a single line down from the top frame to the bottom
        one, joining both, and the line under the tab strip; in the frame's
        style."""
        column = self.divider_column()
        if 0 < column < self.width - 1 and self.height > 2:
            top, style = surface.get(column, 0)
            bottom, _ = surface.get(column, self.height - 1)
            unicode = self.editor.glyphs >= GLYPHS_UNICODE
            line = "│" if unicode else "|"
            joins = {"═": "╤", "─": "┬"} if unicode else {}
            feet = {"═": "╧", "─": "┴"} if unicode else {}
            if top in joins:
                surface.set_cell(column, 0, joins[top], style)
            if bottom in feet:
                surface.set_cell(column, self.height - 1, feet[bottom], style)
            for row in range(1, self.height - 1):
                surface.set_cell(column, row, line, style)
            # The line under the tab strip, from the divider to the right
            # frame, joining both.
            under = self.area_top - 1
            if 1 < under < self.height - 1:
                rule = "─" if unicode else "-"
                surface.set_cell(column, under, "├" if unicode else "+", style)
                for x in range(column + 1, self.width - 1):
                    surface.set_cell(x, under, rule, style)
                right, _ = surface.get(self.width - 1, under)
                sides = {"║": "╢", "│": "┤"} if unicode else {}
                if right in sides:
                    surface.set_cell(self.width - 1, under, sides[right], style)
        super().render_after(surface)


def _is_local(place: Any) -> bool:
    from navigator.lib.drives import Location

    return not isinstance(place, Location) or place.is_local


def Window_close(window: Any) -> None:
    """``Window.close``, past ``EditWindow.close``'s one-file cleanup."""
    from navml.widgets.window import Window

    Window.close(window)


__all__ = ["ProjectTab", "ProjectWindow"]
