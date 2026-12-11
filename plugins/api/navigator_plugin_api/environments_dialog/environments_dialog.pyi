# navml: generated
"""The merged surface of ``navigator_plugin_api.environments_dialog.environments_dialog``."""

from typing import Any as _Any

from navkit.events import Event as _Event

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navigator_plugin_api.entry_pane import EntryPane

from pathlib import Path
from typing import Any
from navkit.i18n import tr
from navkit.reactive import effect
from navigator_plugin_api import collection, secrets
from navigator_plugin_api.bru import Entry
from navigator_plugin_api.environments import Changes, Draft


class EnvironmentsDialog(Dialog, _Component):
    list_caption: Label
    names: ListViewer
    new_button: Button
    rename_button: Button
    delete_button: Button
    vars_caption: Label
    variables: EntryPane
    note: StaticText
    def __init__(self, root: Path, drafts: list[Draft], **kwargs: Any) -> None: ...
    async def on_variables_entries_changed(self, event: _Event) -> bool: ...
    def mounted(self) -> None: ...
    def _list(self, cursor: int | None = ...) -> None: ...
    def current(self) -> Draft | None: ...
    def _keep(self) -> None: ...
    def _show(self, draft: Draft | None) -> None: ...
    def _follow_cursor(self) -> None: ...
    async def _ask_name(self, title: str, seed: str) -> str | None: ...
    async def new_environment(self) -> None: ...
    async def rename_environment(self) -> None: ...
    def remove_environment(self) -> None: ...
    def accept(self) -> Changes: ...
    root: _Any
    drafts: _Any
    removed: list[Draft]
    _shown: Draft | None
