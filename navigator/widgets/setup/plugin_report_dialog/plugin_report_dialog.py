"""The handlers behind ``plugin_report_dialog.nml``: the reason and the logged report, folded as the
unexpected-failure box folds a traceback."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navkit.events import Event
from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.highlight import lex_text
from navigator.widgets.shell.error_dialog.error_dialog import TRACEBACK_LEXER, ErrorDialog


class PluginReportDialog(Dialog):
    """*reason* (the loader's line) and *report* (``errors.log``'s entry, ``""`` for none) for plugin *name*;
    *log*, the log's path, None when there is no log this session."""

    def __init__(self, name: str = "", reason: str = "", report: str = "", log: Path | None = None,
                 **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.title = tr("Why {name} failed").format(name=name) if name else tr("Why the plugin failed")
        self.summary.text = escape_caption(reason)
        #: What *Copy* puts on the clipboard: the reason, and the report under it.
        self.text = reason + ("\n\n" + report if report else "")
        shown = report or reason
        self._lines = [line.expandtabs(4) for line in shown.splitlines()] or [""]
        self._spans = lex_text(TRACEBACK_LEXER, self._lines) if report else [[] for _ in self._lines]
        self.trace.spans = self._spans
        self.trace.items = list(self._lines)
        self.trace.cursor = max(0, len(self.trace.items) - 1)
        if report and log is not None:
            self.logged.text = escape_caption(tr("From {path}").format(path=log))
        elif log is not None:
            self.logged.text = escape_caption(tr("Nothing about it in {path}: the reason above is all there is")
                                              .format(path=log))
        else:
            self.logged.text = tr("Not logged to a file this session")

    def mounted(self) -> None:
        from navkit.reactive import effect

        super().mounted()
        effect(self, PluginReportDialog._wrap)

    #: The traceback folded to the list's width, as the unexpected-failure box does it (the same fields).
    _wrap = ErrorDialog._wrap

    async def on_copy_click(self, event: Event) -> bool:
        """*Copy*: the reason and the report put on the clipboard, the button then saying so."""
        app = self.application
        if app is not None:
            app.copy_to_clipboard(self.text)
            self.copy.text = tr("Copied")
        return True
