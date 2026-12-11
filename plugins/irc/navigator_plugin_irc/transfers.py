"""DCC as the window carries it out: offers asked about, files received and sent, chats opened.

Every transfer of every network is in :data:`TRANSFERS`, which the Transfers
window lists.  A received file is a file Navigator writes, so ``file.write``
is asked before the first byte (a plugin may refuse) and told when it is
complete; it goes into ``[plugin_irc] download_dir``, else the desktop's
download directory, else ``downloads`` in the plugin's data directory --
never Navigator's working directory.  A transfer runs on a thread
(``asyncio.to_thread``), sharing only its plain fields and its stop flag.
"""

from __future__ import annotations

import asyncio
import os
from pathlib import Path
from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_irc import dcc
from navigator_plugin_irc.dcc import Offer, Transfer
from navigator_plugin_irc.protocol import compose, ctcp_message
from navigator_plugin_irc.session import Line

__all__ = ["TRANSFERS", "download_folder", "handle_offer", "offer_chat", "send_file", "size_text"]


def size_text(size: float) -> str:
    """*size* bytes for a person: ``812 B``, ``4.2 KB``, ``1.3 MB``, ``2.0 GB``."""
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} GB"


#: Every transfer this session, newest last: the Transfers window's list.
TRANSFERS: list[Transfer] = []
#: Resumes asked for and not yet accepted: ``(network, nick, port or token)`` -> what to receive.
_RESUMES: dict[tuple[str, str, str], tuple[Transfer, Offer]] = {}


def download_folder() -> Path:
    """Where a received file goes; made if need be.  On a thread: it may touch the disk."""
    from navigator_plugin_irc.settings import data_folder, settings

    chosen = settings().download_dir.strip()
    if chosen:
        folder = Path(chosen).expanduser()
    else:
        folder = _xdg_download() or data_folder() / "downloads"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def _xdg_download() -> Path | None:
    """The desktop's download directory from ``user-dirs.dirs``, when it says one that exists."""
    config = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "user-dirs.dirs"
    try:
        for line in config.read_text(encoding="utf-8").splitlines():
            if line.startswith("XDG_DOWNLOAD_DIR="):
                value = line.split("=", 1)[1].strip().strip('"').replace("$HOME", str(Path.home()))
                found = Path(value)
                return found if found.is_dir() and found != Path.home() else None
    except OSError:
        return None
    return None


def _unused(folder: Path, name: str) -> Path:
    """*name* in *folder*, or ``name (2).ext`` and on when it is taken."""
    path = folder / name
    number = 2
    while path.exists():
        path = folder / f"{Path(name).stem} ({number}){Path(name).suffix}"
        number += 1
    return path


def _ports() -> tuple[int, int] | None:
    from navigator_plugin_irc.settings import settings

    text = settings().dcc_ports.strip()
    if not text:
        return None
    low, _, high = text.partition("-")
    try:
        first, last = int(low), int(high or low)
    except ValueError:
        return None
    return (first, last) if 0 < first <= last < 65536 else None


def _address(window: Any) -> str:
    from navigator_plugin_irc.settings import settings

    return settings().dcc_address.strip() or window.session.local_address or "127.0.0.1"


def _ctcp(window: Any, nick: str, text: str) -> None:
    window.session.send(compose("PRIVMSG", nick, ctcp_message("DCC", text)))


def _say(window: Any, text: str, *, error: bool = False, buffer: str = "") -> None:
    window.add_line(Line(buffer, "error" if error else "info", text))


async def _run(window: Any, transfer: Transfer, work: Any, *args: Any) -> None:
    """*work* (a :class:`Transfer` method) on a thread; when it ends, said in the status, a received file told
    to ``file.write``."""
    from navigator.lib.plugins import hooks

    await asyncio.to_thread(work, *args)
    if transfer.state == "done":
        if transfer.direction == "get":
            hooks.told_written(transfer.path, "irc dcc", None)
            _say(window, tr("Received {file} from {nick}: {size}").format(
                file=transfer.path, nick=transfer.nick, size=size_text(transfer.done)))
        else:
            _say(window, tr("Sent {file} to {nick}").format(file=transfer.filename, nick=transfer.nick))
    elif transfer.state == "failed":
        _say(window, tr("DCC with {nick} failed: {why}").format(nick=transfer.nick, why=transfer.error), error=True)


# -- what arrives ---------------------------------------------------------------------------------------


async def handle_offer(window: Any, nick: str, argument: str) -> None:
    """A DCC CTCP from *nick*: an offer asked about, a resume answered, an accept acted on."""
    offer = dcc.parse_offer(nick, argument)
    if offer is None:
        _say(window, tr("{nick} sent a DCC this client does not know: {text}").format(nick=nick, text=argument))
        return
    if offer.kind == "send":
        await _offered_file(window, offer)
    elif offer.kind == "chat":
        await _offered_chat(window, offer)
    elif offer.kind == "resume":
        _resume_asked(window, offer)
    elif offer.kind == "accept":
        _resume_accepted(window, offer)


async def _ask(window: Any, prompt: str) -> bool:
    app = window.application
    if app is None:
        return False
    answer = await Dialog(title=tr("DCC"), prompt=prompt, buttons="yes-no").execute(app)
    return answer is True  # Yes; No is False


