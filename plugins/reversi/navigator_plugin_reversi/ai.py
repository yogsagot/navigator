"""The computer's moves: an alpha-beta search of a board valued by where its discs are (corners best, the squares
next to an empty corner worst -- and no longer bad once that corner is taken) and how many moves each side has
left; a finished game by its discs alone.

The easy player looks one move ahead (and picks among its three best), the normal one three.  The strong one
deepens a move at a time -- 1, 2, 3... up to six -- and plays what the deepest search finished within its
second found: a fixed depth would take seconds in the middle of a game.  Runs on a thread."""

from __future__ import annotations

import random
import time

from navigator_plugin_reversi.game import DARK, LIGHT, moves, other, played

#: How much a disc on each square is worth.
WEIGHTS = (
    100, -20, 10, 5, 5, 10, -20, 100,
    -20, -50, -2, -2, -2, -2, -50, -20,
    10, -2, 1, 1, 1, 1, -2, 10,
    5, -2, 1, 0, 0, 1, -2, 5,
    5, -2, 1, 0, 0, 1, -2, 5,
    10, -2, 1, 1, 1, 1, -2, 10,
    -20, -50, -2, -2, -2, -2, -50, -20,
    100, -20, 10, 5, 5, 10, -20, 100,
)

#: How deep each strength looks (the strong one: at most).
DEPTHS = {"easy": 1, "normal": 3, "strong": 6}

#: The strong player's time for a move, in seconds.
BUDGET = 1.0


class OutOfTime(Exception):
    pass

WIN = 100_000

#: Each corner and the three squares beside it, which are worth those negative weights only while the corner is
#: empty: next to a corner already taken they are as good as any edge.
CORNERS = {0: (1, 8, 9), 7: (6, 14, 15), 56: (48, 49, 57), 63: (54, 55, 62)}
TAKEN_NEIGHBOUR = 5


def weights_for(board: list[int]) -> list[int]:
    weights = list(WEIGHTS)
    for corner, beside in CORNERS.items():
        if board[corner]:
            for index in beside:
                weights[index] = TAKEN_NEIGHBOUR
    return weights


def value(board: list[int], side: int) -> int:
    """*board* as *side* sees it."""
    enemy = other(side)
    mine, theirs = moves(board, side), moves(board, enemy)
    if not mine and not theirs:
        difference = board.count(side) - board.count(enemy)
        return WIN + difference if difference > 0 else -WIN + difference if difference < 0 else 0
    weights = weights_for(board)
    score = sum(weights[i] for i in range(64) if board[i] == side) - sum(weights[i] for i in range(64) if board[i] == enemy)
    return score + 5 * (len(mine) - len(theirs))


def search(board: list[int], side: int, depth: int, alpha: int, beta: int, deadline: float | None = None) -> int:
    if deadline is not None and time.monotonic() > deadline:
        raise OutOfTime
    legal = moves(board, side)
    if depth == 0 or (not legal and not moves(board, other(side))):
        return value(board, side)
    if not legal:
        return -search(board, other(side), depth - 1, -beta, -alpha, deadline)
    best = -WIN * 2
    for index in sorted(legal, key=lambda i: -WEIGHTS[i]):
        score = -search(played(board, index, side, legal[index]), other(side), depth - 1, -beta, -alpha, deadline)
        best = max(best, score)
        alpha = max(alpha, score)
        if alpha >= beta:
            break
    return best


def _ranked(board: list[int], side: int, legal: dict[int, list[int]], depth: int, rng: random.Random,
            deadline: float | None = None) -> list[tuple[int, float, int]]:
    scored = []
    for index in sorted(legal, key=lambda i: -WEIGHTS[i]):
        score = -search(played(board, index, side, legal[index]), other(side), depth - 1, -WIN * 2, WIN * 2,
                        deadline)
        scored.append((score, rng.random(), index))
    scored.sort(reverse=True)
    return scored


def choose(board: list[int], side: int, strength: str = "normal", rng: random.Random | None = None,
           budget: float = BUDGET) -> int | None:
    """The move *side* plays, or None when it has none."""
    legal = moves(board, side)
    if not legal:
        return None
    rng = rng or random.Random()
    if strength == "easy":
        return rng.choice(_ranked(board, side, legal, DEPTHS["easy"], rng)[:3])[2]
    if strength != "strong":
        return _ranked(board, side, legal, DEPTHS["normal"], rng)[0][2]
    deadline = time.monotonic() + budget
    best = _ranked(board, side, legal, 1, rng)[0][2]
    for depth in range(2, DEPTHS["strong"] + 1):
        try:
            best = _ranked(board, side, legal, depth, rng, deadline)[0][2]
        except OutOfTime:
            break
    return best


__all__ = ["DARK", "LIGHT", "DEPTHS", "choose", "value"]
