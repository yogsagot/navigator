"""Snake's commands: ≡'s entry, and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class PlaySnake(Command):
    """≡ > *Snake*: the game's window."""

    title = "Snake"


class NewSnake(Command):
    title = "New game"


class PauseSnake(Command):
    title = "Pause"


class SnakeScores(Command):
    title = "Best scores"


class SnakeSetup(Command):
    title = "Setup"
