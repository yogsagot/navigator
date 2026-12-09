"""The handlers behind ``snake_window.nml``: a game, its clock, pausing when the keyboard goes elsewhere, and a
best score at the end."""

from __future__ import annotations

import time
from typing import Any

from navkit.i18n import tr
from navkit.reactive import effect
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window import Window

from navigator.lib.utilities import scores

from navigator_plugin_snake.game import Game

#: The best games, with walls and without: highest score first.
COLUMNS = (scores.Column("Name", 24, lambda entry: entry.name, "left"),
           scores.Column("Score", 7, lambda entry: str(entry.value)),
           scores.Column("Length", 7, lambda entry: str(entry.length)),
           scores.Column("Speed", 6, lambda entry: str(entry.speed)))


def kind_of(walls: bool) -> str:
    return "walls" if walls else "wrap"


class SnakeWindow(Window):
    """One game at a time, at the settings' speed and walls (or those given)."""

    def __init__(self, speed: int = 5, walls: bool = True, game: Game | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._held = False
        self._reported = False
        self._last = 0.0
        self.new_game(speed, walls, game)

    def mounted(self) -> None:
        super().mounted()
        effect(self, SnakeWindow._pause_when_left)

    def _pause_when_left(self) -> None:
        """The game stops whenever the window loses the keyboard -- having had it, as the built-in game's."""
        if self.focus_within:
            self._held = True
        elif self._held and self.game.running:
            self.game.paused = True
            self.field.invalidate()

    def new_game(self, speed: int | None = None, walls: bool | None = None, game: Game | None = None) -> None:
        from navigator_plugin_snake import settings

        shown = settings()
        self.game = game or Game(speed if speed is not None else shown.speed,
                                 walls if walls is not None else shown.walls)
        self.field.game = self.game
        self._reported = False
        self.title = tr("Snake") if self.game.walls else tr("Snake (no walls)")
        self._last = time.monotonic()
        self._show()
        self.field.invalidate()
        self.field.focus()

    def _show(self) -> None:
        from navigator_plugin_snake.snake_score import SnakeScore

        game = self.game
        best = scores.Board(SnakeScore).top(kind_of(game.walls))
        top = best[0].value if best else 0
        self.info.text = tr("Score {score}   Length {length}   Speed {speed}   Best {best}").format(
            score=game.score, length=game.length, speed=game.speed, best=max(top, game.score))

    def pause(self) -> None:
        self.game.toggle_pause()
        self.field.invalidate()

    def tick(self) -> None:
        """Time since the last tick (the timer's own beat is not counted on), given to the game."""
        now = time.monotonic()
        spent, self._last = round((now - self._last) * 1000), now
        game = self.game
        if game.tick(min(spent, game.delay)):
            self.field.invalidate()
            self._show()
        if game.over and not self._reported:
            # Once a game: the end asks for a name, or says the score.
            self._reported = True
            self.field.invalidate()
            self._show()
            self.spawn(self._game_over())

    async def _game_over(self) -> None:
        from navigator.widgets.game.best_scores_dialog import ask_name

        from navigator_plugin_snake.snake_score import SnakeScore

        game = self.game
        try:
            app = self.application
            best = scores.Board(SnakeScore)
            kind = kind_of(game.walls)
            if best.place_for(kind, game.score) is None:
                await Dialog(title=tr("Game over"), prompt=tr("Final score: {score}").format(score=game.score),
                             buttons="ok").execute(app)
                return
            name = await ask_name(app, history="plugin_snake")
            place = best.enter(kind, name, game.score, length=game.length, speed=game.speed)
            self._show()
            await self.show_scores(place)
        finally:
            self.field.focus()

    async def show_scores(self, highlight: int | None = None) -> None:
        from navigator.widgets.game.best_scores_dialog import BestScoresDialog

        from navigator_plugin_snake.snake_score import SnakeScore

        if self.game.running:
            self.game.paused = True
            self.field.invalidate()
        kind = kind_of(self.game.walls)
        await BestScoresDialog(COLUMNS, scores.Board(SnakeScore).top(kind), highlight,
                               title=tr("Best Scores") if self.game.walls else tr("Best Scores (no walls)"),
                               help_topic="plugin_snake/README.md#best-scores").execute(self.application)
        self.field.focus()

    async def setup(self) -> None:
        from navigator_plugin_snake import settings
        from navigator_plugin_snake.setup_dialog import SnakeSetupDialog

        if self.game.running:
            self.game.paused = True
            self.field.invalidate()
        shown = settings()
        chosen = await SnakeSetupDialog(speed=shown.speed, walls=shown.walls).execute(self.application)
        if chosen is not None:
            shown.speed, shown.walls = chosen
            from navigator.settings import save_or_say

            save_or_say("plugin_snake", self.application)  # the section's own name: a Section has no save()
            self.new_game(*chosen)
        self.field.focus()
