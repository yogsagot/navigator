# navml: generated
"""The merged surface of ``navigator_plugin_mines.setup_dialog.setup_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any
from navigator_plugin_mines.game import custom


class MinesSetupDialog(Dialog, _Component):
    fields: RadioButtons
    custom_width: Field
    custom_height: Field
    custom_mines: Field
    options: CheckBoxes
    def __init__(self, field: str = ..., width: int = ..., height: int = ..., mines: int = ..., questions: bool = ..., **kwargs: Any) -> None: ...
    def accept(self) -> dict[str, Any]: ...
    _defaults: _Any
