"""What the merge box means: the files in the order chosen, and the new file's path."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog


class MergeDialog(Dialog):
    """*paths* to merge, in the order shown; the new file named *target* to begin with."""

    def __init__(self, paths: list[Path] | None = None, target: str = "merged.pdf", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.paths = list(paths or [])
        self.files.items = [path.name for path in self.paths]
        self.target.value = target

    def move(self, step: int) -> None:
        """The file at the cursor one place up (-1) or down (1)."""
        at = self.files.cursor
        to = at + step
        if not 0 <= at < len(self.paths) or not 0 <= to < len(self.paths):
            return
        self.paths[at], self.paths[to] = self.paths[to], self.paths[at]
        self.files.items = [path.name for path in self.paths]
        self.files.cursor = to

    def file_name(self) -> str:
        name = self.target.value.strip()
        if not name or "/" in name or name in (".", ".."):
            raise ValueError(tr("Give the new file a name"))
        return name if name.lower().endswith(".pdf") else name + ".pdf"

    def valid(self) -> bool:
        try:
            self.file_name()
        except ValueError as error:
            if self.application is not None:
                self.spawn(Dialog(title=tr("Error"), prompt=escape_caption(str(error)), buttons="ok")
                           .execute(self.application))
            return False
        return True

    def accept(self) -> tuple[list[Path], str]:
        return list(self.paths), self.file_name()
