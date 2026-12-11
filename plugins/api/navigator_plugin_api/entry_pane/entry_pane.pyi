# navml: generated
"""The merged surface of ``navigator_plugin_api.entry_pane.entry_pane``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.list_viewer import ListViewer

from dataclasses import dataclass, replace
from typing import Any
from navkit.events import Event, KeyEvent
from navkit.i18n import tr
from navigator_plugin_api.bru import Entry


class EntriesChanged(Event): ...


class EntryPane(TabPage, _Component):
    lines: ListViewer
    add_button: Button
    edit_button: Button
    delete_button: Button
    toggle_button: Button
    emits: _Any
    def __init__(self, **kwargs: Any) -> None: ...
    @property
    def entries(self) -> list[Entry]: ...
    @entries.setter
    def entries(self, entries: list[Entry]) -> None: ...
    def _show(self) -> None: ...
    def _changed(self, entries: list[Entry], cursor: int | None = ...) -> None: ...
    @property
    def current(self) -> int | None: ...
    async def add_entry(self) -> None: ...
    async def edit_entry(self) -> None: ...
    def _mark_secret(self, key: str, box: Any) -> None: ...
    def delete_entry(self) -> None: ...
    def toggle_entry(self) -> None: ...
    async def on_key(self, event: KeyEvent) -> bool: ...
    _entries: list[Entry]
    noun: _Any
    secrets: set[str] | None
