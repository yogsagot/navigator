"""Options > Settings > Documents: the masks tidied on OK, as *Viewer file types* tidies its own."""

from __future__ import annotations

from typing import Any

from navigator.widgets.setup.settings_page import SettingsPage


class DocumentsSettingsPage(SettingsPage):
    """reStructuredText's and PDF's switches and masks; each control says what it edits (``key:``)."""

    def accept(self) -> dict[str, Any]:
        values = super().accept()
        for name in ("rst_masks", "pdf_masks"):
            values[name] = ";".join(part.strip() for part in values[name].split(";") if part.strip())
        return values
