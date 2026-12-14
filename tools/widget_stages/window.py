"""The window's picture: opened on the desktop as an application opens one, so it is active and numbered."""

from typing import Any


async def stage(app: Any, window: Any) -> None:
    """Open the window on the desktop it was put on: it comes forward, numbered, with the keyboard."""
    desktop = window.parent
    desktop.remove(window)
    desktop.open(window)
