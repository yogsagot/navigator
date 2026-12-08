# navml: generated
"""The merged surface of ``navigator_plugin_photos.transform_dialog.transform_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

from typing import Any
from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navigator_plugin_photos.transform import FORMATS, Plan


class TransformDialog(Dialog, _Component):
    operations: CheckBoxes
    longest: Field
    kind: ChoiceField
    quality: Field
    output_caption: Label
    output: RadioButtons
    suffix: Field
    def __init__(self, plan: Plan | None = ..., **kwargs: Any) -> None: ...
    def build(self) -> Plan: ...
    def valid(self) -> bool: ...
    def accept(self) -> Plan: ...
