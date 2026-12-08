"""Sudoku's commands: ≡'s entry, and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlaySudoku(Command):
    """≡ > *Sudoku*: the game's window."""

    title = "Sudoku"


class NewSudoku(Command):
    title = "New puzzle"


class SudokuHint(Command):
    title = "Hint"


class SudokuCheck(Command):
    title = "Check"


class SudokuUndo(Command):
    title = "Undo"


class SudokuRedo(Command):
    title = "Redo"


class SudokuPencil(Command):
    title = "Pencil mode"


class SudokuScores(Command):
    title = "Best times"


class SudokuSetup(Command):
    title = "Setup"
