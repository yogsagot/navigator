"""The minefield's rules: hidden cells, some of them mines; a revealed cell says how many mines touch it; the
game is won when every cell that is no mine is revealed, lost on the first mine revealed.  No widgets; the caller
gives the randomness.

The mines are laid on the first reveal, never under it nor (where the field has room) next to it, so the first
reveal always opens an area.
"""

from __future__ import annotations

import random
from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass

#: The ready-made fields: (width, height, mines).
PRESETS = {"beginner": (9, 9, 10), "intermediate": (16, 16, 40), "expert": (30, 16, 99)}

#: What a custom field may be: as wide and tall as the window fits on an 80x25 screen, at least one cell free.
MIN_SIDE, MAX_WIDTH, MAX_HEIGHT = 5, 30, 16

HIDDEN, REVEALED, FLAGGED, QUESTIONED = "hidden", "revealed", "flagged", "questioned"


@dataclass(frozen=True)
class Size:
    width: int
    height: int
    mines: int

    @property
    def kind(self) -> str:
        """The name its best times are kept under: a preset's, or ``WxH/M``."""
        for name, preset in PRESETS.items():
            if preset == (self.width, self.height, self.mines):
                return name
        return f"{self.width}x{self.height}/{self.mines}"


def custom(width: int, height: int, mines: int) -> Size:
    """A field the window can show, with at least one mine and one free cell."""
    width = max(MIN_SIDE, min(MAX_WIDTH, width))
    height = max(MIN_SIDE, min(MAX_HEIGHT, height))
    return Size(width, height, max(1, min(width * height - 1, mines)))


class Minefield:
    """One game on a field of *size*."""

    def __init__(self, size: Size, rng: random.Random | None = None, *, questions: bool = True) -> None:
        self.size = size
        self.width, self.height = size.width, size.height
        self.rng = rng or random.Random()
        self.questions = questions
        self.mines: set[tuple[int, int]] = set()
        self.state = {(row, col): HIDDEN for row in range(self.height) for col in range(self.width)}
        self.started = False
        self.lost = False
        self.won = False
        #: The mine that went off.
        self.exploded: tuple[int, int] | None = None

    @property
    def over(self) -> bool:
        return self.lost or self.won

    @property
    def flags(self) -> int:
        return sum(1 for state in self.state.values() if state == FLAGGED)

    @property
    def mines_left(self) -> int:
        """The mines less the flags: what the counter shows (below zero with too many flags)."""
        return self.size.mines - self.flags

    def neighbours(self, row: int, col: int) -> Iterator[tuple[int, int]]:
        for d_row in (-1, 0, 1):
            for d_col in (-1, 0, 1):
                if (d_row or d_col) and 0 <= row + d_row < self.height and 0 <= col + d_col < self.width:
                    yield row + d_row, col + d_col

    def count(self, row: int, col: int) -> int:
        """How many mines touch the cell."""
        return sum(1 for cell in self.neighbours(row, col) if cell in self.mines)

    def lay(self, row: int, col: int) -> None:
        """The mines, away from (*row*, *col*) -- and from its neighbours where there is room."""
        cells = list(self.state)
        keep_clear = {(row, col), *self.neighbours(row, col)}
        if len(cells) - len(keep_clear) < self.size.mines:
            keep_clear = {(row, col)}
        free = [cell for cell in cells if cell not in keep_clear]
        self.mines = set(self.rng.sample(free, self.size.mines))
        self.started = True

    def reveal(self, row: int, col: int) -> bool:
        """The cell opened -- and every cell round an empty one, on out; a revealed number chords
        (:meth:`chord`).  Whether anything changed."""
        if self.over or (row, col) not in self.state:
            return False
        state = self.state[(row, col)]
        if state == REVEALED:
            return self.chord(row, col)
        if state == FLAGGED:
            return False
        if not self.started:
            self.lay(row, col)
        if (row, col) in self.mines:
            self.state[(row, col)] = REVEALED
            self.lost, self.exploded = True, (row, col)
            return True
        waiting = deque([(row, col)])
        while waiting:
            cell = waiting.popleft()
            if self.state[cell] == REVEALED:
                continue
            self.state[cell] = REVEALED
            if self.count(*cell) == 0:
                waiting.extend(n for n in self.neighbours(*cell) if self.state[n] in (HIDDEN, QUESTIONED))
        self._check_won()
        return True

    def chord(self, row: int, col: int) -> bool:
        """A revealed number whose flags are all placed: every other hidden cell round it revealed."""
        if self.over or self.state.get((row, col)) != REVEALED:
            return False
        number = self.count(row, col)
        around = list(self.neighbours(row, col))
        if not number or sum(1 for cell in around if self.state[cell] == FLAGGED) != number:
            return False
        changed = False
        for cell in around:
            if self.state[cell] in (HIDDEN, QUESTIONED):
                changed = self.reveal(*cell) or changed
                if self.lost:
                    break
        return changed

    def mark(self, row: int, col: int) -> bool:
        """A hidden cell flagged; a flag made a question mark (when they are used), else hidden again."""
        if self.over or (row, col) not in self.state:
            return False
        state = self.state[(row, col)]
        following = {HIDDEN: FLAGGED, FLAGGED: QUESTIONED if self.questions else HIDDEN, QUESTIONED: HIDDEN}
        if state not in following:
            return False
        self.state[(row, col)] = following[state]
        return True

    def _check_won(self) -> None:
        if self.lost:
            return
        if all(state == REVEALED or cell in self.mines for cell, state in self.state.items()):
            self.won = True
            for cell in self.mines:
                self.state[cell] = FLAGGED
