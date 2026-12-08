"""Sudoku's rules and puzzles: a 9x9 grid in nine 3x3 boxes, each row, column and box holding 1 to 9 once.

A grid is 81 ints, row by row, 0 an empty cell.  :func:`count_solutions` is a backtracking solver on bitmasks
(fewest candidates first); :func:`generate` fills a grid at random, then empties cells while the puzzle keeps
one solution *and* stays within its difficulty, graded by :func:`grade` -- the techniques a person needs:

* ``easy``: naked singles alone (a cell only one digit fits);
* ``medium``: hidden singles as well (a digit with one place left in a row, column or box);
* ``hard``: more than those (pairs, chains, or a guess).
"""

from __future__ import annotations

import random
from collections.abc import Iterator

DIFFICULTIES = ("easy", "medium", "hard")

#: How many cells a puzzle keeps at least: an easy one is easy to start, not only to finish.
MIN_GIVENS = {"easy": 36, "medium": 28, "hard": 17}
ALL = 0x3FE  # bits 1..9

ROWS = [[r * 9 + c for c in range(9)] for r in range(9)]
COLUMNS = [[r * 9 + c for r in range(9)] for c in range(9)]
BOXES = [[(br * 3 + r) * 9 + bc * 3 + c for r in range(3) for c in range(3)] for br in range(3) for bc in range(3)]
UNITS = ROWS + COLUMNS + BOXES
#: Every cell's 20 peers: the others in its row, column and box.
PEERS = [sorted({p for unit in UNITS if i in unit for p in unit} - {i}) for i in range(81)]
UNIT_NAMES = ["row"] * 9 + ["column"] * 9 + ["box"] * 9


def digits(mask: int) -> list[int]:
    return [d for d in range(1, 10) if mask >> d & 1]


def candidates(grid: list[int], index: int) -> int:
    """The digits that fit an empty cell, as a mask (0 for a filled one)."""
    if grid[index]:
        return 0
    used = 0
    for peer in PEERS[index]:
        used |= 1 << grid[peer]
    return ALL & ~used


def conflicts(grid: list[int]) -> set[int]:
    """The cells whose digit is also in their row, column or box."""
    found = set()
    for unit in UNITS:
        seen: dict[int, int] = {}
        for index in unit:
            digit = grid[index]
            if digit:
                if digit in seen:
                    found.update((index, seen[digit]))
                seen[digit] = index
    return found


def count_solutions(grid: list[int], limit: int = 2, rng: random.Random | None = None,
                    found: list[list[int]] | None = None) -> int:
    """How many solutions *grid* has, stopping at *limit*; each one found appended to *found*. With *rng* the
    digits are tried in a random order (to fill a grid at random)."""
    grid = list(grid)
    if conflicts(grid):
        return 0
    count = 0

    def search() -> bool:
        nonlocal count
        best, best_mask, best_size = -1, 0, 10
        for index in range(81):
            if not grid[index]:
                mask = candidates(grid, index)
                size = bin(mask).count("1")
                if size == 0:
                    return False
                if size < best_size:
                    best, best_mask, best_size = index, mask, size
                    if size == 1:
                        break
        if best < 0:
            count += 1
            if found is not None:
                found.append(list(grid))
            return count >= limit
        options = digits(best_mask)
        if rng is not None:
            rng.shuffle(options)
        for digit in options:
            grid[best] = digit
            if search():
                return True
        grid[best] = 0
        return False

    search()
    return count


def solution_of(grid: list[int]) -> list[int] | None:
    found: list[list[int]] = []
    return found[0] if count_solutions(grid, 1, found=found) else None


# -- what a person would do ---------------------------------------------------------------------


def naked_single(grid: list[int]) -> tuple[int, int] | None:
    """A cell only one digit fits: (cell, digit)."""
    for index in range(81):
        if not grid[index]:
            options = digits(candidates(grid, index))
            if len(options) == 1:
                return index, options[0]
    return None


def hidden_single(grid: list[int]) -> tuple[int, int, int] | None:
    """A digit with one place left in a unit: (cell, digit, unit number)."""
    for number, unit in enumerate(UNITS):
        for digit in range(1, 10):
            if any(grid[i] == digit for i in unit):
                continue
            places = [i for i in unit if not grid[i] and candidates(grid, i) >> digit & 1]
            if len(places) == 1:
                return places[0], digit, number
    return None


def steps(grid: list[int], hidden: bool) -> Iterator[tuple[int, int]]:
    """The cells filled by singles, as long as one is found."""
    grid = list(grid)
    while True:
        found = naked_single(grid)
        if found is None and hidden:
            single = hidden_single(grid)
            found = single[:2] if single else None
        if found is None:
            return
        grid[found[0]] = found[1]
        yield found


def _solved_by(grid: list[int], hidden: bool) -> bool:
    filled = sum(1 for cell in grid if cell) + sum(1 for _ in steps(grid, hidden))
    return filled == 81


def grade(grid: list[int]) -> str:
    """The difficulty of a puzzle with one solution."""
    if _solved_by(grid, hidden=False):
        return "easy"
    if _solved_by(grid, hidden=True):
        return "medium"
    return "hard"


def _within(grid: list[int], difficulty: str) -> bool:
    if difficulty == "easy":
        return _solved_by(grid, hidden=False)
    if difficulty == "medium":
        return _solved_by(grid, hidden=True)
    return True


def generate(difficulty: str = "medium", rng: random.Random | None = None, tries: int = 30) -> tuple[list[int], list[int]]:
    """A puzzle of *difficulty* and its solution.  Cells are emptied in a random order, down to
    :data:`MIN_GIVENS`, each kept emptied only while the puzzle has one solution and is no harder than asked;
    a ``medium`` or ``hard`` one that came out easier is made again (the last try is taken as it is)."""
    if difficulty not in DIFFICULTIES:
        raise ValueError(f"difficulty is one of {DIFFICULTIES}")
    rng = rng or random.Random()
    puzzle: list[int] = []
    solution: list[int] = []
    for _ in range(tries):
        found: list[list[int]] = []
        count_solutions([0] * 81, 1, rng, found)
        solution = found[0]
        puzzle = list(solution)
        order = list(range(81))
        rng.shuffle(order)
        givens = 81
        for index in order:
            if givens <= MIN_GIVENS[difficulty]:
                break
            kept = puzzle[index]
            puzzle[index] = 0
            if count_solutions(puzzle, 2) != 1 or not _within(puzzle, difficulty):
                puzzle[index] = kept
            else:
                givens -= 1
        if grade(puzzle) == difficulty:
            break
    return puzzle, solution


def text_of(grid: list[int]) -> str:
    return "".join(str(cell) for cell in grid)


def grid_of(text: str) -> list[int]:
    return [int(ch) if ch.isdigit() else 0 for ch in text[:81].ljust(81, "0")]
