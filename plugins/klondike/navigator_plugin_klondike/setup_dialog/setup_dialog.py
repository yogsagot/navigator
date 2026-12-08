"""What Klondike's *Setup* opens on and answers: one card drawn at a time, or three."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog


class KlondikeSetupDialog(Dialog):
    """Opens on *draw*; answers 1 or 3."""

    def __init__(self, draw: int = 1, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.draws.value = self.draws.sel = 1 if draw == 3 else 0

    def accept(self) -> int:
        return 3 if self.draws.value == 1 else 1
