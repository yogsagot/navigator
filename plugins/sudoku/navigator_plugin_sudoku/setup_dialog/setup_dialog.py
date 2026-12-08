"""What Sudoku's *Setup* opens on and answers: the difficulty."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_sudoku.puzzle import DIFFICULTIES


class SudokuSetupDialog(Dialog):
    """Opens on *difficulty*; answers the one chosen."""

    def __init__(self, difficulty: str = "medium", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.levels.value = self.levels.sel = DIFFICULTIES.index(difficulty) if difficulty in DIFFICULTIES else 1

    def accept(self) -> str:
        return DIFFICULTIES[self.levels.value]
