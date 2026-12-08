"""What *Setup* opens on and answers: the board's size."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_fifteen.puzzle import SIZES


class FifteenSetupDialog(Dialog):
    """Opens on *size*; answers the size chosen."""

    def __init__(self, size: int = 4, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.sizes.value = self.sizes.sel = SIZES.index(size) if size in SIZES else 1

    def accept(self) -> int:
        return SIZES[self.sizes.value]
