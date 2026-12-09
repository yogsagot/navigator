# navml: generated
"""The merged surface of ``navigator.widgets.setup.plugin_report_dialog.plugin_report_dialog``."""

from typing import Any as _Any

from navkit.events import Event as _Event

from navml.component import Component as _Component
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navigator.widgets.shell.error_dialog.trace_list import TraceList

from pathlib import Path
from typing import Any
from navkit.events import Event
from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navigator.lib.highlight import lex_text
from navigator.widgets.shell.error_dialog.error_dialog import TRACEBACK_LEXER, ErrorDialog


class PluginReportDialog(Dialog, _Component):
    summary: StaticText
    trace: TraceList
    logged: StaticText
    copy: Button
    close_button: Button
    _wrap: _Any
    def __init__(self, name: str = ..., reason: str = ..., report: str = ..., log: Path | None = ..., **kwargs: Any) -> None: ...
    def mounted(self) -> None: ...
    async def on_copy_click(self, event: Event) -> bool: ...
    text: _Any
    _lines: _Any
    _spans: _Any
