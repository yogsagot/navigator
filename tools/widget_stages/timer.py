"""The timer's picture: the timer stopped before its first tick, so the dialog says what it said at the start."""

from typing import Any


async def stage(app: Any, dialog: Any) -> None:
    """Stop the dialog's timer."""
    dialog.timer.interval = 0
