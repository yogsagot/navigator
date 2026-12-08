# navml: generated
"""The merged surface of ``navigator_plugin_snake.setup_dialog.setup_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any


class SnakeSetupDialog(Dialog, _Component):
    speeds: RadioButtons
    options: CheckBoxes
    def __init__(self, speed: int = ..., walls: bool = ..., **kwargs: Any) -> None: ...
    def accept(self) -> tuple[int, bool]: ...
