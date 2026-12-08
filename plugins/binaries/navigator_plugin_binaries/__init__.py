"""Binaries for Navigator: what an executable or library is, in F3.

A plugin (``plugin.toml``'s entry is :class:`BinariesPlugin`).  F3 on an
ELF, PE or Mach-O file -- told by its first bytes, whatever its name --
opens Navigator's data-tree window (``StructWindow``) on what it is: its
header, segments and sections, the libraries it needs and where each would
be found on this machine (every library loaded, too), its symbols, imports
and exports, and the text in it.  ``Alt+F3`` still shows the bytes, and so
does ``Shift+F3`` in the tree.  A panel's right-click menu has *Binary
information* on such a file, which opens it whatever ``f3_opens`` says.

Everything is read with the standard library's ``struct``, on a thread,
under a *Reading file* box when it takes a while.  Only files on the disk:
on another drive F3 shows the bytes.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navkit.commands import Command
from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin

from navigator_plugin_binaries.settings import BinariesData, settings


@dataclass(frozen=True, slots=True)
class ShowBinaryInfo(Command):
    """A panel's right-click *Binary information*: the tree of *path*."""

    path: str = ""


async def open_info(desktop: Any, path: Path) -> Any:
    """The tree of the binary at *path* opened on *desktop*, zoomed; None when
    reading was cancelled.  Raises ``OSError`` and ``ValueError``."""
    from navigator.lib.system.progress import SLOW_PROGRESS_DELAY, run_with_progress
    from navigator.lib.viewer import structured
    from navigator.widgets.editor.loading import FileJob, progress_box, refresh_box
    from navigator.widgets.viewer.struct_window.struct_window import StructWindow

    from navigator_plugin_binaries.tree import describe

    shown = settings()
    job = FileJob()
    kind_name, tree = await run_with_progress(
        desktop.application, lambda: describe(path, shortest=shown.min_string, most=shown.max_strings, job=job),
        job, lambda: progress_box(job, tr("Reading file")), refresh_box(job), delay=SLOW_PROGRESS_DELAY)
    if job.stopped:
        return None
    window = desktop.open(StructWindow(structured.from_python(tree), path, "json", kind_name=kind_name))
    if not window.zoomed:
        window.toggle_zoom()
    window.tree.focus()
    return window


async def view(manager: Any, place: Any) -> bool:
    """F3: the tree, when the file is a binary on the disk and ``f3_opens``; else the next viewer has it."""
    import asyncio

    from navigator_plugin_binaries.tree import sniff

    if not settings().f3_opens or not place.is_local:
        return False
    path = Path(place.local)
    if not await asyncio.to_thread(sniff, path):
        return False
    try:
        return await open_info(manager.desktop, path) is not None
    except (OSError, ValueError):
        # Not readable after all, or not what its first bytes said: the bytes, then.
        return False


async def show_info(app: Any, command: ShowBinaryInfo) -> None:
    """*Binary information*: the tree, or a box saying why not."""
    if not command.path:
        return
    try:
        await open_info(app.shell.desktop, Path(command.path))
    except (OSError, ValueError) as error:
        reason = getattr(error, "strerror", None) or str(error)
        app.shell.spawn(Dialog(title=tr("Binary information"), prompt=f"{Path(command.path).name}: {reason}",
                               buttons="ok").execute(app))


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """A panel's right-click menu: *Binary information*, on a file on the disk that is executable or a library."""
    entry = panel.selected
    location = getattr(panel, "location", None)
    if entry is None or entry.name == ".." or entry.is_dir or location is None or not location.is_local:
        return
    name = entry.name.lower()
    executable = bool(getattr(entry, "mode", 0) & 0o111)
    if not (executable or name.endswith((".so", ".dll", ".exe", ".sys", ".dylib", ".o", ".efi", ".ko"))
            or ".so." in name):
        return
    directory = Path(getattr(entry, "directory", None) or location.local)
    menu.add_line()
    menu.add_item(tr("~B~inary information"), ShowBinaryInfo(str(directory / entry.name)))


class BinariesPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (BinariesData,)

    def register(self) -> None:
        from navigator_plugin_binaries.settings_page import BinariesSettingsPage

        host = self.host
        # Every name: an executable has no extension to tell it by, so its first bytes do.
        host.register_viewer("*", view)
        host.register_command(ShowBinaryInfo, show_info)
        host.register_settings_page("settings", BinariesSettingsPage, BinariesData.name)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        self.host.contribute_context_menu(Panel, add_to_panel_menu)
