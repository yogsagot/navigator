"""Web share for Navigator: send files to a phone (or any computer) on the same network.

A plugin (``plugin.toml``'s entry is :class:`SharePlugin`).  *Web share...*
starts a temporary web server for the selected files (:mod:`.server`): its
address -- with a random token, so only who has it can fetch anything -- is
shown as a QR code to scan (:mod:`.qr`, with segno) and as text, in a window
(:mod:`.share_window`) that counts what is downloaded.  Closing the window
stops the share.  With *allow_upload*, the page also takes files sent from
the phone into the panel's directory, each asked of the ``file.write`` hook.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any, cast

from navkit.i18n import tr, tr_n
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_share import server
from navigator_plugin_share.commands import ShareFiles

ORIGIN = "plugin_share"


class ShareData(Section):
    """``[plugin_share]`` in ``navigator.ini``."""

    name = "plugin_share"
    title = "Web share"

    allow_upload: bool = Setting(False, doc="The share's page also takes files sent to it, into the panel's directory")
    max_upload_mib: int = Setting(2048, doc="The largest file an upload may be, in MiB")
    address: str = Setting("", doc="The address to share on; empty: this computer's on the local network")
    port: int = Setting(0, doc="The port to share on; 0: any free one")


def settings() -> ShareData:
    return cast(ShareData, getattr(SETTINGS, ShareData.name))


def _selection(app: Any) -> tuple[Any, list[Path]]:
    manager = getattr(app.shell, "active_manager", None)
    panel = getattr(manager, "active_panel", None)
    if panel is None or not panel.location.is_local:
        return panel, []
    return panel, [Path(getattr(entry, "directory", None) or panel.location.local) / entry.name
                   for entry in manager.selection(panel) if entry.name != ".."]


def refusal(app: Any, command: Any) -> str:
    panel, items = _selection(app)
    if panel is None or not panel.location.is_local:
        return tr("Only files on this computer's disk can be shared")
    if not items:
        return tr("Nothing is selected")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


class SharePlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (ShareData,)

    def register(self) -> None:
        self.host.register_command(ShareFiles, self.share, enables=enables, refusal=refusal)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        self.host.add_menu_item(app.shell.menu.utilities, tr("~W~eb share..."), ShareFiles)

        def add(panel: Any, menu: Any) -> None:
            entry = panel.selected
            if entry is not None and entry.name != ".." and panel.location.is_local:
                menu.add_line()
                menu.add_item(tr("Share on the network..."), ShareFiles())

        self.host.contribute_context_menu(Panel, add)

    async def stop(self, app: Any) -> None:
        from navigator_plugin_share.share_window import ShareWindow

        for window in list(app.shell.desktop.windows()):
            if isinstance(window, ShareWindow):
                window.close()

    async def share(self, app: Any, command: Any) -> None:
        from navigator.lib.plugins import hooks
        from navkit.hooks import HOOKS

        from navigator_plugin_share.share_window import ShareWindow

        panel, items = _selection(app)
        if not items:
            return
        shown = settings()
        loop = asyncio.get_running_loop()
        upload_to = Path(panel.location.local) if shown.allow_upload else None

        def ask(target: Path) -> str:
            # From the server's thread: the hook is asked on the loop, and waited for.
            if not HOOKS.has("file.write", "before"):
                return ""
            future = asyncio.run_coroutine_threadsafe(hooks.ask_writes([(target, False)], ORIGIN), loop)
            try:
                return future.result(timeout=30)
            except Exception:
                return tr("The upload could not be asked about")

        def told(target: Path) -> None:
            def on_loop() -> None:
                hooks.told_writes([target], ORIGIN)
                manager = getattr(app.shell, "active_manager", None)
                for each in getattr(manager, "all_panels", ()):
                    if each.location.is_local and Path(each.location.local) == target.parent:
                        each.reload()
            loop.call_soon_threadsafe(on_loop)

        spec = server.ShareSpec(items, upload_to, max(1, shown.max_upload_mib) << 20, ask, told)
        try:
            share = await asyncio.to_thread(server.Share, spec, host=shown.address or None, port=shown.port)
        except OSError as error:
            await Dialog(title=tr("Web Share"), prompt=escape_caption(tr("Cannot share: {reason}").format(
                reason=error.strerror or error)), buttons="ok").execute(app)
            return
        what = items[0].name if len(items) == 1 else tr_n("{n} item", "{n} items", len(items))
        window = app.shell.desktop.open(ShareWindow(share, what))
        if not window.zoomed:
            window.toggle_zoom()
