"""Reversi's rules: an 8x8 board, dark and light discs; a move must outflank -- trap a straight line of the
other side's discs between the new disc and one of its own -- and every disc trapped turns over.  A side with
no move passes; when neither has one the game is over, and the side with more discs wins.  No widgets."""

from __future__ import annotations

from dataclasses import dataclass

EMPTY, DARK, LIGHT = 0, 1, 2
DIRECTIONS = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))


def other(side: int) -> int:
    return LIGHT if side == DARK else DARK


def start() -> list[int]:
    board = [EMPTY] * 64
    board[27] = board[36] = LIGHT
    board[28] = board[35] = DARK
    return board


def flips(board: list[int], index: int, side: int) -> list[int]:
    """The discs a disc of *side* at *index* would turn over (none: not a move)."""
    if board[index] != EMPTY:
        return []
    row, col = divmod(index, 8)
    enemy = other(side)
    turned: list[int] = []
    for d_row, d_col in DIRECTIONS:
        line = []
        r, c = row + d_row, col + d_col
        while 0 <= r < 8 and 0 <= c < 8 and board[r * 8 + c] == enemy:
            line.append(r * 8 + c)
            r, c = r + d_row, c + d_col
        if line and 0 <= r < 8 and 0 <= c < 8 and board[r * 8 + c] == side:
            turned.extend(line)
    return turned


def moves(board: list[int], side: int) -> dict[int, list[int]]:
    """Every move *side* has, with what each turns over."""
    found = {}
    for index in range(64):
        if board[index] == EMPTY:
            turned = flips(board, index, side)
            if turned:
                found[index] = turned
    return found


def played(board: list[int], index: int, side: int, turned: list[int]) -> list[int]:
    after = list(board)
    after[index] = side
    for i in turned:
        after[i] = side
    return after


@dataclass(frozen=True)
class Turn:
    """The board and whose move it was, before a move: what undo goes back to."""

    board: tuple[int, ...]
    side: int


class Game:
    """One game: dark moves first."""

    def __init__(self) -> None:
        self.board = start()
        self.side = DARK
        self.history: list[Turn] = []
        #: The last move played, and the side that passed last (shown, then forgotten).
        self.last: int | None = None
        self.passed: int | None = None

    def count(self, side: int) -> int:
        return self.board.count(side)

    @property
    def legal(self) -> dict[int, list[int]]:
        return moves(self.board, self.side)

    @property
    def over(self) -> bool:
        return not moves(self.board, DARK) and not moves(self.board, LIGHT)

    @property
    def winner(self) -> int | None:
        """Who has more discs at the end; None for a draw (or a game still going)."""
        if not self.over:
            return None
        dark, light = self.count(DARK), self.count(LIGHT)
        return DARK if dark > light else LIGHT if light > dark else None

    def play(self, index: int) -> bool:
        """The side to move plays at *index*; the turn passes over a side that has no move."""
        turned = flips(self.board, index, self.side)
        if not turned:
            return False
        self.history.append(Turn(tuple(self.board), self.side))
        self.board = played(self.board, index, self.side, turned)
        self.last = index
        self.side = other(self.side)
        self.passed = None
        if not moves(self.board, self.side) and moves(self.board, other(self.side)):
            self.passed = self.side
            self.side = other(self.side)
        return True

    def undo(self, until: int | None = None) -> bool:
        """The last move taken back -- with *until*, moves back to the last time it was *until*'s turn."""
        if not self.history:
            return False
        while self.history:
            turn = self.history.pop()
            self.board, self.side = list(turn.board), turn.side
            if until is None or turn.side == until:
                break
        self.last = self.passed = None
        return True
