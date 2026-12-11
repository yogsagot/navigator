# navml: generated
"""The merged surface of ``navigator_plugin_api.history_window.history_window``."""

from typing import Any as _Any

from navkit.events import Event as _Event

from navml.component import Component as _Component
from navml.commands import CloseWindow
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window
from navigator_plugin_api.commands import ClearHistory, DeleteHistoryEntry, OpenHistoryEntry, ViewHistoryResponse

import time
from pathlib import Path
from typing import Any
from navkit.i18n import tr, tr_n
from navkit.reactive import effect
from navml.widgets.dialog.dialog import Dialog
from navigator.lib.viewer import MemorySource
from navigator_plugin_api import history
from navigator_plugin_api.history_entry import HistoryEntry


class HistoryWindow(Window, _Component):
    filter: Field
    entries: ListViewer
    status: StaticText
    clear_button: Button
    close_button: Button
    history_menu: SubMenu
    def __init__(self, **kwargs: Any) -> None: ...
    async def on_clear_button_click(self, event: _Event) -> bool: ...
    async def on_open_history_entry(self, event: _Any) -> bool: ...
    async def on_view_history_response(self, event: _Any) -> bool: ...
    async def on_delete_history_entry(self, event: _Any) -> bool: ...
    async def on_clear_history(self, event: _Any) -> bool: ...
    def mounted(self) -> None: ...
    def reload(self) -> None: ...
    def _follow_filter(self) -> None: ...
    def _filter(self, text: str) -> None: ...
    def current(self) -> HistoryEntry | None: ...
    async def open_entry(self) -> None: ...
    def view_response(self) -> None: ...
    def delete_entry(self) -> None: ...
    async def clear(self) -> None: ...
    all: list[HistoryEntry]
    shown: list[HistoryEntry]
