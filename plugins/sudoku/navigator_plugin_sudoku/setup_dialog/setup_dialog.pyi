# navml: generated
"""The merged surface of ``navigator_plugin_sudoku.setup_dialog.setup_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any
from navigator_plugin_sudoku.puzzle import DIFFICULTIES


class SudokuSetupDialog(Dialog, _Component):
    levels: RadioButtons
    def __init__(self, difficulty: str = ..., **kwargs: Any) -> None: ...
    def accept(self) -> str: ...
