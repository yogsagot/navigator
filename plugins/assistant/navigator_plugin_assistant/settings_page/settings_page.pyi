# navml: generated
"""The merged surface of ``navigator_plugin_assistant.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_field import MaskedField
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.dialog.static_text import StaticText
from navigator.widgets.setup.settings_page import SettingsPage

import asyncio
from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog
from navigator_plugin_assistant import keys


class AssistantSettingsPage(SettingsPage, _Component):
    title: str
    model: RadioButtons
    effort: RadioButtons
    max_file_kib: MaskedField
    confirm: CheckBoxes
    key_button: Button
    key_place: StaticText
    def __init__(self, **kwargs: _Any) -> None: ...
    def mounted(self) -> None: ...
    async def _say_where(self) -> None: ...
    async def set_key(self) -> None: ...
