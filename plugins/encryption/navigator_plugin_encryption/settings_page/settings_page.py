"""Options > Settings > Encryption: the age identity files, read and kept by spaces."""

from __future__ import annotations

from typing import Any

from navigator.widgets.setup.settings_page import SettingsPage


class EncryptionSettingsPage(SettingsPage):
    """``[plugin_encryption] age_identities``, its blanks made single spaces on OK."""

    def accept(self) -> dict[str, Any]:
        values = super().accept()
        values["age_identities"] = " ".join(self.age_identities.value.split())
        return values
