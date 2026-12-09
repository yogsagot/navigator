"""The handlers behind ``mines_window.nml``: a game, its clock, and a best time at the end."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.window import Window

from navigator.lib.utilities import scores

from navigator_plugin_mines.game import PRESETS, Minefield, Size

#: The best times, per field: fastest first.
COLUMNS = (scores.Column("Name", 24, lambda entry: entry.name, "left"),
           scores.Column("Time", 8, lambda entry: scores.time_text(entry.value)))


def field_name(size: Size) -> str:
    """How a field is named in the title: a preset's name, else its size and mines."""
    names = {"beginner": tr("Beginner"), "intermediate": tr("Intermediate"), "expert": tr("Expert")}
    if size.kind in names:
        return names[size.kind]
    return tr_n("{width}×{height}, {n} mine", "{width}×{height}, {n} mines", size.mines,
                width=size.width, height=size.height)


class MinesWindow(Window):
    """One game at a time, on a field of *size*."""

    def __init__(self, size: Size | None = None, questions: bool = True, game: Minefield | None = None,
                 **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.seconds = 0
        self.questions = questions
        self.board.on_change = self._changed
        self._reported = False
        self.new_game(size, game)

    def new_game(self, size: Size | None = None, game: Minefield | None = None) -> None:
        if size is None and game is None:
            from navigator_plugin_mines import chosen_size

            size = chosen_size()
        self.game = game or Minefield(size or Size(*PRESETS["beginner"]), questions=self.questions)
        self.board.game = self.game
        self.board.fit()
        self.board.message = ""
        self.seconds = 0
        self._reported = False
        self.width = max(44, self.board.width + 4)
        self.height = self.board.height + 3
        self.board.x = (self.width - self.board.width) // 2  # from the window's outer edge
        self.title = tr("Mines: {field}").format(field=field_name(self.game.size))
        self._show()
        self.board.invalidate()
        self.board.focus()

    def _show(self) -> None:
        self.info.text = tr("Mines left {left}   Time {time}").format(
            left=self.game.mines_left, time=scores.time_text(self.seconds))

    def tick(self) -> None:
        """A second more, while a game goes on and the window has the keyboard."""
        if self.game.started and not self.game.over and self.focus_within:
            self.seconds += 1
            self._show()

    def _changed(self) -> None:
        self._show()
        game = self.game
        if game.over and not self._reported:
            self._reported = True
            if game.lost:
                self.board.message = tr("Boom!  F2 plays again")
            else:
                self.board.message = tr("Cleared in {time}!").format(time=scores.time_text(self.seconds))
                self.spawn(self._won())
            self.board.invalidate()

    async def _won(self) -> None:
        from navigator.widgets.game.best_scores_dialog import ask_name

        from navigator_plugin_mines.mines_score import MinesScore

        best = scores.Board(MinesScore, better="lower")
        kind = self.game.size.kind
        if best.place_for(kind, self.seconds) is None:
            return
        name = await ask_name(self.application, history="plugin_mines")
        place = best.enter(kind, name, self.seconds)
        await self.show_scores(place)

    async def show_scores(self, highlight: int | None = None) -> None:
        from navigator.widgets.game.best_scores_dialog import BestScoresDialog

        from navigator_plugin_mines.mines_score import MinesScore

        size = self.game.size
        await BestScoresDialog(COLUMNS, scores.Board(MinesScore, better="lower").top(size.kind), highlight,
                               title=tr("Best Times: {field}").format(field=field_name(size)),
                               help_topic="plugin_mines/README.md#best-times").execute(self.application)
        self.board.focus()

    async def setup(self) -> None:
        from navigator_plugin_mines import settings
        from navigator_plugin_mines.setup_dialog import MinesSetupDialog

        shown = settings()
        chosen = await MinesSetupDialog(field=shown.field, width=shown.width, height=shown.height,
                                        mines=shown.mines, questions=shown.questions).execute(self.application)
        if chosen is not None:
            for name, value in chosen.items():
                setattr(shown, name, value)
            from navigator.settings import save_or_say

            save_or_say("plugin_mines", self.application)  # the section's own name: a Section has no save()
            from navigator_plugin_mines import chosen_size

            self.questions = shown.questions
            self.new_game(chosen_size())
        self.board.focus()
