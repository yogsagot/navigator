"""The history list's picture: its list dropped over the line, inside the dialog."""

from typing import Any


async def stage(app: Any, dialog: Any) -> None:
    """Drop the list, as Down in the line would; it is clipped to the dialog, so the crop stays the dialog's."""
    from navml.widgets.dialog.history import History

    button = next(child for child in dialog.children if isinstance(child, History))
    button.open()
