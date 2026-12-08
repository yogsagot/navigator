"""Sudoku's puzzles: one solution each, graded by the techniques they need, at least their givens."""

from __future__ import annotations

import random

import pytest

from navigator_plugin_sudoku import puzzle as p

#: A well-known shape of puzzle needing more than singles is not copied here: grading is tested on
#: generated ones, and the solver on a grid with two solutions made by hand.


@pytest.mark.parametrize("difficulty", p.DIFFICULTIES)
def test_generated_puzzles_have_one_solution_and_their_grade(difficulty):
    for seed in range(8):
        givens, solution = p.generate(difficulty, random.Random(seed))
        assert p.count_solutions(givens, 3) == 1
        assert p.solution_of(givens) == solution
        assert all(g in (0, s) for g, s in zip(givens, solution))
        assert p.grade(givens) == difficulty
        assert sum(1 for g in givens if g) >= p.MIN_GIVENS[difficulty]


def test_the_solution_is_a_sudoku():
    _, solution = p.generate("easy", random.Random(5))
    for unit in p.UNITS:
        assert sorted(solution[i] for i in unit) == list(range(1, 10))


def test_two_solutions_and_none():
    _, solution = p.generate("easy", random.Random(1))
    grid = list(solution)
    # Find a rectangle of two digits swappable in two rows and two boxes' columns: empty it, two solutions.
    for r1 in range(9):
        for r2 in range(r1 + 1, 9):
            if r1 // 3 != r2 // 3:
                continue
            for c1 in range(9):
                for c2 in range(c1 + 1, 9):
                    a, b = grid[r1 * 9 + c1], grid[r1 * 9 + c2]
                    if grid[r2 * 9 + c1] == b and grid[r2 * 9 + c2] == a:
                        for i in (r1 * 9 + c1, r1 * 9 + c2, r2 * 9 + c1, r2 * 9 + c2):
                            grid[i] = 0
                        assert p.count_solutions(grid, 5) == 2
                        clash = list(solution)
                        clash[1] = clash[0]  # the same digit twice in the first row
                        assert p.conflicts(clash) == {0, 1} | p.conflicts(clash)
                        assert p.count_solutions(clash) == 0
                        return
    pytest.skip("no swappable rectangle in this grid")


def test_singles():
    givens, solution = p.generate("easy", random.Random(2))
    index, digit = p.naked_single(givens)
    assert solution[index] == digit and p.digits(p.candidates(givens, index)) == [digit]
    givens, solution = p.generate("medium", random.Random(2))
    single = p.hidden_single(givens)
    assert single is not None and solution[single[0]] == single[1]
    assert p.grid_of(p.text_of(givens)) == givens
