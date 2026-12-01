"""What *Commands history* answers, and the changes it makes to the list.

``("run", command)``, ``("drop", command)`` or None.  *Kill* and *Edit* act
on the history (navml's ``HISTORY``, the command line's ``command`` list)
there and then, as ``TTHistList`` did on ``CmdStrings``, and the box stays;
a marked command is kept -- it is pinned -- and *Kill* refuses it, where DN
beeped.  An edited command goes in as the newest, where DN replaced it where
it stood: the store keeps its lists by when.

The *Filter* line over the list (a departure, asked for, as the process
list's) narrows the rows to the commands holding its text, in any case;
:meth:`_load` applies it, so *Kill* and *Edit* keep it.
"""

from __future__ import annotations

from typing import Any

from navkit.glyphs import GLYPHS_UNICODE
from navkit.i18n import tr
from navkit.bidi import display_width
from navkit.reactive import effect, untracked
from navkit.text import caption_runs
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog

from navigator.widgets.shell.command_line.command_line import HISTORY_ID


def matches(command: str, text: str) -> bool:
    """Whether the filter *text* -- any case, anywhere -- is in *command*.
    Empty matches all."""
    text = text.strip().casefold()
    return not text or text in command.casefold()


class CommandHistoryDialog(Dialog):
    """DN's ``CmdHistory``."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._load(None)

    @staticmethod
    def caption_width(text: str) -> int:
        """How many cells *text* takes drawn as a caption, its ``~`` marks gone."""
        return sum(display_width(run) for run, _ in caption_runs(text))

    def mounted(self) -> None:
        super().mounted()
        self.commands.filter_line = self.filter
        self.filter.rows = self.commands
        effect(self, CommandHistoryDialog._follow_filter)

    def _follow_filter(self) -> None:
        """The filter typed: list again, the cursor kept on its command
        while that is still shown."""
        self.filter.value  # noqa: B018 -- what this effect follows
        with untracked():
            self._load(self.commands.selected)

    def clear_filter(self) -> None:
        """The X: the filter emptied, the keyboard to it."""
        self.filter.value = ""
        self.filter.cursor = 0
        self.filter.focus()

    def key_hints(self) -> list[tuple[str, str]]:
        """The list's own keys, which no button shows (DN's ``TTHistList``)."""
        sides = "\u2190\u2192" if self.glyphs >= GLYPHS_UNICODE else "Left/Right"
        return [("Space", tr("Keep")), (sides, tr("Next kept"))]

    def _load(self, focus: str | None) -> None:
        if hasattr(self, "_pinned"):
            # Marks made on the rows shown, kept before the rows change.
            self._sync_pins()
        text = self.filter.value
        commands = [c for c in reversed(HISTORY.entries(HISTORY_ID)) if matches(c, text)]
        self.commands.items = commands
        self.commands.used = HISTORY.used(HISTORY_ID)
        self.commands.kept = frozenset(c for c in commands if HISTORY.is_pinned(HISTORY_ID, c))
        if focus in commands:
            self.commands.cursor = commands.index(focus)
        else:
            self.commands.cursor = max(0, len(commands) - 1)
        self._pinned = self.commands.kept

    def _sync_pins(self) -> None:
        """What Space marked and unmarked, pinned and released in the store."""
        kept = self.commands.kept
        for command in kept ^ self._pinned:
            HISTORY.pin(HISTORY_ID, command, command in kept)
        self._pinned = kept

    def close(self, result: Any = None) -> None:
        self._sync_pins()
        super().close(result)

    def _answer(self, how: str) -> None:
        command = self.commands.selected
        self.close((how, command) if command is not None else None)

    def kill_selected(self) -> None:
        """*Kill*, Del: the command forgotten -- unless it is marked."""
        self._sync_pins()
        command = self.commands.selected
        if command is None or command in self.commands.kept:
            return
        index = self.commands.cursor
        HISTORY.remove(HISTORY_ID, command)
        items = self.commands.items
        self._load(items[index + 1] if index + 1 < len(items) else (items[index - 1] if index else None))
        self.commands.focus()

    async def edit_selected(self) -> None:
        """*Edit*: ``InputBox(dlEditHistory, ...)`` over the command."""
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        self._sync_pins()
        command = self.commands.selected
        if command is None:
            return
        edited = await EditLineDialog(command).execute(self.application)
        if edited is None or not edited.strip() or edited == command:
            self.commands.focus()
            return
        pinned = command in self.commands.kept
        HISTORY.remove(HISTORY_ID, command)
        HISTORY.add(HISTORY_ID, edited)
        if pinned:
            HISTORY.pin(HISTORY_ID, edited)
        self._load(edited)
        self.commands.focus()
