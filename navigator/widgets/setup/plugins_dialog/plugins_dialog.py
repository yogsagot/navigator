"""The handlers behind ``plugins_dialog.nml``: the list, and what each button does.

Every button writes at once -- ``[plugins] disabled``, the store, its
``pending.json`` -- on a thread, and the list is read again from the disk
(:func:`navigator.lib.plugins.overview.gather`), so it always shows what the
next start will do.  The box answers None (Close), ``("settings", page)`` --
the focused plugin's page of Options > Settings -- or ``("restart",)``; the
shell does those, the box being gone first.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any, Callable

from navkit.i18n import tr
from navkit.reactive import effect

from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.plugins.overview import Row

#: The name column's width in a row, and the version's.
NAME_WIDTH = 20
VERSION_WIDTH = 9


def state_text(row: Row) -> str:
    """The change waiting for a restart, else the state now."""
    waiting = row.pending
    if waiting == "removed":
        return tr("Removed after a restart")
    if waiting == "off":
        return tr("Off after a restart")
    if waiting == "on":
        return tr("On after a restart")
    if waiting == "version":
        return tr("{version} after a restart").format(version=row.version)
    if row.now == "running":
        return tr("Running")
    if row.now == "failed" or row.next == "failed":
        return tr("Failed")
    if row.now == "incompatible" or row.next == "incompatible":
        return tr("Not for this Navigator")
    return tr("Off")


class PluginsDialog(Dialog):
    """Options > Plugins: *rows* (read on a thread by the caller), and
    *gather*, which reads them again after a change."""

    def __init__(self, rows: list[Row] | None = None, gather: Callable[[], list[Row]] | None = None, *,
                 settings_path: Path | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.rows: list[Row] = list(rows or [])
        self._gather = gather
        self.settings_path = settings_path
        self._show(0)

    def mounted(self) -> None:
        super().mounted()
        effect(self, PluginsDialog._follow_cursor)

    # -- the list ---------------------------------------------------------------------

    @staticmethod
    def row_text(row: Row) -> str:
        """*row*'s line: its name, its version and its state."""
        name = row.name if len(row.name) <= NAME_WIDTH else row.name[:NAME_WIDTH - 1] + "…"
        version = row.version[:VERSION_WIDTH]
        return escape_caption(f"{name:<{NAME_WIDTH}} {version:<{VERSION_WIDTH}} {state_text(row)}")

    def _show(self, cursor: int) -> None:
        self.plugins.items = [self.row_text(row) for row in self.rows] or [tr("No plugins")]
        self.plugins.cursor = max(0, min(cursor, len(self.rows) - 1))
        self.waiting.text = tr("Changes take effect when Navigator restarts.") \
            if any(row.pending for row in self.rows) else ""
        self._describe()

    @property
    def current(self) -> Row | None:
        """The plugin under the cursor, or None when there is none."""
        cursor = self.plugins.cursor
        return self.rows[cursor] if 0 <= cursor < len(self.rows) else None

    def current_page(self) -> str:
        """The settings page of the plugin under the cursor; ``""`` when it has none."""
        row = self.current
        return row.settings_page if row is not None else ""

    def _follow_cursor(self) -> None:
        """The cursor moved: the line under the list and the buttons follow (an effect)."""
        _ = self.plugins.cursor
        self._describe()

    def _describe(self) -> None:
        row = self.current
        self.toggle.disabled = row is None or row.next == "removed"
        self.toggle_enables = row is not None and not row.enabled_next
        self.uninstall.disabled = row is None or not row.removable
        self.configure.disabled = row is None or not row.settings_page or row.now != "running"
        self.restart.disabled = not any(each.pending for each in self.rows)
        self.why.disabled = row is None or not self.failure(row)
        if row is None:
            self.about.text = ""
            return
        # Why it failed comes first: a long description must not push it out of the box.
        lines = []
        failure = self.failure(row)
        if failure:
            lines.append(failure)
        if row.description:
            lines.append(row.description)
        from navigator.lib.plugins.manifest import kind_line

        kind = kind_line(row.category, row.tags)
        if kind:
            lines.append(kind)
        lines.append(row.source)
        self.about.text = escape_caption("\n".join(lines))

    @staticmethod
    def failure(row: Row) -> str:
        """*row*'s failure as said under the list -- *Failed: reason*, or why it is left out -- or ``""``."""
        if row.now == "failed" or row.next == "failed":
            return tr("Failed: {reason}").format(reason=row.error or tr("no reason given"))
        if row.now == "incompatible" or row.next == "incompatible":
            return tr("Not for this Navigator: {reason}").format(reason=row.error or tr("no reason given"))
        return ""

    async def why_failed(self) -> None:
        """*Why...*: the focused plugin's reason, whole, with what errors.log has of it."""
        from navigator.lib.system import errorlog
        from navigator.widgets.setup.plugin_report_dialog import PluginReportDialog

        row = self.current
        if row is None or not self.failure(row):
            return
        report = await asyncio.to_thread(errorlog.last_entry, f"plugin {row.id}: ")
        await PluginReportDialog(row.name, row.error or tr("no reason given"), report,
                                 errorlog.PATH).execute(self.application)
        self.plugins.focus()

    async def _reread(self) -> None:
        if self._gather is None:
            return
        keep = self.current.id if self.current is not None else ""
        self.rows = await asyncio.to_thread(self._gather)
        at = next((index for index, row in enumerate(self.rows) if row.id == keep), 0)
        self._show(at)

    async def _failed(self, error: BaseException) -> None:
        await Dialog(title=tr("Plugins"), prompt=escape_caption(str(error)), buttons="ok").execute(self.application)

    # -- the buttons --------------------------------------------------------------------

    async def toggle_plugin(self) -> None:
        """*Enable*/*Disable*: the plugin under the cursor enabled or disabled in ``[plugins] disabled``, from
        the next start."""
        from navigator.lib.plugins import store
        from navigator.settings import SETTINGS, config_path

        row = self.current
        if row is None:
            return
        path = self.settings_path or SETTINGS.path or config_path()
        try:
            await asyncio.to_thread(store.set_enabled, row.id, not row.enabled_next, path, SETTINGS)
        except OSError as error:
            await self._failed(error)
        await self._reread()
        self.plugins.focus()

    async def remove_plugin(self) -> None:
        """*Remove...*: the plugin under the cursor removed at the next start, after asking -- and whether its
        settings, tables and files go too."""
        from navigator.lib.plugins import store

        row = self.current
        if row is None or not row.removable:
            return
        app = self.application
        name = escape_caption(row.name)
        if await Dialog(title=tr("Plugins"), prompt=tr("Remove {name}?").format(name=name),
                        buttons="yes-no").execute(app) is not True:
            return
        purge = await Dialog(title=tr("Plugins"),
                             prompt=tr("Also remove its settings, tables and files?"),
                             buttons="yes-no").execute(app) is True
        try:
            await asyncio.to_thread(store.mark_removal, row.id, purge=purge)
        except (store.StoreError, OSError) as error:
            await self._failed(error)
        await self._reread()
        self.plugins.focus()

    async def install_file(self) -> None:
        """*Install...*: a wheel, zip or https:// address asked for and, once the warning is answered Yes,
        installed for the next start."""
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        app = self.application
        source = await EditLineDialog("", history="plugin_install", title=tr("Install plugin"),
                                      caption=tr("~W~heel, zip or https:// address")).execute(app)
        if not source or not source.strip():
            return
        source = source.strip()
        if "://" not in source:
            source = str(Path(source).expanduser())
        prompt = tr("{source} comes from no plugin index, and a plugin runs with your rights. Install it?")
        if await Dialog(title=tr("Install plugin"), prompt=prompt.format(source=escape_caption(source)),
                        buttons="yes-no").execute(app) is not True:
            return
        from navigator.lib.plugins import cli

        await self._installing(source, lambda: cli.install_from(source))

    async def open_catalogue(self) -> None:
        """*Catalogue...*: the plugin index read, and the plugin chosen from it installed for the next start.
        """
        from navigator.lib.plugins import index, store
        from navigator.widgets.setup.plugin_catalogue_dialog import PluginCatalogueDialog

        app = self.application
        try:
            found = await self._with_progress(tr("Reading the plugin index"), index.fetch)
        except (index.IndexError_, OSError) as error:
            await self._failed(error)
            return
        have = {each.id: each.version for each in await asyncio.to_thread(store.installed)}
        answer = await PluginCatalogueDialog(found, have).execute(app)
        if answer is None:
            return
        _, plugin_id, version = answer
        await self._installing(plugin_id, lambda: index.install(found, plugin_id, version))

    async def _installing(self, what: str, work: Callable[[], Any]) -> None:
        from navigator.lib.plugins import index, store

        try:
            outcome = await self._with_progress(tr("Installing {name}").format(name=escape_caption(what)), work)
        except (store.StoreError, index.IndexError_, OSError) as error:
            await self._failed(error)
            return
        await self._reread()
        record = outcome.record
        at = next((number for number, row in enumerate(self.rows) if row.id == record.id), None)
        if at is not None:
            self._show(at)
        self.plugins.focus()

    async def _with_progress(self, caption: str, work: Callable[[], Any]) -> Any:
        """*work* on a thread, a box saying *caption* while it takes long."""
        from navigator.lib.system.job import Job
        from navigator.lib.system.progress import run_with_progress
        from navigator.widgets.editor.loading import progress_box

        job = Job()
        job.position = job.total = 0
        # The box's Cancel only hides it: the work (a download, a git command) has no stop to check.
        job.cancellable = False
        return await run_with_progress(self.application, work, job, lambda: progress_box(job, caption))


__all__ = ["PluginsDialog", "state_text"]
