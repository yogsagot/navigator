# navml: generated
"""The merged surface of ``navigator_plugin_pdftools.rotate_dialog.rotate_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any


class RotateDialog(Dialog, _Component):
    pages: Field
    angle: RadioButtons
    replace: CheckBoxes
    def __init__(self, **kwargs: Any) -> None: ...
    def accept(self) -> tuple[str, int, bool]: ...
