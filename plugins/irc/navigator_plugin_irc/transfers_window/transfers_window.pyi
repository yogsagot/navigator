# navml: generated
"""The merged surface of ``navigator_plugin_irc.transfers_window.transfers_window``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.commands import CloseWindow
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.window import Window
from navigator_plugin_irc.transfer_list import TransferList

from typing import Any
from navkit.events import KeyEvent
from navkit.i18n import tr


class TransfersWindow(Window, _Component):
    entries: TransferList
    status: StaticText
    def __init__(self, **kwargs: Any) -> None: ...
    def mounted(self) -> None: ...
    def unmounting(self) -> None: ...
    async def _tick(self) -> None: ...
    def refresh(self) -> None: ...
    async def on_key(self, event: KeyEvent) -> bool: ...
    _ticker: Any
