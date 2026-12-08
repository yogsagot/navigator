"""The language server's edits (not DN's): formatting, renaming, code actions.

A mixin of :class:`FileEditor` (``navkit.widget.Mixin``): methods only; its state,
keys and ``checks`` are in ``file_editor.py``.  Asking goes through
:meth:`Symbols._request`; what comes back is edits, made here:

- :meth:`apply_text_edits` makes a ``TextEdit[]`` in this text -- every place
  read against the text as it stands before any is made, then made from the
  last back, so each leaves the others' places as they were -- as one undo
  step, the cursor carried along;
- :meth:`apply_workspace_edit` makes a ``WorkspaceEdit``: each file's in the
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
(:func:`server_edit`, the client's ``apply_edit``).
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any

from navkit.i18n import tr

from navigator.lib.editor.document import Pos, shifted
from navigator.lib.editor.lsp import protocol
from navigator.lib.editor.lsp.client import LanguageClient
from navigator.lib.editor.lsp.requests import Action, TextEdit, code_actions, text_edits, workspace_edit
from navigator.widgets.editor.commands import CodeActions, FormatText, RenameSymbol

# The surface is a stub with no module of its own, by design (navml.surface).
# pyright: reportMissingModuleSource=false
if TYPE_CHECKING:
    from navigator.widgets.editor.file_editor.file_editor_surface import FileEditor as _Base
else:
    from navkit.widget import Mixin as _Base

#: A name's characters, either side of the cursor: what *Rename* offers to change.
NAME_BEFORE = re.compile(r"[\w$]*$")
NAME_AFTER = re.compile(r"^[\w$]*")
#: How wide an action's entry may be.
ACTION_WIDTH = 70


class Refactoring(_Base):
    """The language server's edits (not DN's): formatting, renaming, code actions."""

    # -- making edits ---------------------------------------------------------------

    def _place(self, point: tuple[int, int], encoding: str) -> Pos:
        """A protocol ``(line, character)`` as a place in this text, held within it."""
        lines = self.document.lines
        line, character = point
        if line >= len(lines):
            return Pos(len(lines) - 1, len(lines[-1]))
        return Pos(line, protocol.from_character(lines[line], character, encoding))

    def placed_edits(self, edits: list[TextEdit] | tuple[TextEdit, ...], encoding: str) -> list[tuple[Pos, Pos, str]]:
        """*edits* as places in this text as it stands: ``(start, end, text)``."""
        placed = []
        for edit in edits:
            start, end = self._place(edit.start, encoding), self._place(edit.end, encoding)
            placed.append((start, max(start, end), edit.text))
        return placed

    def apply_placed(self, placed: list[tuple[Pos, Pos, str]], *, main: int | None = None) -> None:
        """*placed* made, one undo step: from the last back -- two at one place
        in the order given -- each text's breaks made the file's own.  The
        cursor ends after edit *main*'s text when one is named, else where it
        was, carried along."""
        if not placed:
            return
        order = sorted(range(len(placed)), key=lambda n: (placed[n][0], n), reverse=True)
        cursor: Pos | None = None if main is not None else self._pos()
        newline = self.document.newline
        self._moved()
        self._begin()
        for number in order:
            start, end, text = placed[number]
            if end > start:
                self.buffer.delete(start, end)
                if cursor is not None:
                    cursor = shifted(cursor, "delete", start, end)
            if text:
                stop = self.buffer.insert(start, text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", newline))
                if cursor is not None:
                    cursor = shifted(cursor, "insert", start, stop)
            else:
                stop = start
            if number == main:
                cursor = stop
        self._end()
        lines = self.document.lines
        assert cursor is not None
        line = min(cursor.line, len(lines) - 1)
        self._go(Pos(line, min(cursor.index, len(lines[line]))))

    def apply_text_edits(self, edits: list[TextEdit], encoding: str) -> None:
        """A ``TextEdit[]`` made in this text, one undo step."""
        self.apply_placed(self.placed_edits(edits, encoding))

    async def apply_workspace_edit(self, edit: Any, encoding: str) -> bool:
        """A ``WorkspaceEdit`` made, each file's in its editor; whether anything was."""
        files, skipped = workspace_edit(edit)
        if skipped:
            self._say(tr("Some of the changes were not made: files to create, rename or delete"))
        if not files:
            return False
        # Where it was asked from, gone back to after: in a project the
        # editor shows each file's tab in turn.
        home = self.path
        for path, edits in files.items():
            editor = await self._editor_for(path)
            if editor is not None:
                editor.apply_text_edits(edits, encoding)
        editor = await self._editor_for(home)
        if editor is not None:
            desktop = getattr(getattr(self.application, "shell", None), "desktop", None)
            if desktop is not None and editor.parent is not None and editor.parent.parent is not None:
                desktop.activate(editor.parent)
            editor.focus()
        return True

    def _range_of(self, start: Pos, end: Pos, encoding: str) -> dict[str, Any]:
        lines = self.document.lines

        def point(pos: Pos) -> dict[str, int]:
            return {"line": pos.line, "character": protocol.to_character(lines[pos.line], pos.index, encoding)}

        return {"start": point(start), "end": point(end)}

    # -- formatting --------------------------------------------------------------------

    async def on_format_text(self, event: FormatText) -> bool:
        """*Format*: the language server's formatting of the block, or of the whole text without one, applied
        on a task."""
        self.spawn(self._format())
        return True

    async def _format(self) -> None:
        sync = self._ready()
        if sync is None:
            return
        client = sync.client
        options = {"tabSize": self.tab_size, "insertSpaces": not self.insert_tabs}
        block = None if self.column_block is not None or self.block_hidden else self.block
        if block is not None and client.offers("documentRangeFormattingProvider"):
            params = {"textDocument": {"uri": sync.uri}, "options": options,
                      "range": self._range_of(block[0], block[1], client.encoding)}
            answer = await self._request("textDocument/rangeFormatting", params)
        else:
            answer = await self._request("textDocument/formatting",
                                         {"textDocument": {"uri": sync.uri}, "options": options})
        if answer is None:
            return
        edits = text_edits(answer[1])
        if not edits:
            self._say(tr("Formatting changed nothing"))
            return
        self.apply_text_edits(edits, client.encoding)

    # -- renaming ------------------------------------------------------------------------

    def name_here(self) -> tuple[int, int]:
        """Where the name at the cursor starts and ends on its line."""
        text = self.document.lines[self.line]
        index = self._pos().index
        before = NAME_BEFORE.search(text[:index])
        after = NAME_AFTER.search(text[index:])
        return (index - (len(before.group()) if before else 0), index + (len(after.group()) if after else 0))

    async def on_rename_symbol(self, event: RenameSymbol) -> bool:
        """*Rename symbol*: a new name asked for the name at the cursor, and the language server's edits
        applied in every file they touch."""
        self.spawn(self._rename())
        return True

    async def _rename(self) -> None:
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        sync = self._ready()
        app = self.application
        if sync is None or app is None:
            return
        start, end = self.name_here()
        name = self.document.lines[self.line][start:end]
        provider = sync.client.capabilities.get("renameProvider")
        if isinstance(provider, dict) and provider.get("prepareProvider"):
            answer = await self._ask("textDocument/prepareRename")
            if answer is None:
                return
            result = answer[1]
            if not result:
                self._say(tr("This cannot be renamed"))
                return
            if isinstance(result, dict) and isinstance(result.get("placeholder"), str):
                name = result["placeholder"]
        if not name:
            self._say(tr("This cannot be renamed"))
            return
        box = EditLineDialog(name, history="rename_symbol", caption=tr("~N~ew name"))
        box.title = tr("Rename symbol")
        box.help_topic = "editor.md#language-servers"
        new = await box.execute(app)
        if not new or not new.strip() or new.strip() == name:
            return
        answer = await self._ask("textDocument/rename", {"newName": new.strip()})
        if answer is None:
            return
        if not await self.apply_workspace_edit(answer[1], answer[0].client.encoding):
            self._say(tr("Nothing was renamed"))

    # -- code actions ----------------------------------------------------------------------

    def _problems_as_sent(self, first: int, last: int, encoding: str) -> list[dict[str, Any]]:
        """The problems on lines *first* to *last* as the server sent them,
        their ranges where they are now."""
        sent = []
        for problem in self.problems:
            if problem.end.line < first or problem.start.line > last:
                continue
            item: dict[str, Any] = dict(problem.raw) if isinstance(problem.raw, dict) else {"message": problem.message}
            item["range"] = self._range_of(problem.start, problem.end, encoding)
            sent.append(item)
        return sent

    async def on_code_actions(self, event: CodeActions) -> bool:
        """*Code actions*: what the language server offers for the block or the cursor, in a box, the one
        chosen run."""
        self.spawn(self._code_actions())
        return True

    async def _code_actions(self) -> None:
        sync = self._ready()
        if sync is None:
            return
        client = sync.client
        block = None if self.column_block is not None or self.block_hidden else self.block
        start, end = block if block is not None else (self._pos(), self._pos())
        params = {"textDocument": {"uri": sync.uri},
                  "range": self._range_of(start, end, client.encoding),
                  "context": {"diagnostics": self._problems_as_sent(start.line, end.line, client.encoding),
                              "triggerKind": 1}}
        answer = await self._request("textDocument/codeAction", params)
        if answer is None:
            return
        actions = code_actions(answer[1])
        if not actions:
            self._say(tr("The language server offers nothing to do here"))
            return
        chosen = await self._choose_action(actions)
        if chosen is not None:
            await self.run_action(chosen, client)

    async def _choose_action(self, actions: list[Action]) -> Action | None:
        from navml.widgets.menu.popup_menu import PopupMenu
        from navml.widgets.menu.sub_menu import SubMenu

        app = self.application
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
        width, height = PopupMenu.measure(menu, app, self, title)
        x, y = self.cursor_cell()
        ox, oy = self.offset()
        x, y = ox + self.x + x, oy + self.y + y
        x = max(0, min(x, app.root.width - width))
        y = y + 1 if y + 1 + height <= app.root.height else max(0, y - height)
        chosen = await PopupMenu(menu, x, y, behind=self, title=title).execute(app)
        return offered.get(id(chosen)) if chosen is not None else None

    async def run_action(self, action: Action, client: LanguageClient) -> None:
        """*action* done: resolved first if it came with neither edit nor
        command, then its edit made, then its command run on the server."""
        edit, command = action.edit, action.command
        provider = client.capabilities.get("codeActionProvider")
        if edit is None and command is None and isinstance(provider, dict) and provider.get("resolveProvider"):
            answer = await self._request("codeAction/resolve", action.item)
            if answer is None:
                return
            resolved = answer[1] if isinstance(answer[1], dict) else {}
            edit, command = resolved.get("edit"), resolved.get("command")
        if edit is not None:
            await self.apply_workspace_edit(edit, client.encoding)
        if isinstance(command, dict) and isinstance(command.get("command"), str):
            params: dict[str, Any] = {"command": command["command"]}
            if "arguments" in command:
                params["arguments"] = command["arguments"]
            await self._request("workspace/executeCommand", params)

    def offer_edits(self, client: LanguageClient) -> None:
        """Let *client*'s ``workspace/applyEdit`` requests be made by an editor:
        the one with the keyboard, else this one."""
        if client.apply_edit is not None:
            return
        app = self.application

        async def apply(edit: Any) -> bool:
            from navigator.widgets.editor.file_editor.file_editor import FileEditor

            focused = getattr(app, "focused", None)
            editor = focused if isinstance(focused, FileEditor) else self
            if editor.application is None:
                return False
            return await editor.apply_workspace_edit(edit, client.encoding)

        client.apply_edit = apply
