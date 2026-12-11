"""IRC for Navigator: a client in mIRC's manner.

A plugin (``plugin.toml``'s entry is :class:`IrcPlugin`) adding *Utilities >
Plugins > IRC client* -- *Connect...* and *Networks...* -- and a window per
network: a tab for its status and each channel and query, the members of a
channel beside its lines, a line to type in.  What it is made of, from the
wire up:

- :mod:`.protocol` -- the IRC line (IRCv3 tags, CTCP, casemapping, ``005``);
- :mod:`.formatting` -- mIRC's bold and colour codes as styled runs, URLs as links;
- :mod:`.commands` -- what is typed (``/join``, ``/me``...) as actions;
- :mod:`.networks` -- the networks kept in ``networks.toml``, their passwords in the keyring;
- :mod:`.session` -- one network's connection on the loop: logging in (CAP, SASL, NickServ),
  keeping up (PING, pacing, connecting again), and what is said, as events;
- :mod:`.buffers`, :mod:`.log_view`, :mod:`.nick_list` -- a tab's state, its lines and members on screen;
- :mod:`.irc_window`, :mod:`.clients` -- the window, and opening one.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_irc.actions import ConnectIrc, EditNetworks, SendByDcc, ShowTransfers
from navigator_plugin_irc.settings import IrcData


def started(work: Callable[[Any, Any], Awaitable[None]]) -> Callable[[Any, Any], Awaitable[None]]:
    """A command handler that starts *work* and returns: *work* waits on a box, and a handler must not --
    a menu runs its command inside its own key handling, so a box awaited there is never drawn."""

    async def handler(app: Any, command: Any) -> None:
        app.shell.spawn(work(app, command))

    return handler


async def connect(app: Any, command: Any) -> None:
    from navigator_plugin_irc.clients import connect as run

    await run(app)


async def edit_networks(app: Any, command: Any) -> None:
    from navigator_plugin_irc.clients import edit_networks as run

    await run(app)


async def show_transfers(app: Any, command: Any) -> None:
    """*Transfers*: the window of every DCC transfer, the one open brought forward."""
    from navigator_plugin_irc.transfers_window import TransfersWindow

    desktop = app.shell.desktop
    for window in desktop.windows():
        if isinstance(window, TransfersWindow):
            desktop.activate(window)
            return
    desktop.open(TransfersWindow())


async def send_by_dcc(app: Any, command: SendByDcc) -> None:
    """A panel's *Send by IRC DCC...*: a nick asked for, on the IRC window in front (the last one active)."""
    from pathlib import Path

    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    from navigator_plugin_irc.irc_window import IrcWindow
    from navigator_plugin_irc.transfers import send_file

    windows = [window for window in app.shell.desktop.windows() if isinstance(window, IrcWindow)]
    if not windows:
        app.shell.toast(tr("Connect to an IRC network first"), title=tr("Send by IRC DCC"))
        return
    window = windows[-1]
    box = EditLineDialog("", history="plugin_irc_nick")
    box.title = tr("Send by IRC DCC -- {network}").format(network=window.network_name)
    box.caption = tr("~N~ick to send {file} to").format(file=Path(command.path).name)
    nick = await box.execute(app)
    if isinstance(nick, str) and nick.strip():
        await send_file(window, nick.split()[0], Path(command.path))


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """A panel's right-click menu on a file on the disk: *Send by IRC DCC...*."""
    from pathlib import Path

    entry = panel.selected
    location = getattr(panel, "location", None)
    if entry is None or entry.is_dir or location is None or not location.is_local:
        return
    directory = getattr(entry, "directory", None) or location.local
    menu.add_line()
    menu.add_item(tr("Send by IRC ~D~CC..."), SendByDcc(str(Path(directory) / entry.name)))


async def _auto_connect(app: Any) -> None:
    """The networks marked *Connect at start*, connected, when the settings say so."""
    import asyncio

    from navigator_plugin_irc import networks as kept
    from navigator_plugin_irc.clients import open_network
    from navigator_plugin_irc.settings import data_folder, settings

    if not settings().auto_connect:
        return
    try:
        networks = await asyncio.to_thread(lambda: kept.load(data_folder()))
    except Exception:  # noqa: BLE001 - Networks... says what is wrong with the file
        return
    for network in networks:
        if network.auto_connect:
            await open_network(app, network, ask=False)


class IrcPlugin(Plugin):
    """What ``plugin.toml``'s entry names: settings, the menu, the window kind."""

    def register(self) -> None:
        from navigator_plugin_irc.clients import make_window, save_window
        from navigator_plugin_irc.irc_window import IrcWindow
        from navigator_plugin_irc.settings_page import IrcSettingsPage

        host = self.host
        host.register_section(IrcData)
        host.register_settings_page("settings", IrcSettingsPage, IrcData.name)
        host.register_command(ConnectIrc, started(connect))
        host.register_command(EditNetworks, started(edit_networks))
        host.register_command(ShowTransfers, show_transfers)
        host.register_command(SendByDcc, started(send_by_dcc))
        host.register_window_kind("network", IrcWindow, save_window, make_window)

    async def start(self, app: Any) -> None:
        menu = self.host.add_menu_submenu(app.shell.menu.utilities, tr("~I~RC client"))
        for caption, command, tooltip in (
                (tr("~C~onnect..."), ConnectIrc, tr("A network kept, or a server typed in, connected to")),
                (tr("~N~etworks..."), EditNetworks, tr("The networks kept: servers, nicks, passwords, channels")),
                (tr("~T~ransfers"), ShowTransfers, tr("The DCC files received and sent"))):
            item = menu.add_item(caption, command)
            item.tooltip = tooltip
            item.help_topic = f"{self.host.help_prefix}/README.md"
        from navigator.widgets.manager.panel import Panel

        self.host.contribute_context_menu(Panel, add_to_panel_menu)
        app.shell.spawn(_auto_connect(app))

    async def stop(self, app: Any) -> None:
        """Every network left, saying goodbye."""
        import asyncio

        from navigator_plugin_irc.irc_window import IrcWindow
        from navigator_plugin_irc.settings import settings

        from navigator_plugin_irc import logs
        from navigator_plugin_irc.transfers import TRANSFERS

        windows = [window for window in app.shell.desktop.windows() if isinstance(window, IrcWindow)]
        for transfer in TRANSFERS:
            transfer.cancel()
        await asyncio.gather(*(window.session.stop(settings().quit_message) for window in windows),
                             *(chat.close() for window in windows for chat in window.chats.values()),
                             return_exceptions=True)
        await asyncio.to_thread(logs.close)


__all__ = ["IrcPlugin"]
