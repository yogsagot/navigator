"""Cron for Navigator: scheduled jobs and timers in one window.

A plugin (``plugin.toml``'s entry is :class:`CronPlugin`).  Utilities > *Cron
jobs and timers* lists the user's crontab, ``/etc/crontab`` and
``/etc/cron.d``, and systemd's timers (the system's and the user's), the next
to run first (:mod:`.sources`, :mod:`.crontab`), in a window laid out as
Utilities > Plugins > Services (:mod:`.cron_window`).  The user's crontab is edited in
Navigator's editor and installed with ``crontab`` when it is saved; a timer's
service can be started now and its journal followed.
"""

from __future__ import annotations

import asyncio
import subprocess
from pathlib import Path
from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin

from navigator_plugin_cron.commands import ShowCron


def install_crontab(path: Path) -> str:
    """*path* made the user's crontab (``crontab FILE``); "" once it is, else what cron said."""
    try:
        done = subprocess.run(["crontab", str(path)], capture_output=True, text=True, timeout=15,
                              stdin=subprocess.DEVNULL)
    except FileNotFoundError:
        return tr("The crontab command is not installed")
    except (OSError, subprocess.TimeoutExpired) as error:
        return str(error)
    return "" if done.returncode == 0 else (done.stderr.strip() or done.stdout.strip() or tr("crontab failed"))


async def show(app: Any, command: Any) -> None:
    """The window, or the one already open brought to the front."""
    from navigator_plugin_cron.cron_window import CronWindow

    desktop = app.shell.desktop
    for window in desktop.windows():
        if isinstance(window, CronWindow):
            desktop.activate(window)
            return
    window = desktop.open(CronWindow())
    if not window.zoomed:
        window.toggle_zoom()


class CronPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        self.host.register_command(ShowCron, show)
        self.host.on("file.saved", self._saved)

    async def start(self, app: Any) -> None:
        self.app = app
        self.host.add_menu_item(app.shell.menu.utilities, tr("Cron ~j~obs and timers..."), ShowCron)

    def _saved(self, call: Any) -> None:
        """The user's crontab saved in the editor: installed with ``crontab``, said if cron refuses it."""
        from navigator_plugin_cron.cron_window.cron_window import CronWindow, crontab_file

        path = call.data.get("path")
        if path is None or Path(path) != crontab_file():
            return
        app = getattr(self, "app", None)
        if app is None:
            return

        async def install() -> None:
            problem = await asyncio.to_thread(install_crontab, Path(path))
            if problem:
                await Dialog(title=tr("Cron Jobs and Timers"), prompt=escape_caption(
                    tr("cron did not take the crontab:\n{reason}").format(reason=problem)), buttons="ok").execute(app)
                return
            app.shell.toast(tr("Crontab installed"), title=tr("Cron Jobs and Timers"))
            for window in app.shell.desktop.windows():
                if isinstance(window, CronWindow):
                    window.reload()

        app.shell.spawn(install())
