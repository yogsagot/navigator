"""The handlers behind ``player_window.nml``: mpv's state shown, and the keys sent to it."""

from __future__ import annotations

import asyncio
import os
from typing import Any

from navkit.i18n import tr
from navml.widgets.window import Window

from navigator_plugin_player import mpv


class PlayerWindow(Window):
    """The queue of the player *player* (the plugin's :class:`~navigator_plugin_player.Player`)."""

    def __init__(self, player: Any = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.player = player
        self.step = 5

    def mounted(self) -> None:
        super().mounted()
        self.refresh()

    def refresh(self) -> None:
        """The queue, what plays and where it is, from what mpv last said."""
        client = self.player.client if self.player is not None else None
        state = client.state if client is not None else {}
        playlist = state.get("playlist") or []
        names = []
        for number, entry in enumerate(playlist):
            mark = "▶ " if entry.get("current") or entry.get("playing") else "  "
            names.append(mark + (entry.get("title") or os.path.basename(str(entry.get("filename", "")))))
        if names != list(self.queue.items):
            at = self.queue.cursor
            self.queue.items = names
            self.queue.cursor = min(at, max(len(names) - 1, 0))
        if client is None or client.closed:
            self.playing.text = tr("The player is not running")
            self.position.text = ""
            return
        if state.get("idle-active") or not playlist:
            self.playing.text = tr("Nothing is playing: Ins adds the panel's selection")
            self.position.text = ""
            return
        title = state.get("media-title") or ""
        self.playing.text = ("⏸ " if state.get("pause") else "▶ ") + title
        volume = state.get("volume")
        loudness = tr("  volume {volume}%").format(volume=int(volume)) if isinstance(volume, (int, float)) else ""
        self.position.text = f"{mpv.time_text(state.get('time-pos'))} / {mpv.time_text(state.get('duration'))}{loudness}"

    async def send(self, *words: Any) -> None:
        if self.player is None:
            return
        try:
            await asyncio.to_thread(self.player.command, *words)
        except mpv.MpvError:
            pass  # a seek past the end, a next past the last: nothing to say
        self.refresh()

    async def remove(self) -> None:
        at = self.queue.cursor
        if 0 <= at < len(self.queue.items):
            await self.send("playlist-remove", at)

    async def add_selection(self) -> None:
        if self.player is not None and self.application is not None:
            await self.player.queue(self.application, replace=False, show=False)
        self.refresh()

    async def play_at(self, index: int) -> None:
        """Enter on a track: played now."""
        await self.send("playlist-play-index", index)
