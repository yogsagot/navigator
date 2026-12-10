"""The language server's answers about a name (not DN's): its definition, its uses, what it is.

Each command asks the server the text is open on
(:mod:`navigator.widgets.editor.language.extension`) about the place at the
cursor, on a task, and acts on the answer:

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
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator.lib.editor.document import Pos
from navigator.lib.editor.lsp import protocol
from navigator.lib.editor.lsp.client import ServerError
from navigator.lib.editor.lsp.requests import Location, hover_text, locations, position
from navigator.lib.editor.lsp.sync import TextSync
from navigator.widgets.editor.commands import (
    CodeActions,
    Complete,
    FindReferences,
    FormatText,
    GoBack,
    GotoDefinition,
    GotoLocation,
    ParameterInfo,
    RenameSymbol,
    SymbolInfo,
)
from navigator.widgets.editor.language import extension
from navigator.widgets.editor.language.problems import say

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


@dataclass
class ViewState:
    """What the language server's commands keep for one view."""

    #: The places the last definition or references box offered, and their encoding.
    offered: tuple[list[Location], str] | None = None
    #: A signature is showing: each character typed asks for it again.
    signature_on: bool = False


def state(editor: Any) -> ViewState:
    """*editor*'s :class:`ViewState`."""
    return editor.view_state(extension.NAME, ViewState)


def refusal(editor: Any, command: Any) -> str:
    """Why one of the server's commands cannot run now, "" when it can."""
    if isinstance(command, GoBack):
        return "" if BACK else tr("Nothing to go back to")
    provider = PROVIDERS.get(type(command))
    if provider is None:
        return ""
    editor.marks_seen  # the server becoming ready is reported through it
    sync = extension.ready(editor)
    if sync is None:
        return tr("This text is not open on a language server")
    if not sync.client.offers(provider):
        return tr("The language server does not offer this")
    return ""


# -- asking ----------------------------------------------------------------------


async def ask(editor: Any, method: str, extra: dict[str, Any] | None = None, *,
              quiet: bool = False) -> tuple[TextSync, Any] | None:
    """The server's answer about the cursor's place, or None -- said, unless
    *quiet* (a question typing asked, not the user) -- when there is none."""
    sync = extension.ready(editor)
    if sync is None:
        return None
    line = editor.line
    params = position(sync.uri, editor.document.lines[line], line, editor.position().index, sync.client.encoding)
    if extra:
        params.update(extra)
    return await request(editor, method, params, quiet=quiet)


async def request(editor: Any, method: str, params: Any, *, quiet: bool = False) -> tuple[TextSync, Any] | None:
    """:func:`ask` with *params* of its own: the server's answer, or None."""
    sync = extension.ready(editor)
    if sync is None:
        return None
    sync.flush()  # the server answers about the text as it is now
    try:
        return sync, await asyncio.wait_for(sync.client.request(method, params), REQUEST_TIMEOUT)
    except (ServerError, ConnectionError, asyncio.TimeoutError) as error:
        if quiet:
            return None
        say(editor, tr("The language server could not answer: {why}").format(
            why=str(error) or tr("it took too long")))
        return None


# -- the commands ------------------------------------------------------------------


async def on_goto_definition(editor: Any, command: GotoDefinition) -> bool:
    """*Go to definition*: the cursor to where the language server says the name at it is defined; several
    places are offered in a box."""
    editor.spawn(_definition(editor))
    return True


async def _definition(editor: Any) -> None:
    answer = await ask(editor, "textDocument/definition")
    if answer is None:
        return
    sync, result = answer
    places = locations(result)
    if not places:
        say(editor, tr("No definition found"))
    elif len(places) == 1:
        await go_to_location(editor, places[0], sync.client.encoding)
    else:
        await choose_location(editor, tr("Definitions"), places, sync)


async def on_find_references(editor: Any, command: FindReferences) -> bool:
    """*Find references*: every place the language server finds the name at the cursor used, in a box."""
    editor.spawn(_references(editor))
    return True


