"""The commands, oldest at the top: DN's ``TTHistList`` with ``CommandHistory`` on."""

from __future__ import annotations

from typing import Any

from navkit import glyphs as glyphs_module
from navkit.events import Event, KeyEvent
from navkit.reactive import reactive
from navkit.tooltip import lines

from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.list_viewer import ListViewer

from navigator.lib.config.country import last_used


class Chosen(Event):
    """Enter, or a double click, on a command."""


class Killed(Event):
    """Del on a command (``kbDel``, *Kill*)."""


class HistoryList(ListViewer):
    """A ``■`` beside each command kept from *Kill* (DN's ``+`` flag, navml's
    pinned).  Space marks and unmarks one; Left and Right go to the marked
    one before or after; Del kills."""

    emits = (Chosen, Killed)

    #: The commands marked.
    kept: frozenset[str] = reactive(frozenset())

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        #: When each command was last run, by ``time.time()``: what a row's
        #: tooltip says, which DN's list could not.
        self.used: dict[str, float] = {}
        #: The dialog's *Filter* line, which typing on the list goes to, as
        #: on the process list's (``ColumnList``).
        self.filter_line: InputLine | None = None

    def row_tooltip(self, index: int, item: Any) -> str:
        """The whole command while cut, and when it was last run."""
        when = self.used.get(item, 0.0)
        return lines(super().row_tooltip(index, item), last_used(when))

    def row_text(self, index: int, item: Any) -> str:
        sign = "■" if self.glyphs > glyphs_module.GLYPHS_ASCII else "+"
        return f"{sign if item in self.kept else ' '}{item}"

    async def choose(self) -> bool:
        if self.selected is None:
            return False
        await self.emit(Chosen())
        return True

    def _to_kept(self, step: int) -> None:
        """``ScanMarked``: the next marked command that way."""
        index = self.cursor + step
        while 0 <= index < len(self.items):
            if self.items[index] in self.kept:
                self.cursor = index
                return
            index += step

    async def on_key(self, event: KeyEvent) -> bool:
        line = self.filter_line
        if not self.inert and line is not None:
            typed = event.is_printable and event.char and not (event.alt or event.ctrl) and event.char != " "
            if typed or (event.matches("backspace") and line.value):
                line.focus()
                line.anchor = None
                line.cursor = len(line.value)
                return await line.on_key(event)
            if event.matches("escape") and line.value:
                line.value = ""
                line.cursor = 0
                return True
        if not self.inert:
            if event.matches("space"):
                if self.selected is not None:
                    self.kept = self.kept ^ {self.selected}
                return True
            if event.matches("delete"):
                await self.emit(Killed())
                return True
            if event.matches("left", "right"):
                self._to_kept(-1 if event.key == "left" else 1)
                return True
        return await super().on_key(event)
