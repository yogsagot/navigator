"""The handlers behind ``cron_window.nml``.

The rows are read on a thread (:func:`navigator_plugin_cron.sources.gather`)
when the window opens, on Ctrl+R and after the user's crontab is written.

* **F4** opens the crontab a job is in: the user's own is written to a
  private file first (``crontab -l``), and saving it there runs ``crontab
  FILE`` -- what cron says of a bad line is shown, the editor left open to fix
  it; a system file opens as it is (the editor's own *As root* saves it); a
  timer is a systemd unit, edited in Utilities > Plugins > Services.
* **Ins** adds a job: the user's crontab, with a line saying how one is written.
* **F3** follows a timer's service's journal in the viewer (:mod:`navigator_plugin_cron.timers`).
* **F5** starts a timer's service now; a cron job's command is put on the
  command line, to read and run.
"""

from __future__ import annotations

import asyncio
import os
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n
from navml.background import Background, Outcome
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import ChosenEvent
from navml.widgets.window import Window

from navigator_plugin_cron import sources

_READER = Background("plugin-cron", workers=1)

#: What *New* adds to the user's crontab: how a line is written.
TEMPLATE = "# minute hour day-of-month month day-of-week command  (e.g.: 30 2 * * 1 /path/to/script)\n"


def crontab_file() -> Path:
    """The private file the user's crontab is edited in."""
    from navigator.lib.system.tempdir import private_dir

    return private_dir() / f"crontab-{os.getuid()}.txt"


class CronWindow(Window):
    """Every scheduled job and timer, in a window."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._reads = 0

    def mounted(self) -> None:
        super().mounted()
        self.reload()

    def reload(self) -> None:
        self._reads += 1
        read = self._reads
        self.status.text = tr("Reading...")
        _READER.run(self, sources.gather, done=lambda outcome: self._read(read, outcome))

    def _read(self, read: int, outcome: Outcome) -> None:
        if read != self._reads:
            return
        try:
            rows = outcome.result()
        except OSError as error:
            self.status.text = escape_caption(str(error))
            return
        chosen = self.selected
        self.jobs.items = rows
        if chosen is not None:
            for index, row in enumerate(rows):
                if (row.source, row.line, row.command) == (chosen.source, chosen.line, chosen.command):
                    self.jobs.cursor = index
                    break
        timers = sum(1 for row in rows if row.is_timer)
        self.status.text = tr_n("{n} cron job", "{n} cron jobs", len(rows) - timers) + ", " + \
            tr_n("{n} timer", "{n} timers", timers)

    @staticmethod
    def caption_width(text: str) -> int:
        """How many cells *text* takes drawn as a caption, its ``~`` marks gone (a button's width)."""
        from navkit.bidi import display_width
        from navkit.text import caption_runs

        return sum(display_width(run) for run, _ in caption_runs(text))

    @property
    def selected(self) -> Any:
        items = self.jobs.items
        at = self.jobs.cursor
        return items[at] if 0 <= at < len(items) else None

    async def on_chosen(self, event: ChosenEvent) -> bool:
        """Enter on a row: *Edit*, as the default button is."""
        self.spawn(self.edit())
        return True

    async def _say(self, text: str) -> None:
        await Dialog(title=tr("Cron Jobs and Timers"), prompt=escape_caption(text), buttons="ok").execute(
            self.application)

    # -- editing ----------------------------------------------------------------------------

    async def _open_user_crontab(self, extra: str = "") -> None:
        from navigator.lib.config.file_history import open_editor

        path = crontab_file()
        text = await asyncio.to_thread(sources.user_crontab)

        def write() -> None:
            path.write_text(text + (("" if not text or text.endswith("\n") else "\n") + extra if extra else ""))

        await asyncio.to_thread(write)
        await open_editor(self.parent, path)

    async def edit(self) -> None:
        from navigator.lib.config.file_history import open_editor

        row = self.selected
        if row is None or row.kind == "crontab":
            await self._open_user_crontab()
        elif row.is_timer:
            await self._say(tr("{unit} is a systemd unit: edit it in Utilities > Plugins > Services (F4)").format(unit=row.source))
        else:
            await open_editor(self.parent, Path(row.source))

    async def new_job(self) -> None:
        await self._open_user_crontab(TEMPLATE)

    # -- timers -------------------------------------------------------------------------------

    def _unit(self, row: Any) -> Any:
        from navigator_plugin_cron.timers import Unit

        return Unit(row.command or row.source, user=row.user_unit)

    async def log(self) -> None:
        from navigator_plugin_cron.timers import open_journal

        row = self.selected
        if row is None:
            return
        if not row.is_timer:
            await self._say(tr("cron writes what its jobs do to the system log, or mails it to their user"))
            return
        await open_journal(self, self._unit(row))

    async def run_now(self) -> None:
        from navigator_plugin_cron import timers

        row = self.selected
        if row is None:
            return
        if not row.is_timer:
            shell = getattr(self.application, "shell", None)
            if shell is not None:
                shell.command_line.set_text(row.command)
                shell.toast(tr("On the command line: read it, then press Enter"), title=tr("Run now"))
            return
        unit = self._unit(row)
        try:
            await asyncio.to_thread(timers.start, unit)
        except OSError as error:
            await self._say(tr("{unit} could not be started: {reason}").format(
                unit=unit.name, reason=error.strerror or error))
            return
        app = self.application
        if app is not None:
            app.shell.toast(tr("{unit} started").format(unit=unit.name), title=tr("Run now"))
        self.reload()
