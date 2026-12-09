"""The handlers behind ``reversi_window.nml``: whose move it is, the computer's moves (thought on a thread),
undo, and the record of games against the computer."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any

from navkit.i18n import tr
from navml.widgets.window import Window

from navigator.lib.utilities import scores

from navigator_plugin_reversi import ai
from navigator_plugin_reversi.game import DARK, LIGHT, Game
from navigator_plugin_reversi.reversi_window.board import square_name

#: How long the computer waits before it moves, so a person sees their own move land first.
PAUSE = 0.4

STRENGTHS = ("easy", "normal", "strong")


def strength_name(strength: str) -> str:
    return {"easy": tr("Easy"), "normal": tr("Normal"), "strong": tr("Strong")}.get(strength, strength)


class ReversiWindow(Window):
    """One game: against the computer (*computer* the side it plays, at *strength*), or two people (*computer*
    None)."""

    def __init__(self, computer: int | None = LIGHT, strength: str = "normal", game: Game | None = None,
                 **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.board.on_play = self.play_at
        #: Bumped by every new game and undo: a computer's move thought for an older position is dropped.
        self.generation = 0
        self.thinking = False
        self.new_game(computer, strength, game)

    def new_game(self, computer: Any = "settings", strength: str | None = None, game: Game | None = None) -> None:
        if computer == "settings":
            from navigator_plugin_reversi import chosen_computer, settings

            computer, strength = chosen_computer(), settings().strength
        self.computer = computer
        self.strength = strength or "normal"
        self.game = game or Game()
        self.board.game = self.game
        self.generation += 1
        self.thinking = False
        self._recorded = False
        if computer is None:
            self.title = tr("Reversi: two players")
        else:
            self.title = tr("Reversi: {strength}").format(strength=strength_name(self.strength))
        self._turn()
        self.board.focus()

    # -- whose move ------------------------------------------------------------------------------

    def _name(self, side: int) -> str:
        if self.computer is None:
            return tr("Dark") if side == DARK else tr("Light")
        return tr("Computer") if side == self.computer else tr("You")

    def _turn(self) -> None:
        """The counts and what happens next said; the computer started on its move."""
        game = self.game
        dark, light = "●", "○"
        self.info.text = f"{dark} {self._name(DARK)} {game.count(DARK)}    {light} {self._name(LIGHT)} {game.count(LIGHT)}"
        self.board.show_moves = game.side != self.computer
        self.board.invalidate()
        if game.over:
            self._end()
            return
        said = []
        if game.passed is not None:
            said.append(tr("{side} cannot move: passes.").format(side=self._name(game.passed)))
        if game.side == self.computer:
            said.append(tr("The computer is thinking..."))
            self.spawn(self._computer_moves(self.generation))
        elif self.computer is None:
            said.append(tr("{side} to move").format(side=self._name(game.side)))
        else:
            if game.last is not None and game.history and game.history[-1].side == self.computer:
                said.append(tr("The computer played {square}.").format(square=square_name(game.last)))
            said.append(tr("Your move"))
        self.said.text = " ".join(said)

    def play_at(self, index: int) -> None:
        """A person's move, if it is a person's turn and the square is a move."""
        game = self.game
        if game.over or self.thinking or game.side == self.computer:
            return
        if game.play(index):
            self._turn()

    async def _computer_moves(self, generation: int) -> None:
        self.thinking = True
        try:
            await asyncio.sleep(PAUSE)
            if generation != self.generation:
                return
            board, side = list(self.game.board), self.game.side
            index = await asyncio.to_thread(ai.choose, board, side, self.strength)
            if generation != self.generation or index is None:
                return
            self.game.play(index)
        finally:
            if generation == self.generation:
                self.thinking = False
        self._turn()

    def undo(self) -> None:
        """A move taken back; against the computer, back to the last time it was your move."""
        game = self.game
        if game.over and not game.history:
            return
        until = None if self.computer is None else (LIGHT if self.computer == DARK else DARK)
        if game.undo(until):
            self.generation += 1
            self.thinking = False
            self._recorded = False
            self._turn()

    # -- the end ---------------------------------------------------------------------------------

    def _end(self) -> None:
        game = self.game
        winner = game.winner
        score = f"{max(game.count(DARK), game.count(LIGHT))}–{min(game.count(DARK), game.count(LIGHT))}"
        if winner is None:
            self.said.text = tr("A draw, {score}.  F2 plays again").format(score=score)
        elif self.computer is None:
            self.said.text = tr("{side} wins, {score}.  F2 plays again").format(side=self._name(winner), score=score)
        elif winner == self.computer:
            self.said.text = tr("The computer wins, {score}.  F2 plays again").format(score=score)
        else:
            self.said.text = tr("You win, {score}!  F2 plays again").format(score=score)
        if self.computer is not None and not self._recorded:
            from navigator_plugin_reversi import record

            self._recorded = True
            record(self.strength, "draws" if winner is None else "losses" if winner == self.computer else "wins")

    async def show_record(self) -> None:
        from navigator.widgets.game.best_scores_dialog import BestScoresDialog

        from navigator_plugin_reversi import records

        kept = records()
        rows = [SimpleNamespace(name=strength_name(s), **kept.get(s, {"wins": 0, "losses": 0, "draws": 0}))
                for s in STRENGTHS]
        columns = (scores.Column("Computer", 14, lambda row: row.name, "left"),
                   scores.Column("Won", 6, lambda row: str(row.wins)),
                   scores.Column("Lost", 6, lambda row: str(row.losses)),
                   scores.Column("Drawn", 6, lambda row: str(row.draws)))
        highlight = STRENGTHS.index(self.strength) if self.computer is not None and self.strength in STRENGTHS else None
        await BestScoresDialog(columns, rows, highlight, title=tr("Record Against the Computer"),
                               help_topic="plugin_reversi/README.md#record").execute(self.application)
        self.board.focus()

    async def setup(self) -> None:
        from navigator_plugin_reversi import settings
        from navigator_plugin_reversi.setup_dialog import ReversiSetupDialog

        shown = settings()
        chosen = await ReversiSetupDialog(opponent=shown.opponent, strength=shown.strength,
                                          you_play=shown.you_play).execute(self.application)
        if chosen is not None:
            for name, value in chosen.items():
                setattr(shown, name, value)
            from navigator.settings import save_or_say

            save_or_say("plugin_reversi", self.application)  # the section's own name: a Section has no save()
            self.new_game()
        self.board.focus()