async def _references(editor: Any) -> None:
    answer = await ask(editor, "textDocument/references", {"context": {"includeDeclaration": True}})
    if answer is None:
        return
    sync, result = answer
    places = sorted(locations(result))
    if not places:
        say(editor, tr("No references found"))
        return
    await choose_location(editor, tr("References"), places, sync)


async def on_symbol_info(editor: Any, command: SymbolInfo) -> bool:
    """*Symbol info*: what the language server says about the name at the cursor, shown beside it."""
    editor.spawn(_symbol_info(editor))
    return True


async def _symbol_info(editor: Any) -> None:
    answer = await ask(editor, "textDocument/hover")
    if answer is None:
        return
    text = hover_text(answer[1])
    if not text:
        say(editor, tr("The language server has nothing to say about this"))
        return
    editor.show_beside(text)


# -- going ---------------------------------------------------------------------


async def go_to_location(editor: Any, place: Location, encoding: str, *, remember: bool = True) -> bool:
    """The cursor to *place*, in whichever editor holds its file -- opened
    if none does.  True once there.

    Where the cursor was is taken before going: in a project the editor
    going is this one, showing the other file by then."""
    here = (editor.path, editor.position())
    target = await editor.editor_for(place.path)
    if target is None:
        return False
    lines = target.document.lines
    line = min(place.line, len(lines) - 1)
    index = protocol.from_character(lines[line], place.character, encoding)
    if remember:
        BACK.append(here)
        del BACK[:-BACK_LIMIT]
    target.go_to(Pos(line, index))
    return True


async def on_go_back(editor: Any, command: GoBack) -> bool:
    """*Go back*: the cursor back to where the last jump left from (:data:`BACK`), in whichever editor
    holds that file."""
    if BACK:
        path, pos = BACK.pop()
        editor.spawn(_go_back_to(editor, path, pos))
    return True


async def _go_back_to(editor: Any, path: Path | None, pos: Pos) -> None:
    target = await editor.editor_for(path)
    if target is not None:
        target.go_to(pos)


# -- a box of places -------------------------------------------------------------


async def choose_location(editor: Any, title: str, places: list[Location], sync: TextSync) -> None:
    """*places* in a box, as many as the screen holds; the one chosen gone to."""
    from navml.widgets.menu.popup_menu import PopupMenu
    from navml.widgets.menu.sub_menu import SubMenu

    app = editor.application
    window = editor.parent
    if app is None or window is None:
        return
    places = places[:max(1, app.root.height - 4)]
    texts = await _line_texts(editor, places)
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
    state(editor).offered = (places, sync.client.encoding)
    width, height = PopupMenu.measure(menu, app, editor, title)
    ox, oy = window.offset()
    x = ox + window.x + max(0, (window.width - width) // 2)
    y = oy + window.y + max(0, (window.height - height) // 2)
    chosen = await PopupMenu(menu, x, y, behind=editor, title=title).execute(app)
    if chosen is not None and isinstance(chosen.command, GotoLocation):
        await editor.emit(chosen.command)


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


async def _line_texts(editor: Any, places: list[Location]) -> dict[tuple[Path, int], str]:
    """Each place's line: from an editor holding its file, else read from disk on a thread."""
    found: dict[tuple[Path, int], str] = {}
    open_texts: dict[str, list[str]] = {}
    for each in editor.open_editors():
        if each.path is not None:
            open_texts.setdefault(os.path.normpath(os.path.abspath(each.path)), each.document.lines)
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


async def on_goto_location(editor: Any, command: GotoLocation) -> bool:
    """The cursor to the place chosen from the last box of locations, by *command*'s index."""
    offered = state(editor).offered
    if offered is not None and 0 <= command.index < len(offered[0]):
        places, encoding = offered
        editor.spawn(go_to_location(editor, places[command.index], encoding))
    return True
