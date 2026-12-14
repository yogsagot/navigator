"""The menu bar's picture: its File menu pulled down, every item enabled (nothing here handles the commands)."""

from typing import Any


async def stage(app: Any, bar: Any) -> None:
    """Pull the first menu down."""
    app.command_enabled = lambda command, *where: True
    bar.open(0, drop=True)
