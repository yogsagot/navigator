"""What Reversi's *Setup* opens on and answers: the opponent, the computer's strength, your side."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog

OPPONENTS = ("computer", "people")
STRENGTHS = ("easy", "normal", "strong")
SIDES = ("dark", "light")


def _index(options: tuple[str, ...], value: str, default: int) -> int:
    return options.index(value) if value in options else default


class ReversiSetupDialog(Dialog):
    """Opens on the settings given; answers them as ``{name: value}``."""

    def __init__(self, opponent: str = "computer", strength: str = "normal", you_play: str = "dark",
                 **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.opponents.value = self.opponents.sel = _index(OPPONENTS, opponent, 0)
        self.strengths.value = self.strengths.sel = _index(STRENGTHS, strength, 1)
        self.sides.value = self.sides.sel = _index(SIDES, you_play, 0)

    def accept(self) -> dict[str, str]:
        return {"opponent": OPPONENTS[self.opponents.value], "strength": STRENGTHS[self.strengths.value],
                "you_play": SIDES[self.sides.value]}
