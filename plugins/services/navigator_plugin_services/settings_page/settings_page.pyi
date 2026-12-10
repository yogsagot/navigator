# navml: generated
"""The merged surface of ``navigator_plugin_services.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.masked_field import MaskedField
from navml.widgets.dialog.static_text import StaticText
from navigator.widgets.setup.settings_page import SettingsPage

from typing import Any
from navkit.i18n import tr
from navigator_plugin_services.settings import ServicesData, settings


class ServicesSettingsPage(SettingsPage, _Component):
    title: str
    services_manager: ChoiceField
    services_refresh: MaskedField
    services_unit: StaticText
    journal_lines: MaskedField
    def __init__(self, **kwargs: Any) -> None: ...
    def accept(self) -> dict[str, Any]: ...
    managers: _Any
