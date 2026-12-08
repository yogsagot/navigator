"""Vaults for Navigator: gocryptfs, CryFS and VeraCrypt vaults opened in a panel.

A plugin (``plugin.toml``'s entry is :class:`VaultsPlugin`).  Enter on a
vault's ``gocryptfs.conf`` or ``cryfs.config`` (or a VeraCrypt ``.hc``/``.tc``
volume), or Disk > *Encrypted vaults* > *Open vault...*, asks the password and
mounts the vault in a private directory of Navigator's (:mod:`.tools`), and
the panel goes inside.  *Lock vault* takes every panel out of it and
unmounts it; a vault left open is locked when Navigator quits (unless the
setting says not), and one a killed session left is tidied at the next start
(:mod:`.state`).  Open vaults are listed in the Alt+F1/Alt+F2 box.
"""

from __future__ import annotations

import asyncio
import hashlib
from pathlib import Path
from typing import Any, cast

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_vaults import tools
from navigator_plugin_vaults.commands import LockAllVaults, LockVault, OpenVault
from navigator_plugin_vaults.state import Opened, State

#: How many times locking asks while the vault is still busy, and how long between.
UNMOUNT_TRIES = 4
UNMOUNT_WAIT = 0.3


class VaultsData(Section):
    """``[plugin_vaults]`` in ``navigator.ini``."""

    name = "plugin_vaults"
    title = "Vaults"

    enter_opens_vault: bool = Setting(True, doc="Enter on a vault's gocryptfs.conf, cryfs.config or VeraCrypt "
                                                "volume opens the vault")
    lock_on_exit: bool = Setting(True, doc="Lock the vaults left open when Navigator quits")


def settings() -> VaultsData:
    return cast(VaultsData, getattr(SETTINGS, VaultsData.name))


def mount_point(vault: tools.Vault) -> Path:
    from navigator.lib.system.tempdir import private_dir

    digest = hashlib.sha256(str(vault.cipher).encode()).hexdigest()[:8]
    return private_dir() / "vaults" / f"{vault.name}-{digest}"


class VaultsPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (VaultsData,)

    def register(self) -> None:
        host = self.host
        self.state = State(self.cache_dir / "opened.json")
        self.app: Any = None
        host.register_command(OpenVault, self.open_command, enables=self._can_open, refusal=self._open_refusal)
        host.register_command(LockVault, self.lock_command, enables=self._can_lock, refusal=self._lock_refusal)
        host.register_command(LockAllVaults, self.lock_all_command, enables=self._can_lock,
                              refusal=self._lock_refusal)
        host.register_opener(tools.MASKS, self.on_enter)
        host.register_places(self.places)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        self.app = app
        await asyncio.to_thread(self._tidy)
        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.disk, tr("En~c~rypted vaults"))
        host.add_menu_item(menu, tr("~O~pen vault..."), OpenVault)
        host.add_menu_item(menu, tr("~L~ock vault"), LockVault)
        host.add_menu_item(menu, tr("Lock ~a~ll"), LockAllVaults)
        host.contribute_context_menu(Panel, self._add_to_panel_menu)

    async def stop(self, app: Any) -> None:
        if settings().lock_on_exit:
            for entry in self.state.read():
                try:
                    await asyncio.wait_for(asyncio.to_thread(tools.unmount, entry.kind, Path(entry.point)), 10)
                    self.state.remove(entry.point)
                except (OSError, asyncio.TimeoutError):
                    pass

    def _tidy(self) -> None:
        """What a session that ended without locking left: a point no longer mounted forgotten and removed."""
        for entry in self.state.read():
            if not tools.is_mounted(Path(entry.point)):
                self.state.remove(entry.point)
                try:
                    Path(entry.point).rmdir()
                except OSError:
                    pass

    # -- which vault ------------------------------------------------------------------------

    def _panel(self, app: Any) -> Any:
        manager = getattr(app.shell, "active_manager", None)
        return getattr(manager, "active_panel", None)

    def _target(self, app: Any) -> tools.Vault | None:
        """The vault at the cursor, else the vault the panel's directory is."""
        panel = self._panel(app)
        if panel is None or not panel.location.is_local or panel.found is not None:
            return None
        entry = panel.selected
        if entry is not None and entry.name != "..":
            found = tools.detect(Path(panel.location.local) / entry.name)
            if found is not None:
                return found
        return tools.detect(Path(panel.location.local))

    def _inside(self, path: Path) -> Opened | None:
        for entry in self.state.read():
            point = Path(entry.point)
            if path == point or point in path.parents:
                return entry
        return None

    def _open_refusal(self, app: Any, command: Any) -> str:
        vault = self._target(app)
        if vault is None:
            return tr("Put the cursor on a vault, or go into its directory")
        return tools.missing(vault.kind)

    def _can_open(self, app: Any, command: Any) -> bool:
        return not self._open_refusal(app, command)

    def _lock_refusal(self, app: Any, command: Any) -> str:
        return "" if self.state.read() else tr("No vault is open")

    def _can_lock(self, app: Any, command: Any) -> bool:
        return not self._lock_refusal(app, command)

    def places(self) -> list[tuple[str, str]]:
        return [(tr("Vault: {name}").format(name=Path(entry.cipher).name), entry.point) for entry in self.state.read()]

    def _add_to_panel_menu(self, panel: Any, menu: Any) -> None:
        entry = panel.selected
        if entry is None or entry.name == ".." or not panel.location.is_local:
            return
        if tools.detect(Path(panel.location.local) / entry.name) is not None:
            menu.add_line()
            menu.add_item(tr("Open vault..."), OpenVault())

    # -- opening ----------------------------------------------------------------------------

    async def on_enter(self, manager: Any, path: Path) -> bool:
        if not settings().enter_opens_vault:
            return False
        vault = tools.detect(path)
        if vault is None or tools.missing(vault.kind):
            return False
        await self.open_vault(manager.application, manager.active_panel, vault)
        return True

    async def open_command(self, app: Any, command: Any) -> None:
        vault = self._target(app)
        if vault is not None:
            await self.open_vault(app, self._panel(app), vault)

    async def open_vault(self, app: Any, panel: Any, vault: tools.Vault) -> bool:
        """The password asked (again after a wrong one), *vault* mounted on a thread, *panel* taken inside."""
        from navigator.lib.drives.location import Location
        from navigator.lib.system.progress import run_with_progress
        from navigator.widgets.drives.password_dialog import PasswordDialog
        from navigator.widgets.editor.loading import FileJob, progress_box

        point = mount_point(vault)
        if await asyncio.to_thread(tools.is_mounted, point):
            panel.leave_found()
            panel.location = Location.of(point)
            return True
        wrong = False
        while True:
            prompt = (tr("Wrong password for {name}. Try again:") if wrong
                      else tr("Password of {name}:")).format(name=escape_caption(vault.name))
            answer = await PasswordDialog(prompt, title=tr("Open vault")).execute(app)
            if answer is None:
                return False
            job = FileJob()
            job.position = job.total = 0
            job.cancellable = False
            try:
                await run_with_progress(app, lambda: tools.mount(vault, point, answer[0]), job,
                                        lambda: progress_box(job, tr("Opening vault")))
            except tools.WrongPassword:
                wrong = True
                continue
            except OSError as error:
                await Dialog(title=tr("Open vault"), prompt=escape_caption(tr("Cannot open {name}: {reason}").format(
                    name=vault.name, reason=error.strerror or error)), buttons="ok").execute(app)
                try:
                    point.rmdir()
                except OSError:
                    pass
                return False
            break
        self.state.add(Opened(vault.kind, str(vault.cipher), str(point)))
        app.shell.toast(tr("Opened at {where}").format(where=point), title=vault.name)
        panel.leave_found()
        panel.location = Location.of(point)
        return True

    # -- locking ----------------------------------------------------------------------------

    async def lock_command(self, app: Any, command: Any) -> None:
        panel = self._panel(app)
        inside = self._inside(Path(panel.location.local)) if panel is not None and panel.location.is_local else None
        if inside is None:
            opened = self.state.read()
            if len(opened) == 1:
                inside = opened[0]
            else:
                inside = await self._choose(app, panel, opened)
        if inside is not None:
            await self.lock(app, inside)

    async def lock_all_command(self, app: Any, command: Any) -> None:
        for entry in self.state.read():
            if not await self.lock(app, entry):
                return

    async def _choose(self, app: Any, panel: Any, opened: list[Opened]) -> Opened | None:
        from navml.widgets.menu.popup_menu import PopupMenu
        from navml.widgets.menu.sub_menu import SubMenu

        menu = SubMenu()
        chosen_of: dict[int, Opened] = {}
        for entry in opened:
            chosen_of[id(menu.add_item(escape_caption(f"{Path(entry.cipher).name}  {entry.point}")))] = entry
        title = tr("Lock vault")
        box = PopupMenu(menu, behind=panel, title=title)
        width, height = PopupMenu.measure(menu, app, panel, title)
        box.at = ((app.root.width - width) // 2, (app.root.height - height) // 2)
        chosen = await box.execute(app)
        return None if chosen is None else chosen_of.get(id(chosen))

    async def lock(self, app: Any, entry: Opened) -> bool:
        """Every panel taken out of the vault to its encrypted directory, then the vault unmounted, retried
        while the shell's ``cd`` still holds it busy."""
        from navigator.widgets.manager.manager.manager import Manager

        point = Path(entry.point)
        cipher = Path(entry.cipher)
        for window in app.shell.desktop.windows():
            if not isinstance(window, Manager):
                continue
            for side in window.all_panels:
                where = side.location
                if where.is_local and (Path(where.local) == point or point in Path(where.local).parents):
                    side.go_to_file(cipher)  # the cursor on the vault, in the directory holding it
        failure: OSError | None = None
        for attempt in range(UNMOUNT_TRIES):
            await asyncio.sleep(UNMOUNT_WAIT if attempt else 0)
            try:
                await asyncio.to_thread(tools.unmount, entry.kind, point)
            except OSError as error:
                failure = error
                if "busy" not in str(error).lower():
                    break
            else:
                failure = None
                break
        if failure is not None:
            await Dialog(title=tr("Lock vault"), prompt=escape_caption(tr("Cannot lock {name}: {reason}").format(
                name=cipher.name, reason=failure.strerror or failure)), buttons="ok").execute(app)
            return False
        self.state.remove(entry.point)
        try:
            point.rmdir()
        except OSError:
            pass
        app.shell.toast(tr("Locked"), title=cipher.name)
        return True
