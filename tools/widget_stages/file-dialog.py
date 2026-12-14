"""The file dialog's picture: the keyboard in the *Files* list, and a path the same on every machine.

The example lists a temporary directory, whose name differs from run to run; the info pane is given a fixed one.
"""

from typing import Any


async def stage(app: Any, dialog: Any) -> None:
    """Put the cursor on the third file with the keyboard there, as Tab and Down would, and pin the pane's path."""
    dialog.files.focus()
    dialog.files.cursor = 2
    dialog.info.path = "/home/ann/book/*"
