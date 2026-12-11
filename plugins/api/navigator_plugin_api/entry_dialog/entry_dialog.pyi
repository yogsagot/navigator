# navml: generated
"""The merged surface of ``navigator_plugin_api.entry_dialog.entry_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

from typing import Any
from navkit.i18n import tr
from navigator_plugin_api.bru import Entry


class EntryDialog(Dialog, _Component):
    entry_name: Field
    entry_value: Field
    enabled_box: CheckBoxes
    def __init__(self, entry: Entry | None = ..., *, title: str = ..., secret: bool | None = ..., **kwargs: Any) -> None: ...
    @property
    def is_secret(self) -> bool: ...
    def valid(self) -> bool: ...
    def accept(self) -> Entry: ...
