"""The sliding puzzle's rules: shuffles always solvable, slides, clicks, the end."""

from __future__ import annotations

import random

import pytest

from navigator_plugin_fifteen.puzzle import Puzzle, solvable, solved_tiles


def walk(size, steps, rng):
    """A board reached by sliding from the solved one: solvable by construction."""
    puzzle = Puzzle(size, tiles=solved_tiles(size))
    for _ in range(steps):
        puzzle.tiles  # noqa: B018
        direction = rng.choice(["up", "down", "left", "right"])
        row, col = puzzle.gap
        step = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}[direction]
        if 0 <= row - step[0] < size and 0 <= col - step[1] < size:
            i, j = row * size + col, (row - step[0]) * size + col - step[1]
            puzzle.tiles[i], puzzle.tiles[j] = puzzle.tiles[j], puzzle.tiles[i]
    return puzzle.tiles


@pytest.mark.parametrize("size", [3, 4, 5, 6])
def test_the_parity_rule_against_boards_reached_by_sliding(size):
    rng = random.Random(size)
    for _ in range(50):
        tiles = walk(size, 200, rng)
        assert solvable(tiles, size)
        numbered = [i for i, t in enumerate(tiles) if t]
        swapped = list(tiles)
        swapped[numbered[0]], swapped[numbered[1]] = swapped[numbered[1]], swapped[numbered[0]]
        assert not solvable(swapped, size)


@pytest.mark.parametrize("size", [3, 4, 5, 6])
def test_every_shuffle_is_solvable_and_unsolved(size):
    for seed in range(40):
        puzzle = Puzzle(size, random.Random(seed))
        assert solvable(puzzle.tiles, size) and not puzzle.solved and sorted(puzzle.tiles) == list(range(size * size))


def test_slides_clicks_and_the_end():
    puzzle = Puzzle(3, tiles=[1, 2, 3, 4, 5, 6, 0, 7, 8])
    assert not puzzle.slide("right")  # nothing left of the gap
    assert puzzle.slide_from(0, 1) == 0  # not in the gap's row or column
    assert puzzle.slide_from(2, 2) == 2  # a line of two slid left
    assert puzzle.solved and puzzle.moves == 2
    assert not puzzle.slide("up")  # solved: nothing moves
    puzzle = Puzzle(3, tiles=[1, 2, 3, 4, 5, 6, 7, 0, 8])
    assert puzzle.slide("left") and puzzle.solved
