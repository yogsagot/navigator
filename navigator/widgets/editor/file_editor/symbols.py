"""The language server's answers about a name (not DN's): its definition, its uses, what it is.

A mixin of :class:`FileEditor` (``navkit.widget.Mixin``): methods only; its state,
keys and ``checks`` are in ``file_editor.py``.  Each command asks the server
the text is open on (:mod:`navigator.widgets.editor.file_editor.language`)
about the place at the cursor, on a task, and acts on the answer:

- *Go to definition* (F12) goes there -- in this text, in a window already on
  the file, or in one opened on it -- or offers a box when there are several;
- *Find references* (Shift+F12) offers every use in a box;
- *Go back* (Ctrl+Alt+Left) returns to where either was taken from -- one
  history for the whole desktop, as an IDE's is, kept in :data:`BACK`;
- *Symbol info* (Ctrl+Shift+I) shows the server's ``hover`` beside the cursor
  as the focused widget's tooltip, until the next key.
"""

from __future__ import annotations

import asyncio
import os
from pathlib import Path
from typing import TYPE_CHECKING, Any

from navkit.i18n import tr

from navigator.lib.editor.document import Pos
from navigator.lib.editor.lsp import protocol
from navigator.lib.editor.lsp.client import ServerError
from navigator.lib.editor.lsp.requests import Location, hover_text, locations, position
from navigator.lib.editor.lsp.sync import TextSync
from navigator.widgets.editor.commands import (
    CodeActions,
    Complete,
    FormatText,
    RenameSymbol,
    FindReferences,
    ParameterInfo,
    GoBack,
    GotoDefinition,
    GotoLocation,
    SymbolInfo,
)

# The surface is a stub with no module of its own, by design (navml.surface).
# pyright: reportMissingModuleSource=false
if TYPE_CHECKING:
    from navigator.widgets.editor.file_editor.file_editor_surface import FileEditor as _Base
else:
    from navkit.widget import Mixin as _Base

#: Seconds a question may wait for its answer.
REQUEST_TIMEOUT = 15.0
#: How many places *Go back* remembers.
BACK_LIMIT = 50
#: How wide an entry of a box of places may be.
ENTRY_WIDTH = 76

#: Where *Go back* returns to, the latest last: a file (None for a text never
#: saved) and a place in it.  One for the desktop, not per window.
BACK: list[tuple[Path | None, Pos]] = []

#: Each command, and the capability a server must have said it has to answer it.
PROVIDERS = {GotoDefinition: "definitionProvider", FindReferences: "referencesProvider",
             SymbolInfo: "hoverProvider", Complete: "completionProvider",
             ParameterInfo: "signatureHelpProvider", FormatText: "documentFormattingProvider",
             RenameSymbol: "renameProvider", CodeActions: "codeActionProvider"}


def _same(one: Path | None, other: Path | None) -> bool:
    """Whether two names are one file's, by name alone (no disk)."""
    if one is None or other is None:
        return False
    return os.path.normpath(os.path.abspath(one)) == os.path.normpath(os.path.abspath(other))


def _read_lines(wanted: dict[Path, set[int]]) -> dict[tuple[Path, int], str]:
    """The lines *wanted* of each file, as text; on a thread."""
    found: dict[tuple[Path, int], str] = {}
    for path, numbers in wanted.items():
        try:
            with open(path, encoding="utf-8", errors="replace", newline="") as stream:
                last = max(numbers)
                for number, line in enumerate(stream):
                    if number in numbers:
                        found[(path, number)] = line.rstrip("\r\n")
                    if number >= last:
                        break
        except OSError:
            continue
    return found


