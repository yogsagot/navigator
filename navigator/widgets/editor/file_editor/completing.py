"""The language server's completions and signatures (not DN's).

A mixin of :class:`FileEditor` (``navkit.widget.Mixin``): methods only; its state,
keys and ``checks`` are in ``file_editor.py``.  Asking goes through
:meth:`Symbols._ask` (``symbols.py``), as a definition's does.

- *Complete* (Ctrl+Space, or a character the server names as a trigger --
  ``.`` mostly -- typed) asks for the names that can go at the cursor; those
  starting with the name already typed before it are offered in a filterable
  ``PopupMenu`` under the cursor, which narrows as more is typed into it.  The
  one chosen replaces that name, one undo step.  Asked for, a single one goes
  in at once.
- *Parameter info* (Ctrl+Shift+Space, or ``(`` / ``,`` -- the server's
  triggers -- typed) shows the signature of the call around the cursor beside
  it, the current parameter as a tooltip's key is shown.  Once shown, every
  character typed asks again, so it follows the typing to the next parameter,
  until the server says the cursor is in no call.
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any

from navkit.i18n import tr
from navkit.text import escape_caption
from navkit.tooltip import Markup

from navigator.lib.editor.document import Pos
from navigator.lib.editor.lsp import protocol
from navigator.lib.editor.lsp.requests import Completion, completions, narrowed, signature, text_edits
from navigator.lib.editor.lsp.sync import TextSync
from navigator.widgets.editor.commands import Complete, ParameterInfo

# The surface is a stub with no module of its own, by design (navml.surface).
# pyright: reportMissingModuleSource=false
if TYPE_CHECKING:
    from navigator.widgets.editor.file_editor.file_editor_surface import FileEditor as _Base
else:
    from navkit.widget import Mixin as _Base

#: The name being typed: what a completion replaces when the server does not say.
NAME_BEFORE = re.compile(r"[\w$]*$")
#: How wide a completion's entry may be.
COMPLETION_WIDTH = 60


def _triggers(capabilities: dict[str, Any], provider: str, *keys: str) -> set[str]:
    options = capabilities.get(provider)
    found: set[str] = set()
    if isinstance(options, dict):
        for key in keys:
            value = options.get(key)
            if isinstance(value, list):
                found.update(item for item in value if isinstance(item, str))
    return found


class Completing(_Base):
    """The language server's completions and signatures (not DN's)."""

    def _name_start(self) -> int:
        """Where the name before the cursor starts on its line."""
        text = self.document.lines[self.line]
        index = self._pos().index
        name = NAME_BEFORE.search(text[:index])  # matches always, if only ""
        return index - (len(name.group()) if name is not None else 0)

    def typed_for_language(self, char: str) -> None:
        """A character typed: completion or the signature asked for when the
        server names it as a trigger -- the signature also while it shows."""
        sync = self._ready()
        if sync is None or not char:
            return
        capabilities = sync.client.capabilities
        if char in _triggers(capabilities, "completionProvider", "triggerCharacters"):
            self.spawn(self._complete(char))
        if sync.client.offers("signatureHelpProvider") and (
            self._signature_on
            or char in _triggers(capabilities, "signatureHelpProvider", "triggerCharacters", "retriggerCharacters")
        ):
            self.spawn(self._parameter_info(char))

    # -- completion ------------------------------------------------------------------

    async def on_complete(self, event: Complete) -> bool:
        """*Complete*: the language server asked what may follow at the cursor, on a task; one choice is taken
        at once, several are offered in a box."""
        self.spawn(self._complete(None))
        return True

    async def _complete(self, trigger: str | None) -> None:
        context = {"triggerKind": 2, "triggerCharacter": trigger} if trigger else {"triggerKind": 1}
        answer = await self._ask("textDocument/completion", {"context": context}, quiet=trigger is not None)
        if answer is None:
            return
        sync, result = answer
        # What was typed while the server answered narrows what it offered.
        text = self.document.lines[self.line]
        prefix = text[self._name_start():self._pos().index]
        choices = narrowed(completions(result), prefix)
        if not choices:
            if trigger is None:
                self._say(tr("Nothing to complete here"))
            return
        if len(choices) == 1 and trigger is None:
            await self._accept(choices[0], sync)
            return
        chosen = await self._choose_completion(choices, len(prefix))
        if chosen is not None:
            await self._accept(chosen, sync)

    async def _choose_completion(self, choices: list[Completion], typed: int) -> Completion | None:
        """*choices* in a filterable box under the cursor's name (above it when
        there is no room below); the one chosen, or None."""
        from navml.widgets.menu.popup_menu import PopupMenu
        from navml.widgets.menu.sub_menu import SubMenu

        app = self.application
        if app is None:
            return None
        menu = SubMenu()
        menu.filterable = True
        offered: dict[int, Completion] = {}
        for completion in choices:
            entry = completion.label + (f"  {completion.detail}" if completion.detail else "")
            entry = entry.replace("~", "")
            if len(entry) > COMPLETION_WIDTH:
                entry = entry[:COMPLETION_WIDTH - 1] + "…"
            offered[id(menu.add_item(entry))] = completion
        width, height = PopupMenu.measure(menu, app, self)
        x, y = self.cursor_cell()
        ox, oy = self.offset()
        x, y = ox + self.x + x - typed - 1, oy + self.y + y
        screen = app.root
        x = max(0, min(x, screen.width - width))
        y = y + 1 if y + 1 + height <= screen.height else max(0, y - height)
        chosen = await PopupMenu(menu, x, y, behind=self).execute(app)
        return offered.get(id(chosen)) if chosen is not None else None

    async def _accept(self, completion: Completion, sync: TextSync) -> None:
        """*completion* in place of the name before the cursor -- or from where
        the server said, on this line -- with the edits elsewhere that come with
        it (an import), as one undo step, the cursor after its text.

        A server that sends those edits only when asked (``resolveProvider``)
        is asked for the item first."""
        extra = completion.extra
        provider = sync.client.capabilities.get("completionProvider")
        if not extra and isinstance(provider, dict) and provider.get("resolveProvider") and completion.item:
            answer = await self._request("completionItem/resolve", completion.item, quiet=True)
            if answer is not None and isinstance(answer[1], dict):
                extra = tuple(text_edits(answer[1].get("additionalTextEdits")))
        line = self.line
        text = self.document.lines[line]
        index = self._pos().index
        start = self._name_start()
        if completion.start is not None and completion.start[0] == line:
            start = min(index, protocol.from_character(text, completion.start[1], sync.client.encoding))
        placed = [(Pos(line, start), Pos(line, index), completion.text)]
        placed += self.placed_edits(extra, sync.client.encoding)
        self.apply_placed(placed, main=0)

    # -- the signature -----------------------------------------------------------------

    async def on_parameter_info(self, event: ParameterInfo) -> bool:
        """*Parameter info*: the signature of the call the cursor is in, from the language server, shown
        beside the cursor with the current parameter highlighted."""
        self.spawn(self._parameter_info(None, asked=True))
        return True

    async def _parameter_info(self, trigger: str | None, *, asked: bool = False) -> None:
        context: dict[str, Any] = {"triggerKind": 2 if trigger else 1, "isRetrigger": self._signature_on}
        if trigger:
            context["triggerCharacter"] = trigger
        answer = await self._ask("textDocument/signatureHelp", {"context": context}, quiet=not asked)
        if answer is None:
            return
        sync, result = answer
        label, span, documentation = signature(result, sync.client.encoding)
        if not label:
            self._signature_on = False
            if asked:
                self._say(tr("The cursor is not in a call the language server knows"))
            return
        self._signature_on = True
        if span is not None:
            first, last = span
            text = (escape_caption(label[:first]) + "~" + escape_caption(label[first:last]) + "~"
                    + escape_caption(label[last:]))
        else:
            text = escape_caption(label)
        if documentation:
            text += "\n" + escape_caption(documentation)
        self._show_beside(Markup(text))
