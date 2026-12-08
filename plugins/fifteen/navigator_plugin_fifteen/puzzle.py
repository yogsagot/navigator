"""The sliding tile puzzle's rules: a square of numbered tiles and one gap, the tiles slid into the gap
until they read in order.  No widgets; the caller gives the randomness."""

from __future__ import annotations

import random

#: The sizes offered: 3x3 (eight tiles) to 6x6 (thirty-five).
SIZES = (3, 4, 5, 6)

#: Which way a tile slides, as (row, column) steps: a key's arrow moves the tile on the far side of the gap
#: that way, into it.
STEPS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}


def solved_tiles(size: int) -> list[int]:
    return list(range(1, size * size)) + [0]


def inversions(tiles: list[int]) -> int:
    numbers = [tile for tile in tiles if tile]
    return sum(1 for i, a in enumerate(numbers) for b in numbers[i + 1:] if a > b)


def solvable(tiles: list[int], size: int) -> bool:
    """Whether *tiles* (0 the gap, row by row) can be slid into order: by the parity of the inversions, and,
    on an even width, of the gap's row counted from the bottom."""
    count = inversions(tiles)
    if size % 2:
        return count % 2 == 0
    row_from_bottom = size - tiles.index(0) // size
    return (count + row_from_bottom) % 2 == 1


class Puzzle:
    """One game: the tiles, row by row with 0 the gap, and the moves made."""

    def __init__(self, size: int = 4, rng: random.Random | None = None, tiles: list[int] | None = None) -> None:
        if size not in SIZES:
            raise ValueError(f"size is one of {SIZES}")
        self.size = size
        self.moves = 0
        if tiles is not None:
            self.tiles = list(tiles)
            return
        rng = rng or random.Random()
        self.tiles = solved_tiles(size)
        while self.solved:
            rng.shuffle(self.tiles)
            if not solvable(self.tiles, size):
                # Two tiles swapped (never the gap) turn the parity round.
                first, second = [index for index, tile in enumerate(self.tiles) if tile][:2]
                self.tiles[first], self.tiles[second] = self.tiles[second], self.tiles[first]

    @property
    def solved(self) -> bool:
        return self.tiles == solved_tiles(self.size)

    @property
    def gap(self) -> tuple[int, int]:
        return divmod(self.tiles.index(0), self.size)

    def at(self, row: int, col: int) -> int:
        return self.tiles[row * self.size + col]

    def _swap(self, a: tuple[int, int], b: tuple[int, int]) -> None:
        i, j = a[0] * self.size + a[1], b[0] * self.size + b[1]
        self.tiles[i], self.tiles[j] = self.tiles[j], self.tiles[i]

    def slide(self, direction: str) -> bool:
        """The tile beyond the gap slid *direction* into it; False when there is none that side (or solved)."""
        if self.solved:
            return False
        step_row, step_col = STEPS[direction]
        gap_row, gap_col = self.gap
        row, col = gap_row - step_row, gap_col - step_col
        if not (0 <= row < self.size and 0 <= col < self.size):
            return False
        self._swap((row, col), (gap_row, gap_col))
        self.moves += 1
        return True

    def slide_from(self, row: int, col: int) -> int:
        """A tile in the gap's row or column, and every tile between it and the gap, slid one place toward
        it (a click); how many moved -- a move each."""
        if self.solved or not (0 <= row < self.size and 0 <= col < self.size):
            return 0
        gap_row, gap_col = self.gap
        if (row, col) == (gap_row, gap_col) or (row != gap_row and col != gap_col):
            return 0
        if row == gap_row:
            direction, count = ("right" if col < gap_col else "left"), abs(col - gap_col)
        else:
            direction, count = ("down" if row < gap_row else "up"), abs(row - gap_row)
        for _ in range(count):
            self.slide(direction)
        return count
