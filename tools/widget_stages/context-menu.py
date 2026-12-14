"""The context menu's picture: the window opened, then its list right-clicked on a row."""

from typing import Any

from navml.widgets.menu.context_menu.context_menu import open_context


async def stage(app: Any, window: Any) -> None:
    """Open the window on its desktop, then the list's menu as a right click on its third row does."""
    app.command_enabled = lambda command, *where: True
    desktop = window.parent
    desktop.remove(window)
    desktop.open(window)
    files = window.first_focus
    files.prepare_context(11, 2)
    open_context(files, files.context_menu(), 11, 2)
