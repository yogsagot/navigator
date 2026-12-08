"""Snake's rules: moving, turning, eating, the walls or wrapping, and the end."""

from __future__ import annotations

import random

from navigator_plugin_snake.game import DELAYS, Game


def game(**kwargs):
    g = Game(rng=random.Random(1), width=10, height=6, **kwargs)
    g.food = None  # tests place it themselves
    return g


def test_it_waits_for_the_first_turn_then_steps_by_its_delay():
    g = game(speed=1)
    head = g.snake[0]
    assert not g.tick(10_000)  # not started
    g.turn("right")  # the way it goes: starts it, nothing queued
    assert g.started and not g.turns
    assert not g.tick(DELAYS[0] - 1) and g.tick(1)
    assert g.snake[0] == (head[0], head[1] + 1) and g.length == 3


def test_turns_are_buffered_two_ahead_and_never_back_onto_itself():
    g = game()
    g.turn("left")  # straight back: ignored
    assert not g.turns and g.started
    g.turn("down")
    g.turn("left")
    g.turn("up")  # a third: not kept
    assert list(g.turns) == ["down", "left"]
    row, col = g.snake[0]
    g.step()
    g.step()
    assert g.snake[0] == (row + 1, col - 1) and g.direction == "left"


def test_eating_grows_scores_and_moves_the_food_off_the_snake():
    g = game(speed=4)
    row, col = g.snake[0]
    g.food = (row, col + 1)
    g.started = True
    g.step()
    assert g.length == 4 and g.eaten == 1 and g.score == 8  # speed 4, doubled with walls
    assert g.food is not None and g.food not in g.snake


def test_the_wall_ends_it_and_without_walls_it_wraps():
    g = game()
    g.started = True
    while not g.over:
        g.step()
    assert g.snake[0][1] == 9  # stopped at the last column
    g = game(walls=False)
    g.started = True
    for _ in range(10):
        g.step()
    assert not g.over and g.snake[0][1] == (2 + 10) % 10


def test_running_into_itself_ends_it_but_the_tail_cell_is_free():
    g = Game(rng=random.Random(1), width=10, height=6)
    g.snake.clear()
    g.snake.extend([(2, 2), (2, 3), (3, 3), (3, 2)])  # a square: the head next to its own tail
    g.direction, g.food, g.started = "left", None, True
    g.turn("down")  # into (3, 2), which the tail leaves this step
    g.step()
    assert not g.over and g.snake[0] == (3, 2)
    g = Game(rng=random.Random(1), width=10, height=6)
    g.snake.clear()
    g.snake.extend([(2, 2), (2, 3), (3, 3), (3, 2), (3, 1)])
    g.direction, g.food, g.started = "left", None, True
    g.turn("down")
    g.step()
    assert g.over and not g.won


def test_a_full_field_is_won():
    g = Game(rng=random.Random(1), width=2, height=2)
    g.snake.clear()
    g.snake.extend([(0, 0), (1, 0), (1, 1)])
    g.food, g.direction, g.started = (0, 1), "right", True
    g.step()
    assert g.over and g.won and g.food is None


def test_pause():
    g = game()
    g.toggle_pause()
    assert not g.paused  # not started: nothing to pause
    g.turn("up")
    g.toggle_pause()
    assert g.paused and not g.tick(10_000)
    g.turn("left")  # an arrow goes on
    assert g.running