class Symbols(_Base):
    """The language server's answers about a name (not DN's): its definition, its uses, what it is."""

    def _ready(self) -> TextSync | None:
        sync: TextSync | None = self.buffer.language
        return sync if sync is not None and sync.client.state == "ready" else None

    def symbol_refusal(self, command: Any) -> str | None:
        """Why one of this mixin's commands cannot run now, "" when it can, or
        None for any other command."""
        if isinstance(command, GoBack):
            return "" if BACK else tr("Nothing to go back to")
        if isinstance(command, GotoLocation):
            return ""
        provider = PROVIDERS.get(type(command))
        if provider is None:
            return None
        self.problems_seen  # the server becoming ready is reported through it
        sync = self._ready()
        if sync is None:
            return tr("This text is not open on a language server")
        if not sync.client.offers(provider):
            return tr("The language server does not offer this")
        return ""

    # -- asking ----------------------------------------------------------------------

    async def _ask(self, method: str, extra: dict[str, Any] | None = None, *,
                   quiet: bool = False) -> tuple[TextSync, Any] | None:
        """The server's answer about the cursor's place, or None -- said, unless
        *quiet* (a question typing asked, not the user) -- when there is none."""
        sync = self._ready()
        if sync is None:
            return None
        line = self.line
        params = position(sync.uri, self.document.lines[line], line, self._pos().index, sync.client.encoding)
        if extra:
            params.update(extra)
        return await self._request(method, params, quiet=quiet)

    async def _request(self, method: str, params: Any, *, quiet: bool = False) -> tuple[TextSync, Any] | None:
        """:meth:`_ask` with *params* of its own: the server's answer, or None."""
        sync = self._ready()
        if sync is None:
            return None
        sync.flush()  # the server answers about the text as it is now
        try:
            return sync, await asyncio.wait_for(sync.client.request(method, params), REQUEST_TIMEOUT)
        except (ServerError, ConnectionError, asyncio.TimeoutError) as error:
            if quiet:
                return None
            self._say(tr("The language server could not answer: {why}").format(
                why=str(error) or tr("it took too long")))
            return None

    async def on_goto_definition(self, event: GotoDefinition) -> bool:
        """*Go to definition*: the cursor to where the language server says the name at it is defined; several
        places are offered in a box."""
        self.spawn(self._definition())
        return True

    async def _definition(self) -> None:
        answer = await self._ask("textDocument/definition")
        if answer is None:
            return
        sync, result = answer
        places = locations(result)
        if not places:
            self._say(tr("No definition found"))
        elif len(places) == 1:
            await self.go_to_location(places[0], sync.client.encoding)
        else:
            await self._choose_location(tr("Definitions"), places, sync)

    async def on_find_references(self, event: FindReferences) -> bool:
        """*Find references*: every place the language server finds the name at the cursor used, in a box."""
        self.spawn(self._references())
        return True

    async def _references(self) -> None:
        answer = await self._ask("textDocument/references", {"context": {"includeDeclaration": True}})
        if answer is None:
            return
        sync, result = answer
        places = sorted(locations(result))
        if not places:
            self._say(tr("No references found"))
            return
        await self._choose_location(tr("References"), places, sync)

    async def on_symbol_info(self, event: SymbolInfo) -> bool:
        """*Symbol info*: what the language server says about the name at the cursor, shown beside it."""
        self.spawn(self._symbol_info())
        return True

    async def _symbol_info(self) -> None:
        answer = await self._ask("textDocument/hover")
        if answer is None:
            return
        text = hover_text(answer[1])
        if not text:
            self._say(tr("The language server has nothing to say about this"))
            return
        self._show_beside(text)

    def _show_beside(self, text: str) -> None:
        """*text* beside the cursor as its tooltip, until the next key: what
        :meth:`tooltip_at` says there while the cursor and the text stay."""
        self._hover = (self.line, self.col, self.revision, text)
        app = self.application
        if app is not None and app.focused is self:
            app.show_focus_tooltip()

    def hover_here(self) -> str:
        """The last *Symbol info*, while the cursor and the text are where it was asked."""
        hover = self._hover
        if hover is None or hover[:3] != (self.line, self.col, self.revision):
            return ""
        return hover[3]

    # -- going ---------------------------------------------------------------------

    async def go_to_location(self, place: Location, encoding: str, *, remember: bool = True) -> bool:
        """The cursor to *place*, in whichever editor holds its file -- opened
        if none does.  True once there.

        Where the cursor was is taken before going: in a project the editor
        going is this one, showing the other file by then."""
        here = (self.path, self._pos())
        editor = await self._editor_for(place.path)
        if editor is None:
            return False
        lines = editor.document.lines
        line = min(place.line, len(lines) - 1)
        index = protocol.from_character(lines[line], place.character, encoding)
        if remember:
            BACK.append(here)
            del BACK[:-BACK_LIMIT]
        editor._land(Pos(line, index))
        return True

    def _land(self, pos: Pos) -> None:
        """The cursor to *pos*, held within the text, with the keyboard."""
        lines = self.document.lines
        line = max(0, min(pos.line, len(lines) - 1))
        self._moved()
        self._go(Pos(line, max(0, min(pos.index, len(lines[line])))))
        self.focus()

    async def _editor_for(self, path: Path | None) -> Any:
        """The editor on *path*: this one, one already open (brought to the
        front), or one opened now; None when it cannot be.

        In a project (File > Projects) the file's tab instead, in the same
        window -- the one it has, or a new one (``ProjectWindow.open_file``) --
        and the editor is this one, showing it: a project keeps its files
        together, as an IDE's go-to-definition does."""
        if path is None or _same(path, self.path):
            return self
        from navigator.widgets.editor.project_window import ProjectWindow

        window = self.parent
        if isinstance(window, ProjectWindow):
            return window.editor if await window.open_file(path) else None
        app = self.application
        desktop = getattr(getattr(app, "shell", None), "desktop", None)
        if desktop is None:
            return None
        from navigator.widgets.editor.file_editor.file_editor import FileEditor

        for window in desktop.windows():
            editor = getattr(window, "editor", None)
            if isinstance(editor, FileEditor) and _same(editor.path, path):
                desktop.activate(window)
                return editor
        from navigator.lib.config.file_history import open_editor

        try:
            window = await open_editor(desktop, path)
        except OSError as error:
            self._say(f"{path}: {error.strerror or error}")
            return None
        return getattr(window, "editor", None)

    async def on_go_back(self, event: GoBack) -> bool:
        """*Go back*: the cursor back to where the last jump left from (:data:`BACK`), in whichever editor
        holds that file."""
        if BACK:
            path, pos = BACK.pop()
            self.spawn(self._go_back_to(path, pos))
        return True

    async def _go_back_to(self, path: Path | None, pos: Pos) -> None:
        editor = await self._editor_for(path)
        if editor is not None:
            editor._land(pos)

    # -- a box of places -------------------------------------------------------------

    async def _choose_location(self, title: str, places: list[Location], sync: TextSync) -> None:
        """*places* in a box, as many as the screen holds; the one chosen gone to."""
        from navml.widgets.menu.popup_menu import PopupMenu
        from navml.widgets.menu.sub_menu import SubMenu

        app = self.application
        window = self.parent
        if app is None or window is None:
            return
        places = places[:max(1, app.root.height - 4)]
        texts = await self._line_texts(places)
        root = sync.client.root
        menu = SubMenu()
        for index, place in enumerate(places):
            try:
                name = str(place.path.relative_to(root))
            except ValueError:
                name = str(place.path)
            entry = f"{name}:{place.line + 1}:{place.character + 1}  {texts.get((place.path, place.line), '').strip()}"
            entry = entry.replace("~", "")
            if len(entry) > ENTRY_WIDTH:
                entry = entry[:ENTRY_WIDTH - 1] + "…"
            menu.add_item(entry, GotoLocation(index=index))
        self._offered = (places, sync.client.encoding)
        width, height = PopupMenu.measure(menu, app, self, title)
        ox, oy = window.offset()
        x = ox + window.x + max(0, (window.width - width) // 2)
        y = oy + window.y + max(0, (window.height - height) // 2)
        chosen = await PopupMenu(menu, x, y, behind=self, title=title).execute(app)
        if chosen is not None and isinstance(chosen.command, GotoLocation):
            await self.emit(chosen.command)

    async def _line_texts(self, places: list[Location]) -> dict[tuple[Path, int], str]:
        """Each place's line: from an editor holding its file, else read from disk on a thread."""
        from navigator.widgets.editor.file_editor.file_editor import FileEditor

        found: dict[tuple[Path, int], str] = {}
        open_texts: dict[str, list[str]] = {}
        app = self.application
        desktop = getattr(getattr(app, "shell", None), "desktop", None)
        editors = [self]
        if desktop is not None:
            editors += [w.editor for w in desktop.windows() if isinstance(getattr(w, "editor", None), FileEditor)]
        for editor in editors:
            if editor.path is not None:
                open_texts.setdefault(os.path.normpath(os.path.abspath(editor.path)), editor.document.lines)
        wanted: dict[Path, set[int]] = {}
        for place in places:
            lines = open_texts.get(os.path.normpath(os.path.abspath(place.path)))
            if lines is not None:
                if place.line < len(lines):
                    found[(place.path, place.line)] = lines[place.line]
            else:
                wanted.setdefault(place.path, set()).add(place.line)
        if wanted:
            found.update(await asyncio.to_thread(_read_lines, wanted))
        return found

    async def on_goto_location(self, event: GotoLocation) -> bool:
        """The cursor to the place chosen from the last box of locations, by *event*'s index."""
        offered = self._offered
        if offered is not None and 0 <= event.index < len(offered[0]):
            places, encoding = offered
            self.spawn(self.go_to_location(places[event.index], encoding))
        return True
