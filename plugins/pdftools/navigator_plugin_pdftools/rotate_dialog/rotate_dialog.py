"""What the rotate box means: ``(pages, degrees clockwise, replace)``."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog

#: The angle buttons' turns, clockwise.
DEGREES = (90, 180, 270)


class RotateDialog(Dialog):
    """Which pages turn, which way, and where the result goes."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.pages.value = "all"
        self.angle.value = 0

    def accept(self) -> tuple[str, int, bool]:
        return self.pages.value, DEGREES[self.angle.value], bool(self.replace.value & 1)
