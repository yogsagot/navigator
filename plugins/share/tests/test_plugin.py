"""The plugin in Navigator: Web share opens a window with the address, and closing it stops the share."""

from __future__ import annotations

import pytest
from conftest import PACKAGE, fetch

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "ShareWindow"), None)


def test_share_a_file_fetch_it_and_stop(tmp_path):
    from navkit import commands

    from navigator_plugin_share import settings
    from navigator_plugin_share.commands import ShareFiles

    files = tmp_path / "files"
    files.mkdir()
    (files / "report.pdf").write_bytes(b"%PDF report")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=files)

        def setup(a):
            settings().address = "127.0.0.1"
            panel = a.shell.active_manager.active_panel
            panel.cursor = [e.name for e in panel.items].index("report.pdf")

        def fetch_it(a):
            window = _window(a)
            seen["url"] = window.share.url
            seen["qr"] = window.qr.text
            seen["body"] = fetch(window.share.url + "f/0/report.pdf")

        def counted(a):
            _window(a).refresh()
            seen["summary"] = _window(a).summary
            seen["title"] = _window(a).title
            return "1 download" in seen["summary"]

        run_app(app, [Until(lambda a: a.plugins.get("share").state == "started"), LISTED, setup,
                      lambda a: a.shell.spawn(commands.run(a, ShareFiles())), Until(lambda a: _window(a) is not None),
                      fetch_it, Until(counted), lambda a: _window(a).close(), IDLE])
    assert seen["body"] == (200, b"%PDF report")
    assert seen["url"].startswith("http://127.0.0.1:") and "█" in seen["qr"]
    assert seen["title"] == "Web Share: report.pdf"
    with pytest.raises(OSError):
        fetch(seen["url"])
