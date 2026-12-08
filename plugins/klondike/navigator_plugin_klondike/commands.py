"""Klondike's commands: ≡'s entry, and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlayKlondike(Command):
    """≡ > *Klondike solitaire*: the game's window."""

    title = "Klondike solitaire"


class NewKlondike(Command):
    title = "New deal"


class KlondikeFinish(Command):
    title = "Play off the rest"


class KlondikeUndo(Command):
    title = "Undo"


class KlondikeRecordShow(Command):
    title = "Record"


class KlondikeSetup(Command):
    title = "Setup"
