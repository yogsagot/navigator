"""Mines' commands: ≡'s entry, and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlayMines(Command):
    """≡ > *Mines*: the game's window."""

    title = "Mines"


class NewMines(Command):
    title = "New game"


class MinesScores(Command):
    title = "Best times"


class MinesSetup(Command):
    title = "Setup"
