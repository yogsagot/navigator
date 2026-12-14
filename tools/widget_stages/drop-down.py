"""The drop-down's picture: the owner field's list dropped over the dialog."""

from typing import Any


async def stage(app: Any, dialog: Any) -> None:
    """Drop the field's list, as a click on the line would."""
    dialog.owner.entry.focus()
    dialog.owner.entry.drop()
