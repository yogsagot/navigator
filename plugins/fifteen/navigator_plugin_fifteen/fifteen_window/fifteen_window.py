"""The handlers behind ``fifteen_window.nml``: a game, its clock, and a best score at the end."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window import Window

from navigator.lib.utilities import scores

from navigator_plugin_fifteen.fifteen_window.tile_board import TILE_HEIGHT, TILE_WIDTH
from navigator_plugin_fifteen.puzzle import Puzzle

#: The best games, per size: fewest moves first.
COLUMNS = (scores.Column("Name", 24, lambda entry: entry.name, "left"),
           scores.Column("Moves", 6, lambda entry: str(entry.value)),
           scores.Column("Time", 8, lambda entry: scores.time_text(entry.seconds)))


def board(model: type) -> scores.Board:
    return scores.Board(model, better="lower")


class FifteenWindow(Window):
    """One game at a time, on a board of the setting's size (or *size*)."""

    def __init__(self, size: int = 4, puzzle: Puzzle | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.seconds = 0
        self.board.on_move = self._moved
        self._ending = False
        self.new_game(size, puzzle)

    @property
    def kind(self) -> str:
        return f"{self.puzzle.size}x{self.puzzle.size}"

    def new_game(self, size: int | None = None, puzzle: Puzzle | None = None) -> None:
        if size is None:
            from navigator_plugin_fifteen import settings

            size = settings().size
        self.puzzle = puzzle or Puzzle(size)
        self.board.puzzle = self.puzzle
        self.seconds = 0
        self.board.width = self.puzzle.size * TILE_WIDTH
        self.board.height = self.puzzle.size * TILE_HEIGHT
        self.width = max(38, self.board.width + 4)
        self.height = self.board.height + 5
        self.board.x = (self.width - self.board.width) // 2
        self.title = tr("Fifteen Puzzle {size}").format(size=self.kind.replace("x", "×"))
        self._show()
        self.board.invalidate()
        self.board.focus()

    def _show(self) -> None:
        moves = tr_n("{n} move", "{n} moves", self.puzzle.moves)
        self.info.text = f"{moves}   {scores.time_text(self.seconds)}"
        if self.puzzle.solved:
            self.info.text = tr("Solved!  {moves} in {time}").format(moves=moves, time=scores.time_text(self.seconds))

    def tick(self) -> None:
        """A second more, while a game is going on (a move made, not solved) and the window has the keyboard."""
        if self.puzzle.moves and not self.puzzle.solved and self.focus_within:
            self.seconds += 1
            self._show()

    def _moved(self) -> None:
        self._show()
        if self.puzzle.solved and not self._ending:
            self.spawn(self._won())

    async def _won(self) -> None:
        from navigator.widgets.game.best_scores_dialog import ask_name

        from navigator_plugin_fifteen.fifteen_score import FifteenScore

        self._ending = True
        try:
            app = self.application
            best = board(FifteenScore)
            place = best.place_for(self.kind, self.puzzle.moves)
            if place is None:
                await Dialog(title=tr("Solved!"), prompt=tr("{moves} in {time}").format(
                    moves=tr_n("{n} move", "{n} moves", self.puzzle.moves), time=scores.time_text(self.seconds)),
                    buttons="ok").execute(app)
                return
            name = await ask_name(app, history="plugin_fifteen")
            place = best.enter(self.kind, name, self.puzzle.moves, seconds=self.seconds)
            await self.show_scores(place)
        finally:
            self._ending = False

    async def show_scores(self, highlight: int | None = None) -> None:
        from navigator.widgets.game.best_scores_dialog import BestScoresDialog

        from navigator_plugin_fifteen.fifteen_score import FifteenScore

        await BestScoresDialog(COLUMNS, board(FifteenScore).top(self.kind), highlight,
                               title=tr("Best Scores {size}").format(size=self.kind.replace("x", "×")),
                               help_topic="plugin_fifteen/README.md#best-scores").execute(self.application)
        self.board.focus()

    async def setup(self) -> None:
        from navigator_plugin_fifteen import settings
        from navigator_plugin_fifteen.setup_dialog import FifteenSetupDialog

        chosen = await FifteenSetupDialog(size=settings().size).execute(self.application)
        if chosen is not None:
            settings().size = chosen
            from navigator.settings import save_or_say

            save_or_say("plugin_fifteen", self.application)  # the section's own name: a Section has no save()
            self.new_game(chosen)
        self.board.focus()