async def _offered_file(window: Any, offer: Offer) -> None:
    from navigator.lib.plugins import hooks

    size = size_text(offer.size) if offer.size else tr("size not said")
    if not await _ask(window, tr("{nick} offers {file} ({size}). Accept it?").format(
            nick=offer.nick, file=offer.filename, size=size)):
        _say(window, tr("Refused {file} from {nick}").format(file=offer.filename, nick=offer.nick))
        return
    try:
        folder = await asyncio.to_thread(download_folder)
        partial = folder / offer.filename
        resumable = await asyncio.to_thread(lambda: partial.is_file() and 0 < partial.stat().st_size < offer.size)
        path = partial if resumable else await asyncio.to_thread(_unused, folder, offer.filename)
    except OSError as error:
        _say(window, tr("No folder to receive into: {why}").format(why=error.strerror or error), error=True)
        return
    call = await hooks.ask_write(path, "irc dcc")
    if call.vetoed:
        _say(window, tr("Refused: {why}").format(why=hooks.refusal_text(call)), error=True)
        return
    transfer = Transfer("get", offer.nick, offer.filename, path, offer.size, token=offer.token)
    TRANSFERS.append(transfer)
    if resumable:
        transfer.offset = transfer.done = (await asyncio.to_thread(path.stat)).st_size
        key = offer.token if offer.passive else str(offer.port)
        _RESUMES[(window.network_name, window.session.fold(offer.nick), key)] = (transfer, offer)
        _ctcp(window, offer.nick, dcc.resume_text(offer.filename, offer.port, transfer.offset, offer.token))
        _say(window, tr("Asked {nick} to go on with {file} from {size}").format(
            nick=offer.nick, file=offer.filename, size=size_text(transfer.offset)))
        return
    await _receive(window, transfer, offer)


async def _receive(window: Any, transfer: Transfer, offer: Offer) -> None:
    _say(window, tr("Receiving {file} from {nick} into {path}").format(file=offer.filename, nick=offer.nick,
                                                                       path=transfer.path))
    if offer.passive:
        try:
            transfer.listener = dcc.listen(_address(window), _ports())
        except OSError as error:
            transfer.state, transfer.error = "failed", error.strerror or str(error)
            _say(window, tr("DCC with {nick} failed: {why}").format(nick=offer.nick, why=transfer.error),
                 error=True)
            return
        transfer.port = transfer.listener.getsockname()[1]
        _ctcp(window, offer.nick, dcc.send_text(offer.filename, _address(window), transfer.port, offer.size,
                                                offer.token))
        await _run(window, transfer, transfer.receive_listening)
    else:
        await _run(window, transfer, transfer.receive_from, offer.host, offer.port)


def _resume_accepted(window: Any, offer: Offer) -> None:
    key = (window.network_name, window.session.fold(offer.nick), offer.token or str(offer.port))
    found = _RESUMES.pop(key, None)
    if found is None:
        return
    transfer, original = found
    transfer.offset = transfer.done = offer.position
    window.spawn(_receive(window, transfer, original))


def _resume_asked(window: Any, offer: Offer) -> None:
    """The receiver of a file sent from here has part of it: it goes on from there."""
    for transfer in TRANSFERS:
        if (transfer.direction == "send" and transfer.state == "waiting" and transfer.port == offer.port
                and window.session.support.same(transfer.nick, offer.nick)):
            transfer.offset = transfer.done = min(offer.position, transfer.size)
            _ctcp(window, offer.nick, dcc.accept_text(transfer.filename, offer.port, transfer.offset, offer.token))
            return


async def _offered_chat(window: Any, offer: Offer) -> None:
    if not await _ask(window, tr("{nick} offers a DCC chat. Accept it?").format(nick=offer.nick)):
        return
    chat = window.open_chat(offer.nick)
    try:
        await chat.connect(offer.host, offer.port)
    except (OSError, TimeoutError) as error:
        _say(window, tr("DCC chat with {nick} failed: {why}").format(nick=offer.nick, why=error), error=True,
             buffer="=" + offer.nick)


# -- what is sent ---------------------------------------------------------------------------------------


async def send_file(window: Any, nick: str, path: Path) -> None:
    """*path* offered to *nick*, and sent once they come for it."""
    try:
        size = (await asyncio.to_thread(path.stat)).st_size
        listener = dcc.listen(_address(window), _ports())
    except OSError as error:
        _say(window, tr("Can not send {file}: {why}").format(file=path, why=error.strerror or error), error=True)
        return
    transfer = Transfer("send", nick, path.name, path, size, listener=listener)
    transfer.port = listener.getsockname()[1]
    TRANSFERS.append(transfer)
    _ctcp(window, nick, dcc.send_text(path.name, _address(window), transfer.port, size))
    _say(window, tr("Offered {file} ({size}) to {nick}").format(file=path.name, size=size_text(size), nick=nick))
    await _run(window, transfer, transfer.send_listening)


async def offer_chat(window: Any, nick: str) -> None:
    chat = window.open_chat(nick)
    try:
        port = await chat.listen(_ports(), _address(window))
    except OSError as error:
        _say(window, tr("DCC chat with {nick} failed: {why}").format(nick=nick, why=error), error=True)
        return
    _ctcp(window, nick, dcc.chat_text(_address(window), port))
    _say(window, tr("Offered a DCC chat to {nick}").format(nick=nick), buffer="=" + nick)

