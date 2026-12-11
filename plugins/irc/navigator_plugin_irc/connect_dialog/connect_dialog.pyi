# navml: generated
"""The merged surface of ``navigator_plugin_irc.connect_dialog.connect_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.static_text import StaticText

from typing import Any
from navkit.i18n import tr
from navigator_plugin_irc.networks import Network, Server


class ConnectDialog(Dialog, _Component):
    network: ChoiceField
    or_note: StaticText
    server: Field
    nick: Field
    def __init__(self, networks: list[Network] | None = ..., *, nick: str = ..., **kwargs: Any) -> None: ...
    def accept(self) -> Any: ...
    networks: _Any
