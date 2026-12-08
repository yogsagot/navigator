# navml: generated
"""The merged surface of ``navigator_plugin_fifteen.setup_dialog.setup_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any
from navigator_plugin_fifteen.puzzle import SIZES


class FifteenSetupDialog(Dialog, _Component):
    sizes: RadioButtons
    def __init__(self, size: int = ..., **kwargs: Any) -> None: ...
    def accept(self) -> int: ...
