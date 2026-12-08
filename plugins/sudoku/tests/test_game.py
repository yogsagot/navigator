"""One game: entering, notes, conflicts, undo and redo, hints, checking, and its state kept as text."""

from __future__ import annotations

import random

from navigator_plugin_sudoku import puzzle as p
from navigator_plugin_sudoku.game import Game


def new(difficulty="easy", seed=3):
    givens, solution = p.generate(difficulty, random.Random(seed))
    return Game(givens, solution, difficulty)


def empty_cell(game, after=0):
    return next(i for i in range(after, 81) if not game.givens[i])


def test_givens_are_fixed_entries_toggle_and_clear_peers_notes():
    game = new()
    given = next(i for i in range(81) if game.givens[i])
    assert not game.enter(given, 1) and not game.clear(given)
    cell = empty_cell(game)
    peer = next(i for i in p.PEERS[cell] if not game.givens[i])
    game.toggle_note(peer, 4)
    assert game.notes[peer] == 1 << 4
    assert game.enter(cell, 4) and game.values[cell] == 4
    assert game.notes[peer] == 0  # 4 placed beside it: the note goes
    assert game.enter(cell, 4) and game.values[cell] == 0  # the same digit again clears it
    assert not game.toggle_note(given, 3)


def test_conflicts_wrong_and_undo_redo():
    game = new()
    cell = empty_cell(game)
    clash = next(game.values[i] for i in p.PEERS[cell] if game.values[i])
    game.enter(cell, clash)
    assert cell in game.conflicts and cell in game.wrong()
    game.toggle_note(empty_cell(game, cell + 1), 2)
    assert game.undo() is not None and game.undo() == cell
    assert game.values[cell] == 0 and not game.conflicts
    assert game.redo() == cell and game.values[cell] == clash
    game.enter(empty_cell(game, cell + 1), 9)
    assert game.redo() is None  # a new move forgets what was undone


def test_hints_lead_to_the_solution():
    game = new("medium", 4)
    reasons = set()
    while not game.solved:
        hint = game.hint()
        assert game.solution[hint.index] == hint.digit
        reasons.add(hint.reason)
        game.take_hint(hint)
    assert game.hints > 0 and "naked" in reasons
    assert game.hint() is None


def test_a_wrong_entry_is_the_hint():
    game = new()
    cell = empty_cell(game)
    wrong_digit = next(d for d in range(1, 10) if d != game.solution[cell])
    game.enter(cell, wrong_digit)
    hint = game.hint()
    assert (hint.index, hint.digit, hint.reason) == (cell, game.solution[cell], "solution")


def test_state_round_trip():
    game = new()
    cell = empty_cell(game)
    game.enter(cell, 5)
    game.toggle_note(empty_cell(game, cell + 1), 7)
    game.seconds, game.hints = 77, 1
    back = Game.from_state(game.state())
    assert (back.givens, back.values, back.notes, back.solution) == (game.givens, game.values, game.notes, game.solution)
    assert (back.seconds, back.hints, back.difficulty) == (77, 1, "easy")
