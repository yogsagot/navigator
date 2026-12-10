# navml: generated
"""The merged surface of ``navigator_plugin_processes.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.masked_field import MaskedField
from navml.widgets.dialog.static_text import StaticText
from navigator.widgets.setup.settings_page import SettingsPage


class ProcessesSettingsPage(SettingsPage, _Component):
    title: str
    processes_refresh: MaskedField
    processes_unit: StaticText
    monitor_refresh: MaskedField
    monitor_unit: StaticText
    def __init__(self, **kwargs: _Any) -> None: ...
