"""The list inside Utilities > Process list: a row per process, under column titles.

A :class:`~navigator.widgets.shell.process_list.ColumnList` (Navigator's, which git's and cron's lists share)
over :class:`navigator_plugin_processes.processes.Row` items; the column widths and sorts below.  Navigator's
own until it became this plugin's (2026-12-10); the base keeps ``ColumnList``, ``SortChosen`` and
``ProcessFilter``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from navkit import glyphs as glyphs_module
from navkit.bidi import display_width, pad_cells
from navkit.events import Event, KeyEvent, MouseClickEvent
from navkit.i18n import tr
from navkit.reactive import computed, reactive
from navkit.screen import Surface
from navkit.style import Style
from navml.widgets.dialog.commands import QuickSearch
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.tree_view import ChosenEvent

from navigator_plugin_processes import processes
from navigator.widgets.manager.panel.panel import fit_text, human_size

from navigator.widgets.shell.process_list.process_list import BIG_STEP, ColumnList, SortChosen


#: The fixed columns' widths; the command has the rest.
PID_WIDTH = 9


USER_WIDTH = 12


STATE_WIDTH = 3


CPU_WIDTH = 7


MEMORY_WIDTH = 8


#: Each column's sort key, in the columns' order.
COLUMN_SORTS = ("pid", "user", "state", "cpu", "memory", "command")


#: The state letters a row is coloured by, as a class on its ``row`` part.
_STATE_CLASSES = {"Z": "zombie", "T": "stopped", "t": "stopped", "R": "running", "D": "waiting"}


class ProcessList(ColumnList):
    """Processes: number, owner, state, CPU share, resident memory and command."""

    WIDTHS = (PID_WIDTH, USER_WIDTH, STATE_WIDTH, CPU_WIDTH, MEMORY_WIDTH, None)
    SORTS = COLUMN_SORTS

    #: Each row is drawn under its parent's.
    tree: bool = reactive(False)
    #: The sort in force and its way round, for the title's mark.
    sort: str = reactive("pid")
    descending: bool = reactive(False)
    #: The user whose rows are ``.mine``.
    uid: int = reactive(-1)
    #: Columns the *Command* column is scrolled to the left, by Left and
    #: Right: a departure, asked for, as the viewer's sideways scroll -- FAR's
    #: process panel cut a command where its column ended.
    x_delta: int = reactive(0)

    keys = {"ctrl+s": QuickSearch}

    def titles(self) -> tuple[str, ...]:
        """The process list's column titles: PID, user, state, CPU, memory and command."""
        return (tr("PID"), tr("User"), tr("S"), tr("CPU %"), tr("Memory"), tr("Command"))

    def cells(self, row: processes.Row) -> list[tuple[str, bool]]:
        """*row*'s text in each column, and whether it is right-aligned; the
        command scrolled ``x_delta`` columns to the left."""
        process = row.process
        return [
            (str(process.pid), True), (process.user, False), (process.state, False),
            (f"{process.cpu:.1f}", True), (human_size(process.rss), True),
            (self.command_text(row)[self.x_delta:], False),
        ]

    def command_text(self, row: processes.Row) -> str:
        """*row*'s *Command* cell whole: its branch in the tree, then the command."""
        return self.branch(row) + row.process.command

    # -- the Command column sideways (a departure, asked for) ------------------

    @computed
    def command_x(self) -> int:
        """Where the *Command* column starts, in the list's columns."""
        return self.columns()[-1][0]

    @computed
    def command_room(self) -> int:
        """How many columns of a command show: its column less a blank each side."""
        return max(1, self.columns()[-1][1] - 2)

    @computed
    def command_span(self) -> int:
        """The widest command on screen, in columns: the bottom bar's range."""
        items, start = self.items, self.scroll
        rows = items[start:start + max(1, self.rows)]
        return max((display_width(self.command_text(row)) for row in rows), default=0)

    @computed
    def overflows_across(self) -> bool:
        """Whether a command on screen is cut, or the column is scrolled: the bottom bar."""
        return self.x_delta > 0 or self.command_span > self.command_room

    def scroll_command(self, columns: int) -> None:
        """The *Command* column *columns* further right (left, negative), no
        further than the widest command on screen ends."""
        furthest = max(0, self.command_span - self.command_room, self.x_delta if columns < 0 else 0)
        self.x_delta = max(0, min(self.x_delta + columns, furthest))

    def branch(self, row: processes.Row) -> str:
        """The box characters before a command in the tree: ``│ `` for each
        level above with more to come, then ``├─`` or ``└─``."""
        if not self.tree or row.depth == 0:
            return ""
        box = glyphs_module.charset("single", self.glyphs)
        join = glyphs_module.joins("single", self.glyphs)[0]
        rails = "".join((box[5] if more else " ") + " " for more in row.rails)
        return rails + (box[2] if row.last else join) + box[4]

    def row_text(self, index: int, item: Any) -> str:
        return item.process.command

    def row_tooltip(self, index: int, item: Any) -> str:
        """The whole command, and the state in words."""
        process = item.process
        words = processes.state_words(process.state)
        state = f"{process.state} ({words})" if words else process.state
        return "\n".join((process.command, tr("State {state}, {threads} threads").format(
            state=state, threads=process.threads)))

    def row_style(self, index: int, item: Any) -> Style:
        process = item.process
        classes = []
        if process.uid == self.uid:
            classes.append("mine")
        elif process.uid == 0:
            classes.append("root")
        if process.kernel_thread:
            classes.append("kernel")
        if item.context:
            classes.append("context")
        state = _STATE_CLASSES.get(process.state)
        if state:
            classes.append(state)
        return self.part_style("row", classes=tuple(classes), selected=self.row_selected(index))

    def list_key(self, event: KeyEvent) -> bool:
        """Left and Right scroll the *Command* column, Ctrl by ``BIG_STEP``."""
        steps = {"left": -1, "right": 1, "ctrl+left": -BIG_STEP, "ctrl+right": BIG_STEP}
        if event.name in steps:
            self.scroll_command(steps[event.name])
            return True
        return False



__all__ = ["COLUMN_SORTS", "ProcessList"]
