# navml: generated
"""The merged surface of ``navigator_plugin_git.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.masked_field import MaskedField
from navigator.widgets.setup.settings_page import SettingsPage


class GitSettingsPage(SettingsPage, _Component):
    title: str
    log_limit: MaskedField
    show_graph: CheckBoxes
    all_branches: CheckBoxes
    panel_status: CheckBoxes
    def __init__(self, **kwargs: _Any) -> None: ...
