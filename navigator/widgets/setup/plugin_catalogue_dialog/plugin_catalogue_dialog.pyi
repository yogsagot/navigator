# navml: generated
"""The merged surface of ``navigator.widgets.setup.plugin_catalogue_dialog.plugin_catalogue_dialog``."""

from typing import Any as _Any

from navkit.events import Event as _Event

from navml.component import Component as _Component
from navigator.widgets.setup.plugin_catalogue_dialog.catalogue_list import CatalogueList
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.static_text import StaticText

from typing import Any, Callable
from navkit.i18n import tr, tr_n
from navkit.reactive import effect
from navml.widgets.dialog.control import escape_caption
from navigator.widgets.setup.plugin_catalogue_dialog.catalogue_list import AVAILABLE, INSTALLED, STATUS_ORDER, UNAVAILABLE, UPDATE, newest


class PluginCatalogueDialog(Dialog, _Component):
    find_caption: Label
    find: Field
    update_all_button: Button
    category: ChoiceField
    counts: StaticText
    entries: CatalogueList
    about: StaticText
    note: StaticText
    pick: Button
    done: Button
    def __init__(self, index: Any = ..., have: dict[str, str] | None = ..., **kwargs: Any) -> None: ...
    async def on_entries_chosen(self, event: _Event) -> bool: ...
    async def on_entries_sort_chosen(self, event: _Event) -> bool: ...
    @staticmethod
    def caption_width(text: str) -> int: ...
    def mounted(self) -> None: ...
    def _follow(self) -> None: ...
    def _key(self, entry: Any) -> Any: ...
    def _filter(self, words: str) -> None: ...
    async def on_sort_chosen(self, event: Any) -> bool: ...
    @property
    def current(self) -> Any: ...
    def _describe(self) -> None: ...
    def accept(self) -> tuple[str, str, str] | None: ...
    def updates(self) -> list[Any]: ...
    async def install_current(self) -> None: ...
    async def update_all(self) -> None: ...
    def _installed(self, records: list[Any]) -> None: ...
    def _said(self, text: str) -> None: ...
    index: _Any
    have: _Any
    installed: list[Any]
    shown: list[Any]
    _words: str | None
    _category: str | None
    categories: _Any
