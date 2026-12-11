# navml: generated
"""The merged surface of ``navigator_plugin_lsp.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navigator.widgets.setup.settings_page import SettingsPage


class LspSettingsPage(SettingsPage, _Component):
    title: str
    enabled: CheckBoxes
    def __init__(self, **kwargs: _Any) -> None: ...
