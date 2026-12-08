"""What Snake's *Setup* opens on and answers: the speed and the walls."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog


class SnakeSetupDialog(Dialog):
    """Opens on *speed* and *walls*; answers ``(speed, walls)``."""

    def __init__(self, speed: int = 5, walls: bool = True, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.speeds.value = self.speeds.sel = max(1, min(9, speed)) - 1
        self.options.value = 1 if walls else 0

    def accept(self) -> tuple[int, bool]:
        return self.speeds.value + 1, bool(self.options.value & 1)
