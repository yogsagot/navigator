# navml: generated
"""The merged surface of ``navigator_plugin_irc.network_dialog.network_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.static_text import StaticText

from typing import Any
from navkit.i18n import tr
from navigator_plugin_irc.networks import KINDS, SASL, Edited, Network, Server


class NetworkDialog(Dialog, _Component):
    network_name: Field
    servers: Field
    nick: Field
    alternates: Field
    user: Field
    realname: Field
    sasl: ChoiceField
    account: Field
    certificate: Field
    server_password: Field
    sasl_password: Field
    nickserv_password: Field
    autojoin: Field
    connect_commands: Field
    switches: CheckBoxes
    keyring_note: StaticText
    def __init__(self, network: Network | None = ..., *, passwords: dict[str, str] | None = ..., keyring: bool = ..., taken: tuple[str, ...] = ..., **kwargs: Any) -> None: ...
    def problem(self) -> str: ...
    def valid(self) -> bool: ...
    def accept(self) -> Edited: ...
    original: _Any
    taken: _Any
