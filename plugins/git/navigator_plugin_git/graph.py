"""The commit graph beside the Log's subjects, as PyCharm draws it: a lane per
line of history, the commit a dot in its lane, merges and branch points joined
by corners.

:func:`rows` takes commits in log order (newest first, ``--topo-order``, so a
commit comes before its parents) and gives each a :class:`Row`: two cells a lane
(the lane's mark, then what joins it to the next), each with the lane it
belongs to, for its colour.  The usual lane algorithm:

* a commit takes the lane that waits for it -- the first, if several do, the
  others ending there, joined to it by ``╯``/``╰`` corners;
* its lane then waits for its first parent (or ends, for a root commit);
* each further parent (a merge) waits in a lane of its own -- a free one, or a
  new one at the right -- joined by ``╮``/``╭``; one some lane waits for already
  is joined to that lane (``┤``/``├``).

A line crossing a lane's ``│`` is drawn ``┼``.  :data:`ASCII` maps the glyphs
for the ascii glyph tier.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

__all__ = ["ASCII", "Row", "rows"]

NODE, LINE, ACROSS, CROSS = "●", "│", "─", "┼"
#: The ascii tier's stand-ins.
ASCII = str.maketrans({"●": "*", "│": "|", "─": "-", "┼": "+", "╮": "\\", "╭": "/", "╯": "/", "╰": "\\",
                       "┤": "|", "├": "|", "┬": "+", "┴": "+"})


@dataclass(frozen=True)
class Row:
    """The graph's cells at one commit's row."""

    #: Two cells a lane, as wide as the lanes in use at that row.
    cells: str
    #: The lane each cell is coloured as.
    lanes: tuple[int, ...]
    #: The commit's own lane.
    lane: int

    def ascii(self) -> str:
        """The cells with :data:`ASCII`'s stand-ins for the box-drawing glyphs."""
        return self.cells.translate(ASCII)


def _free(lanes: list[str | None]) -> int:
    """The first free lane, or a new one at the right."""
    for index, wanted in enumerate(lanes):
        if wanted is None:
            return index
    lanes.append(None)
    return len(lanes) - 1


def rows(commits: Iterable[tuple[str, Sequence[str]]]) -> list[Row]:
    """A :class:`Row` for each ``(sha, parents)`` in log order."""
    lanes: list[str | None] = []
    drawn: list[Row] = []
    for sha, parents in commits:
        waiting = [index for index, wanted in enumerate(lanes) if wanted == sha]
        lane = waiting[0] if waiting else _free(lanes)
        ending = waiting[1:]  # other children's lanes, merging into this one
        before = list(lanes)
        # This lane now waits for the first parent; the merging ones are freed.
        lanes[lane] = parents[0] if parents else None
        for index in ending:
            lanes[index] = None
        joins: list[tuple[int, str]] = []  # (lane, corner kind): "in" ends there, "out" starts, "through" continues
        for index in ending:
            joins.append((index, "in"))
        for parent in parents[1:]:
            if parent in lanes:
                joins.append((lanes.index(parent), "through"))
            else:
                index = _free(lanes)
                lanes[index] = parent
                joins.append((index, "out"))
                before += [None] * (len(lanes) - len(before))
        width = max(len(before), len(lanes))
        cells = [" "] * (2 * width)
        colours = [0] * (2 * width)
        for index in range(width):
            colours[2 * index] = colours[2 * index + 1] = index
            # A lane going on through this row, neither this commit's nor joined here.
            if index != lane and index < len(before) and before[index] is not None and index not in ending:
                cells[2 * index] = LINE
        cells[2 * lane] = NODE
        # The lines first, the farthest last so its colour wins; then the corners
        # over them: one a longer line passes through is a tee, not a corner.
        for target, _ in sorted(joins, key=lambda join: abs(join[0] - lane)):
            step = 1 if target > lane else -1
            for column in range(2 * lane + step, 2 * target, step):
                cells[column] = CROSS if cells[column] in (LINE, CROSS) else ACROSS
                colours[column] = target
        reach = {1: max((t for t, _ in joins if t > lane), default=lane),
                 -1: min((t for t, _ in joins if t < lane), default=lane)}
        for target, kind in joins:
            side = 1 if target > lane else -1
            passed = target != reach[side]  # a longer line goes on past it
            if kind == "in":
                corner = "┴" if passed else ("╯" if side > 0 else "╰")
            elif kind == "out":
                corner = "┬" if passed else ("╮" if side > 0 else "╭")
            else:
                corner = "┼" if passed else ("┤" if side > 0 else "├")
            cells[2 * target] = corner
        while lanes and lanes[-1] is None:
            lanes.pop()
        text = "".join(cells).rstrip()
        drawn.append(Row(text, tuple(colours[:len(text)]), lane))
    return drawn
