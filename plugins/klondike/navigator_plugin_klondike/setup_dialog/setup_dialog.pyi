# navml: generated
"""The merged surface of ``navigator_plugin_klondike.setup_dialog.setup_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any


class KlondikeSetupDialog(Dialog, _Component):
    draws: RadioButtons
    def __init__(self, draw: int = ..., **kwargs: Any) -> None: ...
    def accept(self) -> int: ...
