"""What the Transfers window does: the list read again twice a second while it is open."""

from __future__ import annotations

from typing import Any

from navkit.events import KeyEvent
from navkit.i18n import tr
from navml.widgets.window import Window

#: How often the list is read again, in seconds.
TICK = 0.5


class TransfersWindow(Window):
    """Every DCC transfer; see the markup."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._ticker: Any = None
        self.status.text = tr("Del cancels the transfer under the cursor")

    def mounted(self) -> None:
        super().mounted()
        self.refresh()
        app = self.application
        if app is not None and self._ticker is None:
            self._ticker = app.call_every(TICK, self._tick)

    def unmounting(self) -> None:
        if self._ticker is not None:
            self._ticker.cancel()
            self._ticker = None
        super().unmounting()

    async def _tick(self) -> None:
        self.refresh()

    def refresh(self) -> None:
        from navigator_plugin_irc.transfers import TRANSFERS

        self.entries.items = list(TRANSFERS)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.matches("delete"):
            transfer = self.entries.selected
            if transfer is not None and not transfer.finished:
                transfer.cancel()
            return True
        return await super().on_key(event)
