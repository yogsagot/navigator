"""One Sudoku game: the puzzle's givens, what the player has entered, the pencil notes, undo and redo, hints,
and its state as text to keep between sessions.  No widgets."""

from __future__ import annotations

import json
from dataclasses import dataclass

from navigator_plugin_sudoku.puzzle import UNIT_NAMES, candidates, conflicts, hidden_single, naked_single, text_of, grid_of


@dataclass(frozen=True)
class Change:
    """One cell before a move: what undo puts back (and redo the other way)."""

    index: int
    value: int
    notes: int


@dataclass(frozen=True)
class Hint:
    index: int
    digit: int
    #: Why: ``naked``, ``row``/``column``/``box`` (a hidden single in it), or ``solution``.
    reason: str


class Game:
    def __init__(self, givens: list[int], solution: list[int], difficulty: str = "medium") -> None:
        self.givens = list(givens)
        self.solution = list(solution)
        self.difficulty = difficulty
        self.values = list(givens)
        #: A mask of noted digits a cell (bits 1-9).
        self.notes = [0] * 81
        self.undos: list[Change] = []
        self.redos: list[Change] = []
        self.seconds = 0
        self.hints = 0

    def given(self, index: int) -> bool:
        return bool(self.givens[index])

    @property
    def solved(self) -> bool:
        return self.values == self.solution

    @property
    def conflicts(self) -> set[int]:
        return conflicts(self.values)

    def wrong(self) -> set[int]:
        """*Check*: the cells entered that the solution does not have."""
        return {i for i in range(81) if self.values[i] and not self.givens[i] and self.values[i] != self.solution[i]}

    def _change(self, index: int, value: int, notes: int) -> bool:
        if self.given(index) or (self.values[index], self.notes[index]) == (value, notes):
            return False
        self.undos.append(Change(index, self.values[index], self.notes[index]))
        self.redos.clear()
        self.values[index], self.notes[index] = value, notes
        return True

    def enter(self, index: int, digit: int) -> bool:
        """*digit* in the cell (the same again clears it); the digit dropped from its peers' notes."""
        if self.given(index) or self.solved:
            return False
        value = 0 if self.values[index] == digit else digit
        changed = self._change(index, value, 0)
        if changed and value:
            from navigator_plugin_sudoku.puzzle import PEERS

            for peer in PEERS[index]:
                self.notes[peer] &= ~(1 << value)
        return changed

    def toggle_note(self, index: int, digit: int) -> bool:
        if self.given(index) or self.values[index] or self.solved:
            return False
        return self._change(index, 0, self.notes[index] ^ (1 << digit))

    def clear(self, index: int) -> bool:
        if self.given(index) or self.solved:
            return False
        return self._change(index, 0, 0)

    def undo(self) -> int | None:
        """The last move taken back: its cell, or None."""
        return self._swap(self.undos, self.redos)

    def redo(self) -> int | None:
        return self._swap(self.redos, self.undos)

    def _swap(self, source: list[Change], target: list[Change]) -> int | None:
        if not source:
            return None
        change = source.pop()
        target.append(Change(change.index, self.values[change.index], self.notes[change.index]))
        self.values[change.index], self.notes[change.index] = change.value, change.notes
        return change.index

    def hint(self) -> Hint | None:
        """One cell to fill, and why: a cell only one digit fits, else a digit with one place in a unit, else
        the solution's digit (where a wrong entry blocks the rest, it is the first wrong cell's)."""
        if self.solved:
            return None
        wrong = sorted(self.wrong())
        if wrong:
            return Hint(wrong[0], self.solution[wrong[0]], "solution")
        found = naked_single(self.values)
        if found is not None:
            return Hint(found[0], found[1], "naked")
        single = hidden_single(self.values)
        if single is not None:
            return Hint(single[0], single[1], UNIT_NAMES[single[2]])
        empty = next(i for i in range(81) if not self.values[i])
        return Hint(empty, self.solution[empty], "solution")

    def take_hint(self, hint: Hint) -> None:
        self.hints += 1
        self._change(hint.index, hint.digit, 0)

    def fits(self, index: int) -> list[int]:
        from navigator_plugin_sudoku.puzzle import digits

        return digits(candidates(self.values, index))

    # -- kept between sessions ------------------------------------------------------------------

    def state(self) -> dict:
        return {"givens": text_of(self.givens), "solution": text_of(self.solution), "values": text_of(self.values),
                "notes": json.dumps(self.notes), "difficulty": self.difficulty, "seconds": self.seconds,
                "hints": self.hints}

    @classmethod
    def from_state(cls, state: dict) -> "Game":
        game = cls(grid_of(state["givens"]), grid_of(state["solution"]), state.get("difficulty", "medium"))
        game.values = grid_of(state["values"])
        try:
            notes = json.loads(state.get("notes") or "[]")
        except ValueError:
            notes = []
        game.notes = [int(n) for n in notes][:81] + [0] * max(0, 81 - len(notes))
        game.seconds = int(state.get("seconds", 0))
        game.hints = int(state.get("hints", 0))
        return game
