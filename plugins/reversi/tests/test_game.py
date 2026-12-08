"""Reversi's rules and the computer: flips in all eight directions, passing, the end, undo, and the computer
taking a corner."""

from __future__ import annotations

import random

import pytest

from navigator_plugin_reversi import ai
from navigator_plugin_reversi.game import DARK, EMPTY, LIGHT, Game, flips, moves, start


def board_of(rows):
    """A board from eight strings: ``X`` dark, ``O`` light, ``.`` empty."""
    return [{"X": DARK, "O": LIGHT, ".": EMPTY}[ch] for row in rows for ch in row]


def test_the_opening():
    game = Game()
    assert game.count(DARK) == game.count(LIGHT) == 2 and game.side == DARK
    assert sorted(game.legal) == [19, 26, 37, 44]
    assert game.play(19) and game.board[27] == DARK and game.side == LIGHT
    assert not game.play(0)  # not a move


def test_a_move_turns_every_line_it_closes_in_all_eight_directions():
    board = board_of([
        "X..X..X.",
        ".O.O.O..",
        "..OOO...",
        "XOO.OOX.",
        "..OOO...",
        ".O.O.O..",
        "X..X..X.",
        "........",
    ])
    turned = flips(board, 3 * 8 + 3, DARK)
    assert len(turned) == 16
    assert flips(board, 7 * 8 + 7, DARK) == []


def test_a_line_not_closed_turns_nothing():
    board = board_of([".OO.....", *["........"] * 7])
    assert flips(board, 3, DARK) == [] and 3 not in moves(board, DARK)  # nothing of Dark's at the far end
    board = board_of(["XOO.....", *["........"] * 7])
    assert flips(board, 3, DARK) == [2, 1]  # closed by the X


def test_passing_and_the_end():
    game = Game()
    # Dark to move; Light has no reply after it: Dark moves again.
    game.board = board_of([
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXO.",
        "XXXXXX..",
    ])
    assert game.play(63) and game.over and game.winner == DARK
    game = Game()
    game.board = board_of([
        "OOOOOOOO",
        "OOOOOOOO",
        "OOOOOOOO",
        "OOOOOOOO",
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXXX",
        "XXXXXXXX",
    ])
    assert game.over and game.winner is None


def test_undo_back_to_a_side():
    game = Game()
    game.play(19)
    game.play(18)
    game.play(17)
    assert game.undo(until=LIGHT) and game.side == LIGHT and len(game.history) == 1
    assert game.undo() and game.board == start()
    assert not game.undo()


@pytest.mark.parametrize("strength", ["easy", "normal", "strong"])
def test_the_computer_takes_a_corner_when_offered(strength):
    board = board_of([
        "........",
        ".O......",
        "..X.....",
        "...XO...",
        "...OX...",
        "........",
        "........",
        "........",
    ])
    choice = ai.choose(board, DARK, strength, random.Random(0), budget=0.3)
    assert choice in moves(board, DARK)
    if strength != "easy":
        assert choice == 0


def test_stronger_beats_weaker():
    game = Game()
    rng = random.Random(4)
    while not game.over:
        strength = "normal" if game.side == DARK else "easy"
        game.play(ai.choose(game.board, game.side, strength, rng))
    assert game.winner == DARK
