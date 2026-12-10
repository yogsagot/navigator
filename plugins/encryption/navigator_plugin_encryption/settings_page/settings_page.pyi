# navml: generated
"""The merged surface of ``navigator_plugin_encryption.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.field import Field
from navigator.widgets.setup.settings_page import SettingsPage

from typing import Any


class EncryptionSettingsPage(SettingsPage, _Component):
    title: str
    age_identities: Field
    def __init__(self, **kwargs: _Any) -> None: ...
    def accept(self) -> dict[str, Any]: ...
