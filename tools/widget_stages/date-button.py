"""The date button's picture: its calendar dropped under the line, the dialog and the calendar together."""

from typing import Any


async def stage(app: Any, dialog: Any) -> tuple[int, int, int, int]:
    """Drop the calendar and keep the rectangle round the dialog and it."""
    from navml.widgets.dialog.date_button import DateButton

    button = next(child for child in dialog.children if isinstance(child, DateButton))
    calendar = button.open()
    dx, dy = dialog.offset()
    cx, cy = calendar.offset()
    left, top = min(dx + dialog.x, cx + calendar.x), min(dy + dialog.y, cy + calendar.y)
    right = max(dx + dialog.x + dialog.width + 2, cx + calendar.x + calendar.width + 2)
    bottom = max(dy + dialog.y + dialog.height + 1, cy + calendar.y + calendar.height + 1)
    return left, top, right - left, bottom - top
