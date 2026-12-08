"""What Mines' *Setup* opens on and answers: the field, a custom one's size, the question marks."""

from __future__ import annotations

from typing import Any

from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_mines.game import custom

#: The radio buttons' order.
FIELDS = ("beginner", "intermediate", "expert", "custom")


def _number(text: str, default: int) -> int:
    try:
        return int(text.strip())
    except ValueError:
        return default


class MinesSetupDialog(Dialog):
    """Opens on the settings given; answers them changed, a custom field made one the window can show."""

    def __init__(self, field: str = "beginner", width: int = 20, height: int = 12, mines: int = 30,
                 questions: bool = True, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.fields.value = self.fields.sel = FIELDS.index(field) if field in FIELDS else 0
        self.custom_width.value, self.custom_height.value, self.custom_mines.value = str(width), str(height), str(mines)
        self.options.value = 1 if questions else 0
        self._defaults = (width, height, mines)

    def accept(self) -> dict[str, Any]:
        width, height, mines = self._defaults
        size = custom(_number(self.custom_width.value, width), _number(self.custom_height.value, height),
                      _number(self.custom_mines.value, mines))
        return {"field": FIELDS[self.fields.value], "width": size.width, "height": size.height, "mines": size.mines,
                "questions": bool(self.options.value & 1)}
