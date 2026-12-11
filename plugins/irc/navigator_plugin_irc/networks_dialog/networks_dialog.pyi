# navml: generated
"""The merged surface of ``navigator_plugin_irc.networks_dialog.networks_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

from typing import Any
from navkit.i18n import tr
from navkit.reactive import effect
from navigator_plugin_irc.networks import Changes, Edited, Network


class NetworksDialog(Dialog, _Component):
    list_caption: Label
    names: ListViewer
    add_button: Button
    edit_button: Button
    remove_button: Button
    summary: StaticText
    def __init__(self, networks: list[Network] | None = ..., *, passwords: dict[str, dict[str, str]] | None = ..., keyring: bool = ..., **kwargs: Any) -> None: ...
    def mounted(self) -> None: ...
    def _list(self, cursor: int | None = ...) -> None: ...
    def current(self) -> Network | None: ...
    def _follow_cursor(self) -> None: ...
    async def _edit(self, network: Network | None) -> None: ...
    async def add_network(self) -> None: ...
    async def edit_network(self) -> None: ...
    def remove_network(self) -> None: ...
    async def choose_in(self) -> None: ...
    def accept(self) -> Changes: ...
    networks: _Any
    passwords: _Any
    keyring: _Any
    removed: list[str]
