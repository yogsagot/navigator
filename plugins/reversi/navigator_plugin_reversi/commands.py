"""Reversi's commands: ≡'s entry, and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlayReversi(Command):
    """≡ > *Reversi*: the game's window."""

    title = "Reversi"


class NewReversi(Command):
    title = "New game"


class ReversiUndo(Command):
    title = "Undo"


class ReversiRecordShow(Command):
    title = "Results"


class ReversiSetup(Command):
    title = "Setup"
