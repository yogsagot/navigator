"""Opening a network's window, and the boxes that lead to one: Connect, Networks, the saved desktop.

A network has one window: opening it again brings that one forward.  Its
passwords are read from the keyring on a thread before its session starts;
one it needs and has not (SASL's, NickServ's) is asked for, and not kept.
"""

from __future__ import annotations

import asyncio
from typing import Any

from navkit.i18n import tr

from navigator_plugin_irc import networks as kept
from navigator_plugin_irc.networks import KINDS, Network
from navigator_plugin_irc.session import Channel, Session

__all__ = ["connect", "edit_networks", "find_window", "make_window", "open_network", "save_window"]


def find_window(app: Any, name: str) -> Any:
    """The window of network *name*, when one is open."""
    from navigator_plugin_irc.irc_window import IrcWindow

    desktop = app.shell.desktop
    return next((window for window in desktop.windows()
                 if isinstance(window, IrcWindow) and window.network_name == name), None)


def _read_passwords(name: str) -> dict[str, str]:
    """*name*'s passwords from the keyring -- on a thread: a keyring answers over D-Bus."""
    found = {}
    for kind in KINDS:
        value = kept.password(name, kind)
        if value:
            found[kind] = value
    return found


async def _ask_password(app: Any, network: Network, kind: str) -> str:
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    box = EditLineDialog("", history="")
    box.line.entry.password = True
    box.title = network.name
    box.caption = tr("~S~ASL password") if kind == "sasl" else tr("~N~ickServ password")
    answer = await box.execute(app)
    return answer if isinstance(answer, str) else ""


def _filled(network: Network) -> Network:
    """*network* with the settings' nick and real name where it has none."""
    from dataclasses import replace

    from navigator_plugin_irc.settings import settings

    found = settings()
    return replace(network, nick=network.nick or found.nick, realname=network.realname or found.realname)


def _window_for(network: Network, passwords: dict[str, str], tabs: list[list[str]] | None = None) -> Any:
    """A window on a new session of *network*, its *tabs* (``[name, kind]``) there again: the channels joined
    once connected, the queries open."""
    from navigator_plugin_irc.buffers import Buffer
    from navigator_plugin_irc.irc_window import IrcWindow
    from navigator_plugin_irc.settings import highlight_words

    session = Session(network, passwords=passwords, highlights=highlight_words())
    window = IrcWindow(session=session)
    for name, kind in tabs or []:
        if kind == "channel":
            session.channels[session.fold(name)] = Channel(name)
        elif kind == "query":
            session.queries[session.fold(name)] = name
        else:
            continue
        window.buffers.append(Buffer(name, kind))
    window.start_on_mount = True
    return window


async def open_network(app: Any, network: Network, *, ask: bool = True) -> Any:
    """*network*'s window: the one open brought forward, else a new one, connecting."""
    shell = app.shell
    found = find_window(app, network.name)
    if found is not None:
        shell.desktop.activate(found)
        return found
    network = _filled(network)
    passwords = await asyncio.to_thread(_read_passwords, network.name)
    if ask:
        if network.sasl == "plain" and not passwords.get("sasl"):
            passwords["sasl"] = await _ask_password(app, network, "sasl")
        if network.nickserv and not passwords.get("nickserv"):
            passwords["nickserv"] = await _ask_password(app, network, "nickserv")
    window = _window_for(network, passwords)
    shell.desktop.open(window)
    if not window.zoomed:
        window.toggle_zoom()
    return window


async def connect(app: Any) -> None:
    """*Connect...*: a network kept, or a server typed in."""
    from navigator_plugin_irc.connect_dialog import ConnectDialog
    from navigator_plugin_irc.settings import data_folder, settings

    try:
        networks = await asyncio.to_thread(lambda: kept.load(data_folder()))
    except Exception as error:  # noqa: BLE001 - a file that will not read: said, and none offered
        app.shell.toast(tr("networks.toml can not be read: {why}").format(why=error), title=tr("IRC"))
        networks = []
    chosen = await ConnectDialog(networks, nick=settings().nick).execute(app)
    if isinstance(chosen, Network):
        await open_network(app, chosen)


async def edit_networks(app: Any) -> None:
    """*Networks...*: the networks kept, edited; written, with their passwords, once OK is pressed."""
    from navigator.lib.drives import credentials

    from navigator_plugin_irc.networks import Changes
    from navigator_plugin_irc.networks_dialog import NetworksDialog
    from navigator_plugin_irc.settings import data_folder

    def read() -> tuple[list[Network], dict[str, dict[str, str]], bool]:
        networks = kept.load(data_folder())
        return networks, {network.name: _read_passwords(network.name) for network in networks}, \
            credentials.keyring_available()

    try:
        networks, passwords, keyring = await asyncio.to_thread(read)
    except Exception as error:  # noqa: BLE001
        app.shell.toast(tr("networks.toml can not be read: {why}").format(why=error), title=tr("IRC"))
        return
    changes = await NetworksDialog(networks, passwords=passwords, keyring=keyring).execute(app)
    if not isinstance(changes, Changes):
        return

    def write() -> list[str]:
        kept.save(data_folder(), changes.networks)
        problems = []
        if keyring:
            for name in changes.removed:
                for kind in KINDS:
                    kept.put_password(name, kind, "")
            for name, kinds in changes.passwords.items():
                for kind in KINDS:
                    why = kept.put_password(name, kind, kinds.get(kind, ""))
                    if why:
                        problems.append(f"{name}: {why}")
        return problems

    try:
        problems = await asyncio.to_thread(write)
    except OSError as error:
        problems = [str(error)]
    if problems:
        app.shell.toast("\n".join(problems), title=tr("IRC networks"))


# -- the saved desktop ------------------------------------------------------------------------------


def save_window(window: Any) -> dict[str, Any] | None:
    """What a saved desktop keeps of an IRC window: the network and its tabs."""
    return window.saved_state()


async def make_window(desktop: Any, state: dict[str, Any]) -> Any:
    """An IRC window again from :func:`save_window`'s state: the network kept by that name, else the server it
    was on; None when neither is known."""
    from navigator_plugin_irc.networks import Server
    from navigator_plugin_irc.settings import data_folder

    name = str(state.get("network", ""))
    try:
        networks = await asyncio.to_thread(lambda: kept.load(data_folder()))
    except Exception:  # noqa: BLE001 - as if none were kept
        networks = []
    network = next((each for each in networks if each.name == name), None)
    if network is None and state.get("server"):
        server = Server.parse(str(state["server"]))
        network = Network(name or server.host, [server], nick=str(state.get("nick", "")))
    if network is None:
        return None
    network = _filled(network)
    passwords = await asyncio.to_thread(_read_passwords, network.name)
    tabs = [list(each) for each in state.get("tabs", []) if isinstance(each, list) and len(each) == 2]
    return _window_for(network, passwords, tabs)
