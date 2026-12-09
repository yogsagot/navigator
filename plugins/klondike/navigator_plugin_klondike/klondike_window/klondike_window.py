"""The handlers behind ``klondike_window.nml``: a deal, its clock, undo, playing off the rest, and the record of
deals played and won."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.window import Window

from navigator.lib.utilities import scores

from navigator_plugin_klondike.game import Game


def draw_name(draw: int) -> str:
    return tr("Draw one") if draw == 1 else tr("Draw three")


class KlondikeWindow(Window):
    """One deal at a time, drawing *draw* (1 or 3) cards."""

    def __init__(self, draw: int = 1, game: Game | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.table.on_change = self._changed
        self.seconds = 0
        self._counted = False
        self.new_game(draw, game)

    def new_game(self, draw: int | None = None, game: Game | None = None) -> None:
        """A new deal; the one left unfinished (with a move made) counted as played."""
        from navigator_plugin_klondike import settings

        if hasattr(self, "game"):
            self._count_played()
        draw = draw if draw is not None else settings().draw
        self.game = game or Game(draw)
        self.table.game = self.game
        self.table.held = None
        self.seconds = 0
        self._counted = False
        self.title = tr("Klondike: {draw}").format(draw=draw_name(self.game.draw_count))
        self._show()
        self.table.invalidate()
        self.table.focus()

    @property
    def kind(self) -> str:
        return f"draw{self.game.draw_count}"

    def _show(self) -> None:
        game = self.game
        self.info.text = tr("{moves}   Time {time}").format(moves=tr_n("{n} move", "{n} moves", game.moves),
                                                          time=scores.time_text(self.seconds))
        if game.won:
            self.said.text = tr("Won in {time}!  F2 deals again").format(time=scores.time_text(self.seconds))
        elif game.can_finish:
            self.said.text = tr("Every card is face up: F3 plays off the rest")
        else:
            self.said.text = ""

    def tick(self) -> None:
        if self.game.moves and not self.game.won and self.focus_within:
            self.seconds += 1
            self._show()

    def _changed(self) -> None:
        self._show()
        if self.game.won and not self._counted:
            from navigator_plugin_klondike import record

            self._counted = True
            record(self.kind, won=True, seconds=self.seconds, moves=self.game.moves)

    def _count_played(self) -> None:
        """A deal left with a move made and not won: played, not won (counted once)."""
        if not self._counted and self.game.moves and not self.game.won:
            from navigator_plugin_klondike import record

            self._counted = True
            record(self.kind, won=False)

    def finish(self) -> None:
        if self.game.finish():
            self.table.held = None
            self.table.invalidate()
            self._changed()

    def undo(self) -> None:
        if self.game.won:
            return
        if self.game.undo():
            self.table.held = None
            self.table.invalidate()
            self._show()

    async def show_record(self) -> None:
        from navigator.widgets.game.best_scores_dialog import BestScoresDialog

        from navigator_plugin_klondike import records

        kept = records()
        rows = [SimpleNamespace(name=draw_name(draw), **kept.get(f"draw{draw}", {"played": 0, "won": 0, "best": 0,
                                                                              "fewest": 0}))
                for draw in (1, 3)]
        columns = (scores.Column("Game", 12, lambda row: row.name, "left"),
                   scores.Column("Played", 7, lambda row: str(row.played)),
                   scores.Column("Won", 5, lambda row: str(row.won)),
                   scores.Column("Best time", 10, lambda row: scores.time_text(row.best) if row.won else "-"),
                   scores.Column("Fewest moves", 13, lambda row: str(row.fewest) if row.won else "-"))
        await BestScoresDialog(columns, rows, 0 if self.game.draw_count == 1 else 1, title=tr("Results"),
                               help_topic="plugin_klondike/README.md#record").execute(self.application)
        self.table.focus()

    async def setup(self) -> None:
        from navigator_plugin_klondike import settings
        from navigator_plugin_klondike.setup_dialog import KlondikeSetupDialog

        shown = settings()
        chosen = await KlondikeSetupDialog(draw=shown.draw).execute(self.application)
        if chosen is not None:
            shown.draw = chosen
            from navigator.settings import save_or_say

            save_or_say("plugin_klondike", self.application)  # the section's own name: a Section has no save()
            self.new_game(chosen)
        self.table.focus()

    def close(self) -> None:
        self._count_played()
        super().close()
