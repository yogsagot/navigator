"""The time button's picture: its clock face dropped under the line, the dialog and the face together."""

from typing import Any


async def stage(app: Any, dialog: Any) -> tuple[int, int, int, int]:
    """Drop the picker and keep the rectangle round the dialog and it."""
    from navml.widgets.dialog.time_button import TimeButton

    button = next(child for child in dialog.children if isinstance(child, TimeButton))
    picker = button.open()
    dx, dy = dialog.offset()
    px, py = picker.offset()
    left, top = min(dx + dialog.x, px + picker.x), min(dy + dialog.y, py + picker.y)
    right = max(dx + dialog.x + dialog.width + 2, px + picker.x + picker.width + 2)
    bottom = max(dy + dialog.y + dialog.height + 1, py + picker.y + picker.height + 1)
    return left, top, right - left, bottom - top
