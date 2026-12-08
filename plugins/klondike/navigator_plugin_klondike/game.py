"""Klondike patience's rules: a deck dealt into seven columns, the rest a stock drawn one or three at a time.
Cards build down the columns in alternating colours, and up the four foundations by suit from the Ace; the game
is won with all 52 on the foundations.  An empty column takes a King.  No widgets; the caller gives the
randomness.

A card is ``(rank, suit)``: ranks 1 (Ace) to 13 (King), suits 0-3 (spades, hearts, diamonds, clubs; hearts and
diamonds red).  A column holds ``(rank, suit, face_up)``.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

SUITS = "♠♥♦♣"
ASCII_SUITS = "SHDC"
RANKS = {1: "A", 11: "J", 12: "Q", 13: "K"}

Card = tuple[int, int]


def red(card: Card) -> bool:
    return card[1] in (1, 2)


def rank_text(rank: int) -> str:
    return RANKS.get(rank, str(rank))


@dataclass(frozen=True)
class Where:
    """A pile: ``stock``, ``waste``, ``foundation`` (0-3) or ``tableau`` (0-6)."""

    kind: str
    index: int = 0


STOCK, WASTE = Where("stock"), Where("waste")


def foundation(index: int) -> Where:
    return Where("foundation", index)


def column(index: int) -> Where:
    return Where("tableau", index)


@dataclass
class State:
    stock: list[Card] = field(default_factory=list)
    waste: list[Card] = field(default_factory=list)
    foundations: list[list[Card]] = field(default_factory=lambda: [[] for _ in range(4)])
    tableau: list[list[tuple[int, int, bool]]] = field(default_factory=lambda: [[] for _ in range(7)])

    def copy(self) -> "State":
        return State(list(self.stock), list(self.waste), [list(f) for f in self.foundations],
                     [list(c) for c in self.tableau])


class Game:
    """One deal, drawing *draw* (1 or 3) cards at a time."""

    def __init__(self, draw: int = 1, rng: random.Random | None = None, state: State | None = None) -> None:
        self.draw_count = 3 if draw == 3 else 1
        self.moves = 0
        self.history: list[tuple[State, int]] = []
        if state is not None:
            self.state = state
            return
        deck = [(rank, suit) for suit in range(4) for rank in range(1, 14)]
        (rng or random.Random()).shuffle(deck)
        self.state = State()
        for index in range(7):
            for depth in range(index + 1):
                rank, suit = deck.pop()
                self.state.tableau[index].append((rank, suit, depth == index))
        self.state.stock = deck

    # -- what is where ---------------------------------------------------------------------------

    @property
    def won(self) -> bool:
        return all(len(pile) == 13 for pile in self.state.foundations)

    def top(self, where: Where) -> Card | None:
        state = self.state
        if where.kind == "waste":
            return state.waste[-1] if state.waste else None
        if where.kind == "foundation":
            pile = state.foundations[where.index]
            return pile[-1] if pile else None
        if where.kind == "tableau":
            pile = state.tableau[where.index]
            return pile[-1][:2] if pile and pile[-1][2] else None
        return None

    def run(self, where: Where, count: int = 1) -> list[Card] | None:
        """The *count* cards on top of *where* that can be moved together: face up and, in a column, built
        down in alternating colours; None when they cannot."""
        state = self.state
        if count < 1:
            return None
        if where.kind in ("waste", "foundation"):
            card = self.top(where)
            return [card] if card is not None and count == 1 else None
        if where.kind != "tableau":
            return None
        pile = state.tableau[where.index]
        if count > len(pile):
            return None
        cards = pile[-count:]
        if not all(up for _, _, up in cards):
            return None
        for lower, upper in zip(cards, cards[1:]):
            if upper[0] != lower[0] - 1 or red(upper[:2]) == red(lower[:2]):
                return None
        return [card[:2] for card in cards]

    def accepts(self, target: Where, cards: list[Card]) -> bool:
        """Whether *cards* (the first the lowest) can go on *target*."""
        state = self.state
        first = cards[0]
        if target.kind == "foundation":
            if len(cards) != 1:
                return False
            pile = state.foundations[target.index]
            if not pile:
                return first[0] == 1
            return pile[-1][1] == first[1] and first[0] == pile[-1][0] + 1
        if target.kind == "tableau":
            pile = state.tableau[target.index]
            if not pile:
                return first[0] == 13
            rank, suit, up = pile[-1]
            return up and first[0] == rank - 1 and red(first) != red((rank, suit))
        return False

    # -- moves -----------------------------------------------------------------------------------

    def _save(self) -> None:
        self.history.append((self.state.copy(), self.moves))

    def move(self, source: Where, count: int, target: Where) -> bool:
        """*count* cards from *source* to *target*; a column's new top card turned up."""
        if source == target:
            return False
        cards = self.run(source, count)
        if cards is None or not self.accepts(target, cards):
            return False
        self._save()
        state = self.state
        if source.kind == "waste":
            state.waste.pop()
        elif source.kind == "foundation":
            state.foundations[source.index].pop()
        else:
            pile = state.tableau[source.index]
            del pile[-count:]
            if pile and not pile[-1][2]:
                pile[-1] = (pile[-1][0], pile[-1][1], True)
        if target.kind == "foundation":
            state.foundations[target.index].extend(cards)
        else:
            state.tableau[target.index].extend((rank, suit, True) for rank, suit in cards)
        self.moves += 1
        return True

    def draw(self) -> bool:
        """Cards from the stock to the waste; an empty stock takes the waste back, in order."""
        state = self.state
        if not state.stock and not state.waste:
            return False
        self._save()
        if state.stock:
            for _ in range(min(self.draw_count, len(state.stock))):
                state.waste.append(state.stock.pop())
        else:
            state.stock = state.waste[::-1]
            state.waste = []
        self.moves += 1
        return True

    def to_foundation(self, source: Where) -> bool:
        """*source*'s top card to whichever foundation takes it (a double click)."""
        cards = self.run(source, 1)
        if cards is None or source.kind == "foundation":
            return False
        for index in range(4):
            if self.accepts(foundation(index), cards):
                return self.move(source, 1, foundation(index))
        return False

    def undo(self) -> bool:
        if not self.history:
            return False
        self.state, self.moves = self.history.pop()
        return True

    # -- the end ---------------------------------------------------------------------------------

    @property
    def can_finish(self) -> bool:
        """Every column's cards are face up: what is left can be played off by itself."""
        return not self.won and all(up for pile in self.state.tableau for _, _, up in pile)

    def finish(self) -> int:
        """The cards played up to the foundations, drawing through the stock as needed; how many moves it took.
        Stops (short of won) when a whole pass through the stock finds nothing to play."""
        if not self.can_finish:
            return 0
        made = 0
        idle = 0
        while not self.won:
            sources = [WASTE] + [column(i) for i in range(7)]
            if any(self.to_foundation(source) for source in sources):
                made += 1
                idle = 0
                continue
            stock_and_waste = len(self.state.stock) + len(self.state.waste)
            if not stock_and_waste or idle > stock_and_waste + 1:
                break
            self.draw()
            made += 1
            idle += 1
        return made
