"""The tooltip's picture: Shift+F11's, the second check box's tooltip shown below it, and the whole screen kept so
the box is not cropped away with what lies outside the dialog."""

from typing import Any


async def stage(app: Any, dialog: Any) -> tuple[int, int, int, int]:
    """Move to the second item and show the keyboard's tooltip; keep the whole screen."""
    app.focused.sel = 1
    app.show_focus_tooltip()
    root = app.root
    return (0, 0, root.width, root.height)
