"""Snapshots for Navigator: earlier versions of a directory, from the file
system's own snapshots.

A plugin (``plugin.toml``'s entry is :class:`SnapshotsPlugin`).  Btrfs's
snapper and Timeshift snapshots, ZFS's and a NetApp's ``.snapshot`` are
found from the mounts (:mod:`.discover`), on a thread:

* Disk > *Previous versions...*: a box of the snapshots holding the active
  panel's directory, newest first; the one chosen opens in the active panel
  and the directory as it is now in the other, so F5 restores what is wanted;
* Disk > *Compare with snapshot...*: the same, then Navigator's
  *Synchronize* window of what differs, down both trees;
* *Versions of this file* (a file's right-click menu): every snapshot's copy
  of the file under the cursor, as a listing.

Read-only: the snapshots are only read, and restoring is an ordinary copy.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin

from navigator_plugin_snapshots import discover
from navigator_plugin_snapshots.commands import CompareWithSnapshot, FileVersions, PreviousVersions


def _panels(app: Any) -> tuple[Any, Any, Any]:
    manager = getattr(app.shell, "active_manager", None)
    if manager is None:
        return None, None, None
    return manager, manager.active_panel, manager.passive_panel


def refusal(app: Any, command: Any) -> str:
    manager, panel, _other = _panels(app)
    if panel is None or not panel.location.is_local or panel.found is not None:
        return tr("Snapshots are found for a directory on this computer's disk")
    if isinstance(command, FileVersions):
        entry = panel.selected
        if entry is None or entry.name == "..":
            return tr("No file is under the cursor")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def _found(app: Any, directory: Path) -> discover.Found | None:
    from navigator.lib.system.progress import run_with_progress
    from navigator.widgets.editor.loading import FileJob, progress_box

    job = FileJob()
    job.position = job.total = 0
    job.cancellable = False
    try:
        return await run_with_progress(app, lambda: discover.find(directory), job,
                                       lambda: progress_box(job, tr("Looking for snapshots")))
    except OSError as error:
        await Dialog(title=tr("Previous versions"), prompt=escape_caption(str(error)), buttons="ok").execute(app)
        return None


async def _say_none(app: Any, found: discover.Found) -> None:
    if found.refused:
        prompt = tr("There are snapshots, but only root may read them:\n{places}").format(
            places="\n".join(found.refused))
    else:
        prompt = tr("No snapshot holds this directory")
    await Dialog(title=tr("Previous versions"), prompt=escape_caption(prompt), buttons="ok").execute(app)


async def choose(app: Any, panel: Any, title: str) -> Any:
    """A snapshot of the panel's directory, chosen from a box (newest first);
    ``"live"`` for the directory as it is now (offered inside a snapshot); None."""
    from navml.widgets.menu.popup_menu import PopupMenu
    from navml.widgets.menu.sub_menu import SubMenu

    directory = Path(panel.path)
    live = discover.live_path(directory)
    found = await _found(app, live or directory)
    if found is None:
        return None
    if not found.snapshots and live is None:
        await _say_none(app, found)
        return None
    menu = SubMenu()
    chosen_of: dict[int, Any] = {}
    if live is not None:
        chosen_of[id(menu.add_item(tr("~C~urrent version") + f"  {escape_caption(str(live))}"))] = "live"
        if found.snapshots:
            menu.add_line()
    for snapshot in found.snapshots:
        caption = escape_caption(snapshot.label())
        if snapshot.exists is False:
            caption += "  " + tr("(not there then)")
        chosen_of[id(menu.add_item(caption))] = snapshot
    box = PopupMenu(menu, behind=panel, title=title)
    width, height = PopupMenu.measure(menu, app, panel, title)
    box.at = ((app.root.width - width) // 2, (app.root.height - height) // 2)
    chosen = await box.execute(app)
    return None if chosen is None else chosen_of.get(id(chosen))


def _go(panel: Any, directory: Path) -> None:
    from navigator.lib.drives.location import Location

    panel.leave_found()
    panel.location = Location.of(directory)


async def _place(app: Any, title: str) -> tuple[Any, Path, Path] | None:
    """The panels put side by side: the active on the chosen snapshot's copy, the other on the live directory."""
    manager, panel, other = _panels(app)
    if panel is None:
        return None
    directory = Path(panel.path)
    chosen = await choose(app, panel, title)
    if chosen is None:
        return None
    live = discover.live_path(directory) or directory
    if chosen == "live":
        _go(panel, live)
        return None
    if chosen.exists is False:
        await Dialog(title=title, prompt=escape_caption(tr("{path} was not there when that snapshot was taken").format(
            path=live)), buttons="ok").execute(app)
        return None
    _go(panel, chosen.copy)
    if other is not None and other.location.is_local and Path(other.path) != live:
        _go(other, live)
    elif other is not None and not other.location.is_local:
        _go(other, live)
    return manager, chosen.copy, live


async def previous_versions(app: Any, command: Any) -> None:
    await _place(app, tr("Previous versions"))


async def compare_with_snapshot(app: Any, command: Any) -> None:
    from navigator.lib.file_ops.dircompare import CompareRequest

    placed = await _place(app, tr("Compare with snapshot"))
    if placed is None:
        return
    manager, _copy, _live = placed
    await manager.sync_directories(CompareRequest(window=True))


async def file_versions(app: Any, command: Any) -> None:
    """Every snapshot's copy of the file (or directory) under the cursor, as a listing, newest first."""
    from navigator.lib.drives.listing import entry_at

    manager, panel, _other = _panels(app)
    entry = panel.selected if panel is not None else None
    if entry is None or entry.name == "..":
        return
    directory = Path(getattr(entry, "directory", None) or panel.path)
    live = discover.live_path(directory) or directory
    found = await _found(app, live)
    if found is None:
        return

    def gather() -> list[Any]:
        made = []
        for snapshot in found.snapshots:
            if snapshot.exists is False:
                continue
            copy = snapshot.copy / entry.name
            made.append(entry_at(copy, copy.parent))
        return [each for each in made if each is not None]

    entries = await asyncio.to_thread(gather)
    if not entries:
        if found.snapshots:
            await Dialog(title=tr("Versions of this file"), prompt=escape_caption(
                tr("No snapshot holds {name}").format(name=entry.name)), buttons="ok").execute(app)
        else:
            await _say_none(app, found)
        return
    title = tr_n("{name}: {n} version", "{name}: {n} versions", len(entries), name=entry.name)
    manager.show_listing(panel, title, entries, keep_order=True)


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    entry = panel.selected
    location = getattr(panel, "location", None)
    if entry is None or entry.name == ".." or location is None or not location.is_local or panel.found is not None:
        return
    menu.add_line()
    menu.add_item(tr("Versions of this file"), FileVersions())


class SnapshotsPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        for command, handler in ((PreviousVersions, previous_versions), (CompareWithSnapshot, compare_with_snapshot),
                                 (FileVersions, file_versions)):
            self.host.register_command(command, handler, enables=enables, refusal=refusal)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        disk = app.shell.menu.disk
        host.add_menu_line(disk)
        host.add_menu_item(disk, tr("~P~revious versions..."), PreviousVersions)
        host.add_menu_item(disk, tr("Compare with sn~a~pshot..."), CompareWithSnapshot)
        host.contribute_context_menu(Panel, add_to_panel_menu)
