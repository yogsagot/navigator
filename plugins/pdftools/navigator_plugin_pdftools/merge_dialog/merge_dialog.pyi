# navml: generated
"""The merged surface of ``navigator_plugin_pdftools.merge_dialog.merge_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

from pathlib import Path
from typing import Any
from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption


class MergeDialog(Dialog, _Component):
    files: ListViewer
    up_button: Button
    down_button: Button
    target: Field
    def __init__(self, paths: list[Path] | None = ..., target: str = ..., **kwargs: Any) -> None: ...
    def move(self, step: int) -> None: ...
    def file_name(self) -> str: ...
    def valid(self) -> bool: ...
    def accept(self) -> tuple[list[Path], str]: ...
    paths: _Any
