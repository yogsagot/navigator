"""The handlers behind ``share_window.nml``: the share shown, its counts kept up to date, and stopped when the
window closes."""

from __future__ import annotations

import asyncio
from typing import Any

from navkit.i18n import tr, tr_n
from navml.widgets.window import Window

from navigator_plugin_share import qr


class ShareWindow(Window):
    """A share (``server.Share``) running, shown until the window closes."""

    def __init__(self, share: Any = None, what: str = "", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.share = share
        self.what = what
        if share is not None:
            lines = qr.rows(share.url)
            self.qr.text = "\n".join(lines) if lines else tr("(pip install segno for a QR code)")
            self.refresh()

    def refresh(self) -> None:
        if self.share is None:
            return
        counters = self.share.spec.counters
        parts = [tr_n("{n} download", "{n} downloads", counters.downloads)]
        if self.share.spec.upload_to is not None:
            parts.append(tr_n("{n} upload", "{n} uploads", counters.uploads))
        #: The counts, said beside the address.
        self.summary = "  \u00b7  ".join(parts)
        self.url.text = f"{self.share.url}   {self.summary}"
        self.title = tr("Web Share: {what}").format(what=self.what) if self.what else tr("Web Share")

    def copy_url(self) -> None:
        if self.share is not None and self.application is not None:
            self.application.copy_to_clipboard(self.share.url)

    def close(self) -> None:
        share, self.share = self.share, None
        super().close()
        if share is not None:
            asyncio.get_running_loop().run_in_executor(None, share.stop)
