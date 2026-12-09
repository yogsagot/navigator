"""The handlers behind ``sudoku_window.nml``: a puzzle made on a thread, hints, checking, undo, the clock, the
game kept when the window closes, and a best time at the end."""

from __future__ import annotations

import asyncio
from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.window import Window

from navigator.lib.utilities import scores

from navigator_plugin_sudoku.game import Game, Hint
from navigator_plugin_sudoku.puzzle import generate

#: The best times, per difficulty: fastest first.
COLUMNS = (scores.Column("Name", 24, lambda entry: entry.name, "left"),
           scores.Column("Time", 8, lambda entry: scores.time_text(entry.value)))


def difficulty_name(difficulty: str) -> str:
    return {"easy": tr("Easy"), "medium": tr("Medium"), "hard": tr("Hard")}.get(difficulty, difficulty)


def hint_text(hint: Hint) -> str:
    """Why a hint's digit goes where it does, as a sentence."""
    if hint.reason == "naked":
        return tr("Hint: only {digit} fits this cell").format(digit=hint.digit)
    if hint.reason == "row":
        return tr("Hint: {digit} has no other place in this row").format(digit=hint.digit)
    if hint.reason == "column":
        return tr("Hint: {digit} has no other place in this column").format(digit=hint.digit)
    if hint.reason == "box":
        return tr("Hint: {digit} has no other place in this box").format(digit=hint.digit)
    return tr("Hint: the solution has {digit} here").format(digit=hint.digit)


class SudokuWindow(Window):
    """One puzzle at a time: *game* when given (a saved one), else one made at the settings' difficulty."""

    def __init__(self, game: Game | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.game: Game | None = None
        self._reported = False
        self.grid.on_change = self._changed
        self.grid.on_move = self._moved
        if game is not None:
            self._start(game)
        else:
            self.info.text = tr("Making a puzzle...")

    def mounted(self) -> None:
        super().mounted()
        if self.game is None:
            self.spawn(self.new_game())

    # -- a game ----------------------------------------------------------------------------------

    async def new_game(self, difficulty: str | None = None) -> None:
        """A puzzle made on a thread (a hard one can take most of a second)."""
        from navigator_plugin_sudoku import settings

        difficulty = difficulty or settings().difficulty
        self.info.text = tr("Making a puzzle...")
        self.said.text = ""
        # Nothing to play while it is made: a hint, a check or a key would go to a game about to be replaced.
        self.game = self.grid.game = None
        self.grid.invalidate()
        givens, solution = await asyncio.to_thread(generate, difficulty)
        self._start(Game(givens, solution, difficulty))

    def _start(self, game: Game) -> None:
        self.game = game
        self.grid.game = game
        self.grid.marked = set()
        self.grid.cursor = next((i for i in range(81) if not game.values[i]), 40)
        self._reported = game.solved
        self.title = tr("Sudoku: {difficulty}").format(difficulty=difficulty_name(game.difficulty))
        self._show()
        self._moved(self.grid.cursor)
        self.grid.invalidate()
        self.grid.focus()

    def _show(self) -> None:
        game = self.game
        if game is None:
            return
        parts = [scores.time_text(game.seconds)]
        if game.hints:
            parts.append(tr_n("{n} hint", "{n} hints", game.hints))
        if self.grid.pencil:
            parts.append(tr("Pencil"))
        self.info.text = "   ".join(parts)

    def tick(self) -> None:
        game = self.game
        if game is not None and not game.solved and self.focus_within:
            game.seconds += 1
            self._show()

    def _moved(self, index: int) -> None:
        """The cursor's cell: its notes said, or nothing."""
        game = self.game
        if game is None or self._reported:
            return
        noted = [str(d) for d in range(1, 10) if game.notes[index] >> d & 1]
        self.said.text = tr("Notes: {digits}").format(digits=" ".join(noted)) if noted and not game.values[index] else ""

    def _changed(self, index: int) -> None:
        self._show()
        self._moved(index)
        game = self.game
        if game is not None and game.solved and not self._reported:
            self._reported = True
            self.said.text = tr("Solved in {time}!").format(time=scores.time_text(game.seconds))
            self.spawn(self._won())

    # -- the menu's ------------------------------------------------------------------------------

    def checks(self, command: Any) -> bool | None:
        """The *Game* menu ticks *Pencil mode* while it is on."""
        from navigator_plugin_sudoku.commands import SudokuPencil

        if isinstance(command, SudokuPencil):
            return self.grid.pencil
        return super().checks(command)

    def toggle_pencil(self) -> None:
        self.grid.pencil = not self.grid.pencil
        self._show()

    def hint(self) -> None:
        game = self.game
        if game is None or game.solved:
            return
        found = game.hint()
        if found is None:
            return
        game.take_hint(found)
        self.grid.cursor = found.index
        self.grid.marked = set()
        self.grid.invalidate()
        self._changed(found.index)
        if not self._reported:
            self.said.text = hint_text(found)

    def check(self) -> None:
        game = self.game
        if game is None or game.solved:
            return
        wrong = game.wrong()
        self.grid.marked = wrong
        self.grid.invalidate()
        self.said.text = (tr_n("{n} cell is wrong", "{n} cells are wrong", len(wrong)) if wrong
                          else tr("Nothing wrong so far"))

    def undo(self) -> None:
        self._back(self.game.undo() if self.game is not None else None)

    def redo(self) -> None:
        self._back(self.game.redo() if self.game is not None else None)

    def _back(self, index: int | None) -> None:
        if index is None:
            return
        self.grid.cursor = index
        self.grid.marked = set()
        self.grid.invalidate()
        self._changed(index)

    # -- the end ---------------------------------------------------------------------------------

    async def _won(self) -> None:
        from navigator.widgets.game.best_scores_dialog import ask_name

        from navigator_plugin_sudoku.sudoku_score import SudokuScore

        game = self.game
        if game is None:
            return
        if game.hints:
            self.said.text = tr_n("Solved in {time} with {n} hint: not a best time",
                                  "Solved in {time} with {n} hints: not a best time", game.hints,
                                  time=scores.time_text(game.seconds))
            return
        best = scores.Board(SudokuScore, better="lower")
        if best.place_for(game.difficulty, game.seconds) is None:
            return
        name = await ask_name(self.application, history="plugin_sudoku")
        place = best.enter(game.difficulty, name, game.seconds)
        await self.show_scores(place)

    async def show_scores(self, highlight: int | None = None) -> None:
        from navigator.widgets.game.best_scores_dialog import BestScoresDialog

        from navigator_plugin_sudoku import settings
        from navigator_plugin_sudoku.sudoku_score import SudokuScore

        difficulty = self.game.difficulty if self.game is not None else settings().difficulty
        await BestScoresDialog(COLUMNS, scores.Board(SudokuScore, better="lower").top(difficulty), highlight,
                               title=tr("Best Times: {difficulty}").format(difficulty=difficulty_name(difficulty)),
                               help_topic="plugin_sudoku/README.md#best-times").execute(self.application)
        self.grid.focus()

    async def setup(self) -> None:
        from navigator_plugin_sudoku import settings
        from navigator_plugin_sudoku.setup_dialog import SudokuSetupDialog

        shown = settings()
        chosen = await SudokuSetupDialog(difficulty=shown.difficulty).execute(self.application)
        if chosen is not None:
            shown.difficulty = chosen
            from navigator.settings import save_or_say

            save_or_say("plugin_sudoku", self.application)  # the section's own name: a Section has no save()
            await self.new_game(chosen)
        self.grid.focus()

    def close(self) -> None:
        from navigator_plugin_sudoku import keep

        keep(self.game)
        super().close()
