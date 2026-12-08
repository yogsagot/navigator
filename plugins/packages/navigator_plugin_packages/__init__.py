"""Packages for Navigator: which installed package owns a file, and what each package installed.

A plugin (``plugin.toml``'s entry is :class:`PackagesPlugin`), reading
dpkg's, pacman's or rpm's database (:mod:`.index`):

* a *Package* column (Options > Columns) and an order *by package*,
  read only for a panel showing one of them (:mod:`.panel`);
* *Package of this file* in a file's right-click menu: the owner, and its
  files as a listing to work with;
* ``pkg://`` (Utilities > Link > *Installed packages...*): every installed
  package as a directory of the files it installed (:mod:`.drive`), read-only;
  in it, *Go to file on disk*.
"""

from __future__ import annotations

import asyncio
import os
from pathlib import Path, PurePosixPath
from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin

from navigator_plugin_packages import index, panel
from navigator_plugin_packages.commands import GoToFileOnDisk, PackageOfFile

DRIVE = "navigator_plugin_packages.drive"


def _active(app: Any) -> tuple[Any, Any]:
    manager = getattr(app.shell, "active_manager", None)
    return manager, getattr(manager, "active_panel", None)


def refusal(app: Any, command: Any) -> str:
    if index.system_index() is None:
        return index.available() or ""
    _manager, active = _active(app)
    entry = getattr(active, "selected", None)
    if entry is None or entry.name == "..":
        return tr("No file is under the cursor")
    scheme = active.location.site.scheme
    if isinstance(command, GoToFileOnDisk) and scheme != "pkg":
        return tr("Only in the installed packages' drive")
    if isinstance(command, PackageOfFile) and not active.location.is_local:
        return tr("Only for a file on this computer's disk")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def connect(shell: Any, active: Any) -> bool:
    from navigator.lib.drives.location import Location, Site

    return await shell.go_remote(active, Location(Site("pkg", "", ""), PurePosixPath("/")))


async def package_of_file(app: Any, command: Any) -> None:
    """The owner said; asked, its files as a listing."""
    from navigator.lib.drives.listing import entry_at

    manager, active = _active(app)
    entry = active.selected
    directory = Path(getattr(entry, "directory", None) or active.location.local)
    database = index.system_index()

    def look() -> tuple[str, index.Package | None]:
        database.fresh()
        owner = database.owners(directory, [entry.name]).get(entry.name, "")
        return owner, database.packages.get(owner) if owner else None

    owner, package = await asyncio.to_thread(look)
    if not owner:
        await Dialog(title=tr("Package of this file"), prompt=escape_caption(
            tr("No installed package owns {name}").format(name=entry.name)), buttons="ok").execute(app)
        return
    version = f" {package.version}" if package is not None and package.version else ""
    prompt = tr("{name} belongs to {package}. List the package's files?").format(
        name=entry.name, package=owner + version)
    if await Dialog(title=tr("Package of this file"), prompt=escape_caption(prompt),
                    buttons="yes-no").execute(app) is not True:
        return

    def files() -> list[Any]:
        made = []
        for path in database.files(owner):
            if os.path.isdir(path):
                continue  # a directory, or a link to one: its files are listed themselves
            found = entry_at(Path(path), Path(path).parent)
            if found is not None:
                made.append(found)
        return made

    entries = await asyncio.to_thread(files)
    manager.show_listing(active, tr("Package: {name}").format(name=owner), entries)


async def go_to_file_on_disk(app: Any, command: Any) -> None:
    from navigator_plugin_packages.drive import split

    _manager, active = _active(app)
    entry = active.selected
    place = active.entry_location(entry)
    _package, real = split(place)
    if real != "/":
        active.go_to_file(Path(real))


def add_to_panel_menu(host_panel: Any, menu: Any) -> None:
    entry = host_panel.selected
    location = getattr(host_panel, "location", None)
    if entry is None or entry.name == ".." or location is None or index.system_index() is None:
        return
    if location.site.scheme == "pkg":
        menu.add_line()
        menu.add_item(tr("Go to file on disk"), GoToFileOnDisk())
    elif location.is_local and not entry.is_dir:
        menu.add_line()
        menu.add_item(tr("Package of this file"), PackageOfFile())


class PackagesPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        host = self.host
        self.loop: asyncio.AbstractEventLoop | None = None
        column = host.register_panel_column("package", tr("Package"), 18, panel.owner_of, default=False,
                                            caption=tr("Packa~g~e"))
        order = host.register_panel_sort("package", tr("by pa~c~kage"), panel.sort_key, column=column)
        host.register_panel_annotator("owner", panel.make_annotator(self._repaint), needs=(column, order))
        host.register_scheme("pkg", DRIVE, sign="PKG", name=tr("Installed packages"), as_written=True,
                             caption=tr("~I~nstalled packages..."), connect=connect)
        host.register_command(PackageOfFile, package_of_file, enables=enables, refusal=refusal)
        host.register_command(GoToFileOnDisk, go_to_file_on_disk, enables=enables, refusal=refusal)
        host.on_close(index.forget)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        self.loop = asyncio.get_running_loop()
        self.host.contribute_context_menu(Panel, add_to_panel_menu)

    def _repaint(self) -> None:
        loop = self.loop
        if loop is not None and not loop.is_closed():
            loop.call_soon_threadsafe(self.host.request_repaint)
