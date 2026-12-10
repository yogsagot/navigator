"""The language server's edits (not DN's): formatting, renaming, code actions.

Asking goes through :func:`navigator.widgets.editor.language.symbols.request`;
what comes back is edits, made here:

- :func:`apply_text_edits` makes a ``TextEdit[]`` in one text -- every place
  read against the text as it stands before any is made, then made from the
  last back, so each leaves the others' places as they were -- as one undo
  step, the cursor carried along (``FileEditor.replace``);
- :func:`apply_workspace_edit` makes a ``WorkspaceEdit``: each file's in the
  editor holding it, opened if none does -- left unsaved, for the user to
  look at and save or undo, as an IDE leaves them -- and the window it was
  asked from brought back.  Files to create, rename or delete are not made,
  and said so.

*Format* (Ctrl+Alt+L) asks ``formatting`` (``rangeFormatting`` over a marked
stream block's lines, when offered); *Rename* (Shift+F6) asks
``prepareRename`` when offered, then the new name in DN's ``InputBox``, then
``rename``; *Code actions* (Alt+Enter) offers what ``codeAction`` answers for
the cursor -- or the block -- with the problems there, resolving an action
with neither edit nor command, and runs a command through
``workspace/executeCommand``, whose edits come back as ``workspace/applyEdit``
(the client's ``apply_edit``, :func:`~navigator.widgets.editor.language.extension.offer_edits`).
"""

from __future__ import annotations

import re
from typing import Any

from navkit.i18n import tr

from navigator.lib.editor.document import Pos
from navigator.lib.editor.lsp import protocol
from navigator.lib.editor.lsp.client import LanguageClient
from navigator.lib.editor.lsp.requests import Action, TextEdit, code_actions, text_edits, workspace_edit
from navigator.widgets.editor.commands import CodeActions, FormatText, RenameSymbol
from navigator.widgets.editor.language import extension
from navigator.widgets.editor.language.problems import problems, say

#: A name's characters, either side of the cursor: what *Rename* offers to change.
NAME_BEFORE = re.compile(r"[\w$]*$")
NAME_AFTER = re.compile(r"^[\w$]*")
#: How wide an action's entry may be.
ACTION_WIDTH = 70


# -- making edits ---------------------------------------------------------------


def _place(editor: Any, point: tuple[int, int], encoding: str) -> Pos:
    """A protocol ``(line, character)`` as a place in *editor*'s text, held within it."""
    lines = editor.document.lines
    line, character = point
    if line >= len(lines):
        return Pos(len(lines) - 1, len(lines[-1]))
    return Pos(line, protocol.from_character(lines[line], character, encoding))


def placed_edits(editor: Any, edits: list[TextEdit] | tuple[TextEdit, ...],
                 encoding: str) -> list[tuple[Pos, Pos, str]]:
    """*edits* as places in *editor*'s text as it stands: ``(start, end, text)``."""
    placed = []
    for edit in edits:
        start, end = _place(editor, edit.start, encoding), _place(editor, edit.end, encoding)
        placed.append((start, max(start, end), edit.text))
    return placed


def apply_text_edits(editor: Any, edits: list[TextEdit], encoding: str) -> None:
    """A ``TextEdit[]`` made in *editor*'s text, one undo step."""
    editor.replace(placed_edits(editor, edits, encoding))


async def apply_workspace_edit(editor: Any, edit: Any, encoding: str) -> bool:
    """A ``WorkspaceEdit`` made, each file's in its editor; whether anything was."""
    files, skipped = workspace_edit(edit)
    if skipped:
        say(editor, tr("Some of the changes were not made: files to create, rename or delete"))
    if not files:
        return False
    # Where it was asked from, gone back to after: in a project the
    # editor shows each file's tab in turn.
    home = editor.path
    for path, edits in files.items():
        target = await editor.editor_for(path)
        if target is not None:
            apply_text_edits(target, edits, encoding)
    target = await editor.editor_for(home)
    if target is not None:
        target.bring_forward()
    return True


def _range_of(editor: Any, start: Pos, end: Pos, encoding: str) -> dict[str, Any]:
    lines = editor.document.lines

    def point(pos: Pos) -> dict[str, int]:
        return {"line": pos.line, "character": protocol.to_character(lines[pos.line], pos.index, encoding)}

    return {"start": point(start), "end": point(end)}


# -- formatting --------------------------------------------------------------------


async def on_format_text(editor: Any, command: FormatText) -> bool:
    """*Format*: the language server's formatting of the block, or of the whole text without one, applied
    on a task."""
    editor.spawn(_format(editor))
    return True


async def _format(editor: Any) -> None:
    from navigator.widgets.editor.language.symbols import request

    sync = extension.ready(editor)
    if sync is None:
        return
    client = sync.client
    options = {"tabSize": editor.tab_size, "insertSpaces": not editor.insert_tabs}
    block = editor.selection()
    if block is not None and client.offers("documentRangeFormattingProvider"):
        params = {"textDocument": {"uri": sync.uri}, "options": options,
                  "range": _range_of(editor, block[0], block[1], client.encoding)}
        answer = await request(editor, "textDocument/rangeFormatting", params)
    else:
        answer = await request(editor, "textDocument/formatting",
                               {"textDocument": {"uri": sync.uri}, "options": options})
    if answer is None:
        return
    edits = text_edits(answer[1])
    if not edits:
        say(editor, tr("Formatting changed nothing"))
        return
    apply_text_edits(editor, edits, client.encoding)


# -- renaming ------------------------------------------------------------------------


