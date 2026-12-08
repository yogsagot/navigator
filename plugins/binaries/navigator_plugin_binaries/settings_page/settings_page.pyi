# navml: generated
"""The merged surface of ``navigator_plugin_binaries.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.masked_field import MaskedField
from navigator.widgets.setup.settings_page import SettingsPage


class BinariesSettingsPage(SettingsPage, _Component):
    title: str
    f3_opens: CheckBoxes
    min_string: MaskedField
    max_strings: MaskedField
    def __init__(self, **kwargs: _Any) -> None: ...
