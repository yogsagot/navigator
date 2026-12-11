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

from navigator_plugin_irc.actions import ConnectIrc, EditNetworks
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
        host.register_window_kind("network", IrcWindow, save_window, make_window)

    async def start(self, app: Any) -> None:
        menu = self.host.add_menu_submenu(app.shell.menu.utilities, tr("~I~RC client"))
        for caption, command, tooltip in (
                (tr("~C~onnect..."), ConnectIrc, tr("A network kept, or a server typed in, connected to")),
                (tr("~N~etworks..."), EditNetworks, tr("The networks kept: servers, nicks, passwords, channels"))):
            item = menu.add_item(caption, command)
            item.tooltip = tooltip
            item.help_topic = f"{self.host.help_prefix}/README.md"
        app.shell.spawn(_auto_connect(app))

    async def stop(self, app: Any) -> None:
        """Every network left, saying goodbye."""
        import asyncio

        from navigator_plugin_irc.irc_window import IrcWindow
        from navigator_plugin_irc.settings import settings

        sessions = [window.session for window in app.shell.desktop.windows() if isinstance(window, IrcWindow)]
        await asyncio.gather(*(session.stop(settings().quit_message) for session in sessions),
                             return_exceptions=True)


__all__ = ["IrcPlugin"]
