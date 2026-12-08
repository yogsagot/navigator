"""The Log's commit list: graph and subject, author, date, hash -- PyCharm's Log table.

A :class:`~navigator.widgets.shell.process_list.ColumnList`, as Process list's
is.  The first column draws the commit graph (:mod:`navigator_plugin_git.graph`,
each lane in its own colour), the refs at the commit as labels (``[main]``,
``[origin/main]``, ``[v1.0]``) and the subject, in one ``draw_runs`` call so a
right-to-left subject comes out right.  Its rows are :class:`LogRow`.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

from navkit.i18n import tr
from navkit.screen import Surface
from navkit.style import Style

from navigator.widgets.shell.process_list import ColumnList

from navigator_plugin_git.graph import Row
from navigator_plugin_git.repo import Commit

#: The fixed columns' widths; the first (graph and subject) has the rest.
AUTHOR_WIDTH = 18
DATE_WIDTH = 18
HASH_WIDTH = 10
#: How many lane colours the stylesheet has (``lane0`` .. ``lane5``).
LANE_COLOURS = 6


@dataclass(frozen=True)
class LogRow:
    """One row of the Log: a commit, and the graph's cells beside it."""

    commit: Commit
    graph: Row | None = None


def short_date(seconds: int) -> str:
    """A commit's time as the user's locale writes a date and a time, minutes and no seconds."""
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(seconds)) if seconds else ""


def ref_label(ref: str) -> tuple[str, str]:
    """A ``%D`` decoration as its label and style class: ``HEAD -> main`` is
    the current branch's, ``tag: v1`` a tag's, ``origin/x`` a remote's."""
    if ref.startswith("HEAD -> "):
        return ref[len("HEAD -> "):], "head"
    if ref.startswith("tag: "):
        return ref[len("tag: "):], "tag"
    if ref == "HEAD":
        return "HEAD", "head"
    return ref, "remote" if "/" in ref else "branch"


class CommitList(ColumnList):
    """The commits read, newest first."""

    WIDTHS = (None, AUTHOR_WIDTH, DATE_WIDTH, HASH_WIDTH)
    SORTS = ("subject", "author", "date", "hash")

    parts = ColumnList.parts + ("graph", "ref")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        # Never sorted: the graph needs log order.  A value no column's key is, so no title is marked.
        self.sort = "-"
        #: Whether the graph is drawn (``[plugin_git] show_graph``).
        self.show_graph = True

    def titles(self) -> tuple[str, ...]:
        """The column titles: subject, author, date and hash."""
        return (tr("Subject"), tr("Author"), tr("Date"), tr("Hash"))

    def cells(self, row: LogRow) -> list[tuple[str, bool]]:
        commit = row.commit
        return [("", False), (commit.author, False), (short_date(commit.time), False), (commit.short, False)]

    def row_text(self, index: int, item: Any) -> str:
        return item.commit.subject

    def row_tooltip(self, index: int, item: Any) -> str:
        commit = item.commit
        return "\n".join(part for part in (commit.subject, f"{commit.author} <{commit.email}>", commit.sha) if part)

    def render_row(self, surface: Surface, y: int, index: int, item: Any) -> None:
        super().render_row(surface, y, index, item)
        x, width = self.columns()[0]
        room = min(width, self.inset + self.inner_width - x) - 2
        if room <= 0:
            return
        selected = self.row_selected(index)
        base = self.row_style(index, item)
        runs: list[tuple[str, Style]] = []
        if self.show_graph and item.graph is not None:
            # The ascii glyph tier draws it with | * / \ (graph.ASCII).
            cells = item.graph.ascii() if self.glyphs == "ascii" else item.graph.cells
            start = 0
            # One run a stretch of cells in the same lane's colour.
            for at in range(1, len(cells) + 1):
                if at == len(cells) or item.graph.lanes[at] != item.graph.lanes[start]:
                    lane = item.graph.lanes[start] % LANE_COLOURS
                    runs.append((cells[start:at], self.part_style("graph", classes=(f"lane{lane}",),
                                                                  selected=selected)))
                    start = at
            runs.append((" ", base))
        for ref in item.commit.refs:
            label, kind = ref_label(ref)
            runs.append((f"[{label}]", self.part_style("ref", classes=(kind,), selected=selected)))
            runs.append((" ", base))
        runs.append((item.commit.subject, base))
        surface.draw_runs(x + 1, y, runs, room)


__all__ = ["CommitList", "LogRow", "ref_label", "short_date"]
