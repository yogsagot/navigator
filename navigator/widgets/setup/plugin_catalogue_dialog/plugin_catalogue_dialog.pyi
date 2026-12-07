# navml: generated
"""The merged surface of ``navigator.widgets.setup.plugin_catalogue_dialog.plugin_catalogue_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

from typing import Any
from navkit.i18n import tr
from navkit.reactive import effect
from navml.widgets.dialog.control import escape_caption


class PluginCatalogueDialog(Dialog, _Component):
    find_caption: Label
    find: Field
    entries: ListViewer
    about: StaticText
    note: StaticText
    pick: Button
    done: Button
    def __init__(self, index: Any = ..., have: dict[str, str] | None = ..., **kwargs: Any) -> None: ...
    def mounted(self) -> None: ...
    def _follow(self) -> None: ...
    def _newest(self, entry: Any) -> str: ...
    def row_text(self, entry: Any) -> str: ...
    def _filter(self, words: str) -> None: ...
    @property
    def current(self) -> Any: ...
    def _describe(self) -> None: ...
    def accept(self) -> tuple[str, str, str] | None: ...
    index: _Any
    have: _Any
    shown: list[Any]
    _words: str | None
