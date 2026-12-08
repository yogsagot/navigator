"""The fifteen puzzle's commands: ≡'s entry, and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlayFifteen(Command):
    """≡ > *Fifteen puzzle*: the game's window."""

    title = "Fifteen puzzle"


class NewFifteen(Command):
    title = "New game"


class FifteenScores(Command):
    title = "Best scores"


class FifteenSetup(Command):
    title = "Setup"
