"""The minefield's rules: the first reveal safe, the flood, chording, marks, winning and losing."""

from __future__ import annotations

import random

import pytest

from navigator_plugin_mines.game import FLAGGED, HIDDEN, PRESETS, QUESTIONED, REVEALED, Minefield, Size, custom


def laid(width, height, mines, questions=True):
    """A field with its mines where a test puts them."""
    game = Minefield(Size(width, height, len(mines)), random.Random(0), questions=questions)
    game.mines, game.started = set(mines), True
    return game


@pytest.mark.parametrize("kind", list(PRESETS))
def test_the_first_reveal_is_never_a_mine_and_opens_an_area(kind):
    for seed in range(30):
        game = Minefield(Size(*PRESETS[kind]), random.Random(seed))
        rng = random.Random(seed + 100)
        row, col = rng.randrange(game.height), rng.randrange(game.width)
        game.reveal(row, col)
        assert not game.lost and len(game.mines) == game.size.mines
        assert game.count(row, col) == 0  # its neighbours are clear too: an area opens


def test_a_crowded_field_keeps_only_the_cell_itself_clear():
    game = Minefield(Size(5, 5, 24), random.Random(1))
    game.reveal(2, 2)
    assert not game.lost and (2, 2) not in game.mines and game.won


def test_the_flood_stops_at_numbers_and_skips_flags():
    game = laid(5, 4, [(0, 4)])
    game.mark(3, 0)
    game.reveal(3, 3)
    assert game.state[(3, 0)] == FLAGGED  # a flag is not opened by the flood
    assert game.state[(0, 3)] == REVEALED and game.count(0, 3) == 1
    assert game.state[(0, 4)] == HIDDEN and not game.won  # the flagged cell is still to open
    game.mark(3, 0)
    game.mark(3, 0)  # flag, question, hidden
    game.reveal(3, 0)
    assert game.won and game.state[(0, 4)] == FLAGGED  # a won field flags its mines


def test_chording_and_a_wrong_flag_loses():
    game = laid(3, 3, [(0, 0)])
    game.reveal(1, 1)
    assert game.count(1, 1) == 1 and not game.chord(1, 1)  # no flag yet
    game.mark(0, 0)
    assert game.reveal(1, 1)  # a revealed number chords
    assert game.won
    game = laid(3, 3, [(0, 0)])
    game.reveal(1, 1)
    game.mark(0, 1)  # the wrong neighbour
    game.chord(1, 1)
    assert game.lost and game.exploded == (0, 0)
    assert not game.reveal(2, 2) and not game.mark(2, 2)  # over: nothing more


def test_marks_cycle_with_or_without_question_marks():
    game = laid(3, 3, [(0, 0)])
    states = []
    for _ in range(3):
        game.mark(2, 2)
        states.append(game.state[(2, 2)])
    assert states == [FLAGGED, QUESTIONED, HIDDEN]
    assert game.mines_left == 1
    game = laid(3, 3, [(0, 0)], questions=False)
    game.mark(2, 2)
    game.mark(2, 2)
    assert game.state[(2, 2)] == HIDDEN
    game.mark(2, 2)
    game.mark(1, 1)
    assert game.mines_left == -1  # more flags than mines: the counter goes below zero
    game.reveal(0, 0)
    assert game.lost


def test_kinds_and_custom_fields():
    assert Size(*PRESETS["expert"]).kind == "expert"
    assert custom(99, 2, 5000) == Size(30, 5, 149)
    assert custom(10, 10, 0).mines == 1 and custom(10, 10, 15).kind == "10x10/15"
