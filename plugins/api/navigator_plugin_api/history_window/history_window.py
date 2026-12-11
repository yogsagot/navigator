"""What the history window does: the entries listed and filtered, opened, shown, deleted.

The entries are read from the database on the loop (rows are small, and the
list is cut at :data:`SHOWN`); what a filter keeps is matched in the method,
the status, the name and the URL.
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n
from navkit.reactive import effect
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window import Window

from navigator.lib.viewer import MemorySource
from navigator_plugin_api import history
from navigator_plugin_api.history_entry import HistoryEntry

#: How many entries are listed at most.
SHOWN = 2000


def line_of(entry: HistoryEntry) -> str:
    """An entry as its line: ``12-11 10:34:05  GET     200   123 ms  https://...``."""
    when = time.strftime("%m-%d %H:%M:%S", time.localtime(entry.sent))
    status = str(entry.status) if entry.status else "---"
    return f"{when}  {entry.method:<7} {status:>3}  {entry.elapsed * 1000:>6.0f} ms  {entry.url}"


class HistoryWindow(Window):
    """What was sent, newest first (see the markup)."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.all: list[HistoryEntry] = []
        self.shown: list[HistoryEntry] = []
        self.first_focus = self.entries
        self.reload()

    def mounted(self) -> None:
        super().mounted()
        effect(self, HistoryWindow._follow_filter)

    def reload(self) -> None:
        """The entries read again."""
        self.all = history.entries(SHOWN)
        self._filter(self.filter.value)

    def _follow_filter(self) -> None:
        self._filter(self.filter.value)

    def _filter(self, text: str) -> None:
        needle = text.strip().casefold()
        self.shown = [entry for entry in self.all
                      if not needle or needle in f"{entry.method} {entry.status} {entry.name} {entry.url}".casefold()]
        self.entries.items = [line_of(entry) for entry in self.shown]
        self.status.text = tr_n("{n} request", "{n} requests", len(self.shown))

    def current(self) -> HistoryEntry | None:
        """The entry under the cursor."""
        index = self.entries.cursor
        return self.shown[index] if 0 <= index < len(self.shown) else None

    async def open_entry(self) -> None:
        """Enter: the request as it was sent, unsaved, with its answer."""
        from navigator_plugin_api.windows import open_history_entry

        entry = self.current()
        desktop = getattr(getattr(self.application, "shell", None), "desktop", None)
        if entry is not None and desktop is not None:
            await open_history_entry(desktop, entry)

    def view_response(self) -> None:
        """F3: the answer in a viewer window."""
        from navigator.widgets.viewer.file_window.file_window import FileWindow
        from navigator_plugin_api.responses import response_name

        entry = self.current()
        desktop = getattr(getattr(self.application, "shell", None), "desktop", None)
        response = history.response_of(entry) if entry is not None else None
        if response is None or desktop is None:
            if entry is not None:
                self.status.text = tr("No answer: {why}").format(why=entry.reason)
            return
        name = response_name(response)
        desktop.open(FileWindow(Path(name), source=MemorySource(response.body, name)))

    def delete_entry(self) -> None:
        """Del: the entry under the cursor deleted."""
        entry = self.current()
        if entry is None:
            return
        entry.delete()
        cursor = self.entries.cursor
        self.reload()
        self.entries.cursor = min(cursor, max(0, len(self.shown) - 1))

    async def clear(self) -> None:
        """*Clear*: every entry deleted, once asked."""
        app = self.application
        if app is None or not self.all:
            return
        answer = await Dialog(title=tr("API history"), prompt=tr("Delete every request kept in the history?"),
                              buttons="yes-no").execute(app)
        if answer is True:  # Yes; No is False
            history.clear()
            self.reload()
