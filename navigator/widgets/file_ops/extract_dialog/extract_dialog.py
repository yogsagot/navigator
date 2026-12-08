"""The handlers behind ``extract_dialog.nml``: what it opens on, and what OK means.

``TArcDrive.CopyFiles``' part around ``ExecResource(dlgExtract)``: the line
opens on the other panel's directory (``cmPushFirstName``), *Extract with
path names* ticked (``DT.W := 1``).  An empty line is the archive's own
directory, as DN took an empty ``ExtrDir``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navkit.events import Event

from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.drives import Location

#: The boxes' bits.
WITH_PATHS, TEST_ONLY = 1, 2


class ExtractDialog(Dialog):
    """*Extract files*: where to, and how."""

    def __init__(self, here: Path | Location | None = None, other: str | None = None,
                 hidden: bool = True, test_only: bool = False, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._here = here if here is not None else Path.cwd()
        self._hidden = hidden
        if other:
            line = other.rstrip("/") + "/"
            HISTORY.add("copy", line)
            self.target.value = line
        self.target.entry.select_all()
        self.options.value = WITH_PATHS | (TEST_ONLY if test_only else 0)

    def accept(self) -> dict[str, Any]:
        """``{"target": text, "paths": bool, "test": bool}``."""
        return {
            "target": self.target.value.strip(),
            "paths": bool(self.options.value & WITH_PATHS),
            "test": bool(self.options.value & TEST_ONLY),
        }

    async def on_pick_click(self, event: Event) -> bool:
        """OK: remember the lines in their histories and close the box with :meth:`accept`'s answer."""
        self.record_history()
        self.close(self.accept())
        return True

    async def choose_target(self) -> None:
        """*Tree*: choose the target directory in *Choose Directory*
        (:func:`~navigator.widgets.file_ops.copy_dialog.copy_dialog.choose_target_line`)."""
        from navigator.widgets.file_ops.copy_dialog.copy_dialog import choose_target_line

        await choose_target_line(self, self._here, self._hidden)
