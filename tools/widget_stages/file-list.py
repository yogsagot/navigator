"""The file list's picture: the keyboard in the *Files* list, so its cursor shows."""

from typing import Any


async def stage(app: Any, dialog: Any) -> None:
    """Give the keyboard to the second list, as Tab would; the dialog put it on the first."""
    from navml.widgets.dialog.file_list import FileList

    lists = [child for child in dialog.children if isinstance(child, FileList)]
    lists[1].focus()
