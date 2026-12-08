"""Sudoku for Navigator: puzzles made fresh at three difficulties, in a window off the ≡ menu.

A plugin (``plugin.toml``'s entry is :class:`SudokuPlugin`).  The puzzles and
their grading are :mod:`.puzzle`; a game -- entries, notes, undo, hints -- is
:mod:`.game`; the window, :mod:`.sudoku_window`.  A puzzle left unfinished is
kept in its table (:mod:`.saved_game`) and comes back with the window; the
best times, per difficulty, are kept (:mod:`.sudoku_score`) by Navigator's
``scores.Board``.
"""

from __future__ import annotations

from typing import Any, cast

from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_sudoku.commands import PlaySudoku
from navigator_plugin_sudoku.saved_game import SavedGame
from navigator_plugin_sudoku.sudoku_score import SudokuScore


class SudokuData(Section):
    """``[plugin_sudoku]`` in ``navigator.ini``: what *Setup* sets."""

    name = "plugin_sudoku"
    title = "Sudoku"

    difficulty: str = Setting("medium", doc="The puzzles made: easy, medium or hard")


def settings() -> SudokuData:
    return cast(SudokuData, getattr(SETTINGS, SudokuData.name))


def keep(game: Any) -> None:
    """*game* kept for the next time, in place of any kept before; a solved one (or none) forgotten."""
    SavedGame.query().delete()
    if game is not None and not game.solved:
        SavedGame.create(**game.state())


def kept() -> Any:
    """The game kept, or None."""
    from navigator_plugin_sudoku.game import Game

    row = SavedGame.query().first()
    if row is None:
        return None
    return Game.from_state({name: getattr(row, name) for name in
                            ("givens", "solution", "values", "notes", "difficulty", "seconds", "hints")})


class SudokuPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (SudokuData,)
    models = (SudokuScore, SavedGame)

    def register(self) -> None:
        from navigator_plugin_sudoku.sudoku_window import SudokuWindow

        self.host.register_command(PlaySudoku, self.play)
        self.host.register_key_table(tr("Sudoku"), SudokuWindow, "game")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.system, tr("Su~d~oku"), PlaySudoku)

    async def stop(self, app: Any) -> None:
        """A puzzle still open kept, as closing its window would."""
        from navigator_plugin_sudoku.sudoku_window import SudokuWindow

        for window in app.shell.desktop.windows():
            if isinstance(window, SudokuWindow):
                keep(window.game)

    async def play(self, app: Any, command: Any) -> None:
        from navigator_plugin_sudoku.sudoku_window import SudokuWindow

        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, SudokuWindow):
                desktop.activate(window)
                return
        desktop.open(SudokuWindow(kept()))
