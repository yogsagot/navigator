# navml: generated
"""The merged surface of ``navigator_plugin_share.share_window.share_window``."""

from typing import Any as _Any

from navkit.events import Event as _Event

from navml.component import Component as _Component
from navigator_plugin_share.commands import CopyShareUrl, StopShare
from navml.commands import CloseWindow
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer
from navml.widgets.window import Window

import asyncio
from typing import Any
from navkit.i18n import tr, tr_n
from navigator_plugin_share import qr


class ShareWindow(Window, _Component):
    qr: StaticText
    url: StaticText
    copy_button: Button
    stop_button: Button
    ticker: Timer
    def __init__(self, share: Any = ..., what: str = ..., **kwargs: Any) -> None: ...
    async def on_copy_button_click(self, event: _Event) -> bool: ...
    async def on_stop_button_click(self, event: _Event) -> bool: ...
    async def on_copy_share_url(self, event: _Any) -> bool: ...
    async def on_stop_share(self, event: _Any) -> bool: ...
    def refresh(self) -> None: ...
    def copy_url(self) -> None: ...
    def close(self) -> None: ...
    share: _Any
    what: _Any
    summary: _Any
