# navml: generated
"""The merged surface of ``navigator_plugin_documents.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.static_text import StaticText
from navigator.widgets.setup.settings_page import SettingsPage

from typing import Any


class DocumentsSettingsPage(SettingsPage, _Component):
    title: str
    heading: StaticText
    masks_heading: StaticText
    rst: CheckBoxes
    rst_masks: InputLine
    pdf: CheckBoxes
    pdf_masks: InputLine
    def __init__(self, **kwargs: _Any) -> None: ...
    def accept(self) -> dict[str, Any]: ...
