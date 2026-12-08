"""Player for Navigator: music played in the background by mpv, from the panels.

A plugin (``plugin.toml``'s entry is :class:`PlayerPlugin`).  *Play
selected* and *Add to queue* hand the selected files (and directories, which
mpv plays through) to one ``mpv --idle`` running detached
(:mod:`.mpv`), spoken to over its JSON IPC socket; the queue's window
(:mod:`.player_window`) shows what plays and takes the keys -- pause, next,
seek, volume.  Closing the window leaves the music playing; mpv quits with
Navigator unless ``stop_on_exit`` is off, and an mpv a last session left
playing is taken up again.  Enter on a sound file plays it only when
``enter_plays`` is on.
"""

from __future__ import annotations

import asyncio
import fnmatch
from pathlib import Path
from typing import Any, cast

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_player import mpv
from navigator_plugin_player.commands import AddToQueue, PlaySelected, ShowPlayer, StopPlayback

#: What Enter plays, with ``enter_plays`` on, and what the right-click menu offers to play.
MASKS = ("*.mp3;*.flac;*.ogg;*.oga;*.opus;*.m4a;*.aac;*.wav;*.wv;*.ape;*.alac;*.aiff;*.aif;*.mka;*.mid;*.midi;"
         "*.m3u;*.m3u8;*.pls;*.cue")


class PlayerData(Section):
    """``[plugin_player]`` in ``navigator.ini``."""

    name = "plugin_player"
    title = "Player"

    enter_plays: bool = Setting(False, doc="Enter on a sound file plays it in the background, not as extensions.ini says")
    stop_on_exit: bool = Setting(True, doc="mpv stops when Navigator quits; off, the music plays on (and is taken up again)")
    mpv_options: str = Setting("--no-video", doc="Options mpv is started with")
    seek_seconds: int = Setting(5, doc="How far Left and Right seek in the player's window, in seconds")


def settings() -> PlayerData:
    return cast(PlayerData, getattr(SETTINGS, PlayerData.name))


def is_playable(name: str) -> bool:
    lower = name.lower()
    return any(fnmatch.fnmatchcase(lower, mask) for mask in MASKS.split(";"))


def _selection(app: Any) -> tuple[Any, list[Path]]:
    manager = getattr(app.shell, "active_manager", None)
    panel = getattr(manager, "active_panel", None)
    if panel is None or not panel.location.is_local:
        return panel, []
    return panel, [Path(getattr(entry, "directory", None) or panel.location.local) / entry.name
                   for entry in manager.selection(panel) if entry.name != ".."]


class Player:
    """The one mpv, started when first needed, and the connection to it."""

    def __init__(self) -> None:
        self.client: mpv.Client | None = None
        self.loop: asyncio.AbstractEventLoop | None = None

    @property
    def running(self) -> bool:
        return self.client is not None and not self.client.closed

    def connect(self, *, start: bool = True) -> mpv.Client | None:
        """The connection, mpv started first if need be (on a thread: it waits on the socket)."""
        if self.running:
            return self.client
        path = mpv.socket_path()
        if start:
            mpv.start(path, settings().mpv_options)
        elif not mpv._answers(path):
            return None
        self.client = mpv.Client(path, self._changed)
        return self.client

    def command(self, *words: Any) -> Any:
        """mpv's answer (on a thread); :class:`mpv.MpvError` when it is not running."""
        if not self.running:
            raise mpv.MpvError("mpv is not running")
        return cast(mpv.Client, self.client).command(*words)

    def _changed(self, name: str) -> None:
        # From the reader's thread: the windows told on the loop.
        if self.loop is not None and not self.loop.is_closed():
            self.loop.call_soon_threadsafe(self._refresh)

    def _refresh(self) -> None:
        from navigator_plugin_player.player_window import PlayerWindow

        app = getattr(self, "app", None)
        if app is None:
            return
        for window in app.shell.desktop.windows():
            if isinstance(window, PlayerWindow):
                window.refresh()

    def load(self, paths: list[Path], *, replace: bool) -> None:
        """*paths* played now (*replace*) or queued after the rest -- and played if nothing is."""
        self.connect()
        for number, path in enumerate(paths):
            mode = "replace" if replace and number == 0 else "append-play"
            self.command("loadfile", str(path), mode)
        if replace:
            self.command("set_property", "pause", False)

    async def queue(self, app: Any, *, replace: bool, show: bool = True) -> None:
        """The panel's selection to mpv; its window shown unless *show* is false."""
        self.app = app
        _, paths = _selection(app)
        if not paths:
            return
        try:
            await asyncio.to_thread(self.load, paths, replace=replace)
        except (OSError, mpv.MpvError) as error:
            await Dialog(title=tr("Player"), prompt=escape_caption(
                tr("mpv could not play: {reason}").format(reason=error)), buttons="ok").execute(app)
            return
        if show:
            self.show(app)

    def show(self, app: Any) -> Any:
        from navigator_plugin_player.player_window import PlayerWindow

        self.app = app
        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, PlayerWindow):
                desktop.activate(window)
                return window
        window = PlayerWindow(self)
        window.step = max(1, settings().seek_seconds)
        return desktop.open(window)

    def close(self, *, quit_mpv: bool) -> None:
        client, self.client = self.client, None
        if client is None:
            return
        if quit_mpv:
            try:
                client.command("quit", timeout=2)
            except mpv.MpvError:
                pass
        client.close()


class PlayerPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (PlayerData,)

    def register(self) -> None:
        from navigator_plugin_player.player_window import PlayerWindow

        host = self.host
        self.player = Player()
        host.register_command(PlaySelected, self.play, enables=self._can_play, refusal=self._play_refusal)
        host.register_command(AddToQueue, self.add, enables=self._can_play, refusal=self._play_refusal)
        host.register_command(ShowPlayer, self.show, enables=self._can_show, refusal=self._show_refusal)
        host.register_command(StopPlayback, self.stop_playback, enables=self._playing, refusal=self._idle_refusal)
        host.register_key_table(tr("Player"), PlayerWindow, "player")
        host.register_window_kind("player", PlayerWindow, lambda window: {}, self._make)
        host.register_opener(MASKS, self.on_enter)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        self.player.loop = asyncio.get_running_loop()
        self.player.app = app
        if not settings().stop_on_exit and not mpv.missing():
            # An mpv the last session left playing: taken up again, never started.
            try:
                await asyncio.to_thread(self.player.connect, start=False)
            except (OSError, mpv.MpvError):
                pass
        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.utilities, tr("Play ~q~ueue"))
        host.add_menu_item(menu, tr("~P~lay selected"), PlaySelected)
        host.add_menu_item(menu, tr("~A~dd to queue"), AddToQueue)
        host.add_menu_item(menu, tr("~S~how player"), ShowPlayer)
        host.add_menu_item(menu, tr("S~t~op"), StopPlayback)
        host.contribute_context_menu(Panel, self._add_to_panel_menu)

    async def stop(self, app: Any) -> None:
        await asyncio.to_thread(self.player.close, quit_mpv=settings().stop_on_exit)

    async def _make(self, desktop: Any, state: dict[str, Any]) -> Any:
        from navigator_plugin_player.player_window import PlayerWindow

        return PlayerWindow(self.player)

    def _add_to_panel_menu(self, panel: Any, menu: Any) -> None:
        entry = panel.selected
        if entry is None or entry.name == ".." or not panel.location.is_local or mpv.missing():
            return
        if entry.is_dir or is_playable(entry.name):
            menu.add_line()
            menu.add_item(tr("Play"), PlaySelected())
            menu.add_item(tr("Add to play queue"), AddToQueue())

    # -- enabled --------------------------------------------------------------------------------

    def _play_refusal(self, app: Any, command: Any) -> str:
        missing = mpv.missing()
        if missing:
            return tr("Cannot play: {reason}").format(reason=missing)
        panel, paths = _selection(app)
        if panel is None or not panel.location.is_local:
            return tr("Only files on this computer's disk can be played")
        return "" if paths else tr("Nothing is selected")

    def _can_play(self, app: Any, command: Any) -> bool:
        return not self._play_refusal(app, command)

    def _show_refusal(self, app: Any, command: Any) -> str:
        missing = mpv.missing()
        return tr("Cannot play: {reason}").format(reason=missing) if missing else ""

    def _can_show(self, app: Any, command: Any) -> bool:
        return not self._show_refusal(app, command)

    def _idle_refusal(self, app: Any, command: Any) -> str:
        return "" if self.player.running else tr("Nothing is playing")

    def _playing(self, app: Any, command: Any) -> bool:
        return self.player.running

    # -- doing ----------------------------------------------------------------------------------

    async def play(self, app: Any, command: Any) -> None:
        await self.player.queue(app, replace=True)

    async def add(self, app: Any, command: Any) -> None:
        await self.player.queue(app, replace=False)

    async def show(self, app: Any, command: Any) -> None:
        self.player.show(app)

    async def stop_playback(self, app: Any, command: Any) -> None:
        try:
            await asyncio.to_thread(self.player.command, "stop")
        except mpv.MpvError:
            pass
        self.player._refresh()

    async def on_enter(self, manager: Any, path: Path) -> bool:
        """Enter on a sound file: played, when ``enter_plays`` says so; else passed on."""
        if not settings().enter_plays or mpv.missing():
            return False
        try:
            await asyncio.to_thread(self.player.load, [path], replace=True)
        except (OSError, mpv.MpvError):
            return False
        return True
