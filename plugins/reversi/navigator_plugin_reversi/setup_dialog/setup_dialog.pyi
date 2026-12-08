# navml: generated
"""The merged surface of ``navigator_plugin_reversi.setup_dialog.setup_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any


class ReversiSetupDialog(Dialog, _Component):
    opponents: RadioButtons
    strengths: RadioButtons
    sides: RadioButtons
    def __init__(self, opponent: str = ..., strength: str = ..., you_play: str = ..., **kwargs: Any) -> None: ...
    def accept(self) -> dict[str, str]: ...
