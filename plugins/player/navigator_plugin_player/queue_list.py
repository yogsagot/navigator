"""The player window's queue: Enter (or a double click) on a track plays it."""

from __future__ import annotations

from navml.widgets.dialog.list_viewer import ListViewer


class QueueList(ListViewer):
    """mpv's playlist, one track a row; its window (``PlayerWindow.play_at``) plays the one chosen."""

    async def choose(self) -> bool:
        window = self.parent
        while window is not None and not hasattr(window, "play_at"):
            window = window.parent
        if window is None or not self.items:
            return False
        await window.play_at(self.cursor)
        return True
