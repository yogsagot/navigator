# navml: generated
"""The merged surface of ``navigator_plugin_irc.settings_page.settings_page``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.masked_field import MaskedField
from navigator.widgets.setup.settings_page import SettingsPage


class IrcSettingsPage(SettingsPage, _Component):
    title: str
    nick: Field
    realname: Field
    quit_message: Field
    highlights: Field
    timestamp: Field
    scrollback: MaskedField
    switches: CheckBoxes
    download_dir: Field
    dcc_ports: Field
    dcc_address: Field
    def __init__(self, **kwargs: _Any) -> None: ...
