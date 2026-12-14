"""The spinner's picture: stood still on one frame, so the picture is the same at every run."""

from typing import Any


async def stage(app: Any, dialog: Any) -> None:
    """Stop the spinner on its second frame."""
    from navml.widgets.spinner import Spinner

    for child in dialog.children:
        if isinstance(child, Spinner):
            child.interval = 0
            child.frame = 1
