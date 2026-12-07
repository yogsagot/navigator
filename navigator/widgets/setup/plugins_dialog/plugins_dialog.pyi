# navml: generated
"""The merged surface of ``navigator.widgets.setup.plugins_dialog.plugins_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

import asyncio
from pathlib import Path
from typing import Any, Callable
from navkit.i18n import tr
from navkit.reactive import effect
from navml.widgets.dialog.control import escape_caption
from navigator.lib.plugins.overview import Row


class PluginsDialog(Dialog, _Component):
    toggle_enables: bool
    plugins_caption: Label
    plugins: ListViewer
    about: StaticText
    waiting: StaticText
    toggle: Button
    uninstall: Button
    install: Button
    catalogue: Button
    configure: Button
    restart: Button
    done: Button
    def __init__(self, rows: list[Row] | None = ..., gather: Callable[[], list[Row]] | None = ..., *, settings_path: Path | None = ..., **kwargs: Any) -> None: ...
    def mounted(self) -> None: ...
    @staticmethod
    def row_text(row: Row) -> str: ...
    def _show(self, cursor: int) -> None: ...
    @property
    def current(self) -> Row | None: ...
    def current_page(self) -> str: ...
    def _follow_cursor(self) -> None: ...
    def _describe(self) -> None: ...
    async def _reread(self) -> None: ...
    async def _failed(self, error: BaseException) -> None: ...
    async def toggle_plugin(self) -> None: ...
    async def remove_plugin(self) -> None: ...
    async def install_file(self) -> None: ...
    async def open_catalogue(self) -> None: ...
    async def _installing(self, what: str, work: Callable[[], Any]) -> None: ...
    async def _with_progress(self, caption: str, work: Callable[[], Any]) -> Any: ...
    rows: list[Row]
    _gather: _Any
    settings_path: _Any
