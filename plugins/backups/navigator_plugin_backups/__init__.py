"""Backups for Navigator: restic and borg repositories as read-only panels.

A plugin (``plugin.toml``'s entry is :class:`BackupsPlugin`) that speaks
``restic://`` and ``borg://`` (:mod:`.restic`, :mod:`.borg`): a
repository's snapshots are the root's directories, what each saved is
under it, F3 views a file and F5 copies files out -- a restore of what is
wanted, without restoring the whole snapshot.  Utilities > Link > *restic
repository...* and *borg repository...* ask for the repository; a panel's
right-click *Open as backup repository* opens the one under the cursor.
The tools themselves do the reading; the plugin needs ``restic`` or
``borg`` installed.
"""

from __future__ import annotations

from pathlib import Path, PurePosixPath
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin


def repository_kind(path: Path) -> str:
    """``restic`` or ``borg`` when *path* is a repository of that tool on the disk, else ""."""
    try:
        if (path / "config").is_file() and (path / "keys").is_dir() and (path / "snapshots").is_dir():
            return "restic"
        if (path / "config").is_file() and (path / "data").is_dir():
            with open(path / "config", "rb") as stream:
                if b"[repository]" in stream.read(4096):
                    return "borg"
    except OSError:
        pass
    return ""


async def _open(shell: Any, panel: Any, scheme: str, repository: str) -> bool:
    from navigator.lib.drives.location import Location, Site

    return await shell.go_remote(panel, Location(Site(scheme, "", repository), PurePosixPath("/")))


def _asker(scheme: str, title: str) -> Any:
    async def connect(shell: Any, panel: Any) -> bool:
        """The repository asked for, and the panel taken to its snapshots."""
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        text = await EditLineDialog("", history=f"plugin_backups_{scheme}", title=title,
                                    caption=tr("~R~epository")).execute(shell.application)
        if not text or not text.strip():
            return False
        text = text.strip()
        if "://" not in text and ":" not in text.split("/", 1)[0]:
            # A path on the disk: as the user meant it, wherever the shell is.
            text = str(Path(text).expanduser().absolute())
        return await _open(shell, panel, scheme, text)
    return connect


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """A panel's right-click menu: *Open as backup repository*, on a restic or borg repository's directory."""
    from navigator_plugin_backups.commands import OpenRepository

    entry = panel.selected
    location = getattr(panel, "location", None)
    if entry is None or entry.name == ".." or not entry.is_dir or location is None or not location.is_local:
        return
    path = Path(getattr(entry, "directory", None) or location.local) / entry.name
    kind = repository_kind(path)
    if kind:
        menu.add_line()
        menu.add_item(tr("Open as ~b~ackup repository"), OpenRepository(kind, str(path)))


async def open_repository(app: Any, command: Any) -> None:
    manager = app.shell.active_manager
    if manager is None or not command.path:
        return
    await _open(app.shell, manager.active_panel, command.kind, command.path)


class BackupsPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the two schemes, their menu entries, the context menu."""

    def register(self) -> None:
        from navigator_plugin_backups.commands import OpenRepository

        host = self.host
        host.register_scheme("restic", "navigator_plugin_backups.restic", sign="RESTIC",
                             name=tr("restic repository"), hint="restic", as_written=True,
                             caption=tr("r~e~stic repository..."),
                             connect=_asker("restic", tr("restic repository")))
        host.register_scheme("borg", "navigator_plugin_backups.borg", sign="BORG",
                             name=tr("borg repository"), hint="borgbackup", as_written=True,
                             caption=tr("b~o~rg repository..."),
                             connect=_asker("borg", tr("borg repository")))
        host.register_command(OpenRepository, open_repository)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        self.host.contribute_context_menu(Panel, add_to_panel_menu)