def name_here(editor: Any) -> tuple[int, int]:
    """Where the name at the cursor starts and ends on its line."""
    text = editor.document.lines[editor.line]
    index = editor.position().index
    before = NAME_BEFORE.search(text[:index])
    after = NAME_AFTER.search(text[index:])
    return (index - (len(before.group()) if before else 0), index + (len(after.group()) if after else 0))


async def on_rename_symbol(editor: Any, command: RenameSymbol) -> bool:
    """*Rename symbol*: a new name asked for the name at the cursor, and the language server's edits
    applied in every file they touch."""
    editor.spawn(_rename(editor))
    return True


async def _rename(editor: Any) -> None:
    from navigator.widgets.editor.language.symbols import ask
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    sync = extension.ready(editor)
    app = editor.application
    if sync is None or app is None:
        return
    start, end = name_here(editor)
    name = editor.document.lines[editor.line][start:end]
    provider = sync.client.capabilities.get("renameProvider")
    if isinstance(provider, dict) and provider.get("prepareProvider"):
        answer = await ask(editor, "textDocument/prepareRename")
        if answer is None:
            return
        result = answer[1]
        if not result:
            say(editor, tr("This cannot be renamed"))
            return
        if isinstance(result, dict) and isinstance(result.get("placeholder"), str):
            name = result["placeholder"]
    if not name:
        say(editor, tr("This cannot be renamed"))
        return
    box = EditLineDialog(name, history="rename_symbol", caption=tr("~N~ew name"))
    box.title = tr("Rename symbol")
    box.help_topic = "editor.md#language-servers"
    new = await box.execute(app)
    if not new or not new.strip() or new.strip() == name:
        return
    answer = await ask(editor, "textDocument/rename", {"newName": new.strip()})
    if answer is None:
        return
    if not await apply_workspace_edit(editor, answer[1], answer[0].client.encoding):
        say(editor, tr("Nothing was renamed"))


# -- code actions ----------------------------------------------------------------------


def _problems_as_sent(editor: Any, first: int, last: int, encoding: str) -> list[dict[str, Any]]:
    """The problems on lines *first* to *last* as the server sent them,
    their ranges where they are now."""
    sent = []
    for problem in problems(editor):
        if problem.end.line < first or problem.start.line > last:
            continue
        item: dict[str, Any] = dict(problem.raw) if isinstance(problem.raw, dict) else {"message": problem.message}
        item["range"] = _range_of(editor, problem.start, problem.end, encoding)
        sent.append(item)
    return sent


async def on_code_actions(editor: Any, command: CodeActions) -> bool:
    """*Code actions*: what the language server offers for the block or the cursor, in a box, the one
    chosen run."""
    editor.spawn(_code_actions(editor))
    return True


async def _code_actions(editor: Any) -> None:
    from navigator.widgets.editor.language.symbols import request

    sync = extension.ready(editor)
    if sync is None:
        return
    client = sync.client
    block = editor.selection()
    start, end = block if block is not None else (editor.position(), editor.position())
    params = {"textDocument": {"uri": sync.uri},
              "range": _range_of(editor, start, end, client.encoding),
              "context": {"diagnostics": _problems_as_sent(editor, start.line, end.line, client.encoding),
                          "triggerKind": 1}}
    answer = await request(editor, "textDocument/codeAction", params)
    if answer is None:
        return
    actions = code_actions(answer[1])
    if not actions:
        say(editor, tr("The language server offers nothing to do here"))
        return
    chosen = await _choose_action(editor, actions)
    if chosen is not None:
        await run_action(editor, chosen, client)


async def _choose_action(editor: Any, actions: list[Action]) -> Action | None:
    from navml.widgets.menu.popup_menu import PopupMenu
    from navml.widgets.menu.sub_menu import SubMenu

    app = editor.application
    if app is None:
        return None
    menu = SubMenu()
    offered: dict[int, Action] = {}
    for action in actions[:max(1, app.root.height - 4)]:
        entry = action.title.replace("~", "")
        if len(entry) > ACTION_WIDTH:
            entry = entry[:ACTION_WIDTH - 1] + "…"
        offered[id(menu.add_item(entry))] = action
    title = tr("Code actions")
    width, height = PopupMenu.measure(menu, app, editor, title)
    x, y = editor.cursor_screen()
    x = max(0, min(x, app.root.width - width))
    y = y + 1 if y + 1 + height <= app.root.height else max(0, y - height)
    chosen = await PopupMenu(menu, x, y, behind=editor, title=title).execute(app)
    return offered.get(id(chosen)) if chosen is not None else None


async def run_action(editor: Any, action: Action, client: LanguageClient) -> None:
    """*action* done: resolved first if it came with neither edit nor
    command, then its edit made, then its command run on the server."""
    from navigator.widgets.editor.language.symbols import request

    edit, command = action.edit, action.command
    provider = client.capabilities.get("codeActionProvider")
    if edit is None and command is None and isinstance(provider, dict) and provider.get("resolveProvider"):
        answer = await request(editor, "codeAction/resolve", action.item)
        if answer is None:
            return
        resolved = answer[1] if isinstance(answer[1], dict) else {}
        edit, command = resolved.get("edit"), resolved.get("command")
    if edit is not None:
        await apply_workspace_edit(editor, edit, client.encoding)
    if isinstance(command, dict) and isinstance(command.get("command"), str):
        params: dict[str, Any] = {"command": command["command"]}
        if "arguments" in command:
            params["arguments"] = command["arguments"]
        await request(editor, "workspace/executeCommand", params)
