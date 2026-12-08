"""Klondike's rules: the deal, building down and up, Kings to empty columns, the stock, undo, playing off."""

from __future__ import annotations

import random

from navigator_plugin_klondike.game import STOCK, WASTE, Game, State, column, foundation

S, H, D, C = 0, 1, 2, 3


def table(**piles):
    """A game on a table set by hand: ``tableau=[[(rank, suit, up)...]...]``, ``stock``, ``waste``, ``foundations``."""
    state = State()
    for name, value in piles.items():
        setattr(state, name, value)
    if len(state.tableau) < 7:
        state.tableau = state.tableau + [[] for _ in range(7 - len(state.tableau))]
    return Game(1, state=state)


def test_the_deal():
    game = Game(1, random.Random(3))
    state = game.state
    assert [len(c) for c in state.tableau] == [1, 2, 3, 4, 5, 6, 7] and len(state.stock) == 24
    assert all(c[-1][2] and not any(card[2] for card in c[:-1]) for c in state.tableau)
    cards = state.stock + [card[:2] for c in state.tableau for card in c]
    assert len(set(cards)) == 52


def test_building_down_in_alternating_colours_and_turning_up():
    game = table(tableau=[[(9, S, False), (8, H, True)], [(9, C, True)], [(7, S, True)], [(7, D, True)]])
    assert not game.move(column(3), 1, column(1))  # a 7 on a 9: not one lower
    assert game.move(column(0), 1, column(1))  # red 8 on black 9
    assert game.state.tableau[0] == [(9, S, True)]  # the card under it turned up
    assert not game.move(column(3), 1, column(2))  # a 7 on a 7
    assert game.move(column(2), 1, column(1))  # black 7 on red 8
    assert game.run(column(1), 3) == [(9, C), (8, H), (7, S)]
    assert game.run(column(1), 4) is None
    game = table(tableau=[[(8, H, True)], [(7, D, True)]])
    assert not game.move(column(1), 1, column(0))  # red on red


def test_kings_to_empty_columns_and_aces_up():
    game = table(tableau=[[(13, H, True), (12, S, True)], [], [(1, D, True)], [(2, D, True)]])
    assert not game.move(column(2), 1, column(1))  # an Ace to an empty column: no
    assert game.move(column(0), 2, column(1))  # King and Queen move together
    assert game.move(column(2), 1, foundation(0))
    assert not game.move(column(3), 1, foundation(1))  # a 2 to an empty foundation: no
    assert game.move(column(3), 1, foundation(0))
    assert game.state.foundations[0] == [(1, D), (2, D)]
    assert game.move(foundation(0), 1, column(1)) is False  # 2 of diamonds on the Queen: no
    assert game.moves == 3


def test_the_stock_draws_and_recycles_one_or_three():
    game = table(stock=[(1, S), (2, S), (3, S), (4, S)])
    game.draw_count = 3
    assert game.draw() and game.state.waste == [(4, S), (3, S), (2, S)]
    assert game.draw() and game.state.waste[-1] == (1, S) and not game.state.stock
    assert game.draw()  # an empty stock takes the waste back
    assert not game.state.waste and game.state.stock == [(1, S), (2, S), (3, S), (4, S)]
    assert game.draw() and game.state.waste == [(4, S), (3, S), (2, S)]  # the same order again
    assert not table().draw()  # nothing in either


def test_undo_and_sending_up():
    game = table(tableau=[[(5, H, False), (1, C, True)]], waste=[(1, H)])
    assert game.to_foundation(WASTE) and game.to_foundation(column(0))
    assert game.state.tableau[0] == [(5, H, True)]
    assert game.undo() and game.state.tableau[0] == [(5, H, False), (1, C, True)]
    assert game.undo() and game.state.waste == [(1, H)] and game.moves == 0
    assert not game.undo()


def test_playing_off_the_rest():
    # Diamonds and clubs up already; spades and hearts in two columns and the stock, all face up.
    game = table(tableau=[[(2, S, True), (1, H, True)], [(2, H, True)], [(1, S, True)]],
                 foundations=[[(r, D) for r in range(1, 14)], [(r, C) for r in range(1, 14)], [], []])
    game.state.stock = [(r, S) for r in range(13, 2, -1)] + [(r, H) for r in range(13, 2, -1)]
    assert game.can_finish
    assert game.finish() > 0 and game.won


def test_a_column_with_a_face_down_card_cannot_be_played_off():
    game = table(tableau=[[(2, S, False), (1, H, True)]])
    assert not game.can_finish and game.finish() == 0
