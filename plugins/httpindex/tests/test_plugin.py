"""The plugin loaded by Navigator's own loader: a panel taken to a served directory, and F3 on a file there."""

from __future__ import annotations

from pathlib import PurePosixPath

from conftest import PACKAGE

from navkit.events import KeyEvent

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def test_a_panel_lists_a_served_directory_and_f3_views_a_file(served, tmp_path):
    from navigator.lib.drives import sessions
    from navigator.lib.drives.location import Location
    from navigator.widgets.viewer.file_window import FileWindow

    _root, port = served
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=tmp_path)

        def look_registered(a):
            seen["link"] = sessions.link_entry("http") is not None
            seen["https"] = sessions.module_name("https")

        def go(a):
            panel = a.shell.active_manager.active_panel
            target = Location.parse(f"http://127.0.0.1:{port}/pub/")
            a.shell.spawn(a.shell.go_remote(panel, target))

        def there(a):
            panel = a.shell.active_manager.active_panel
            return panel.location.site.scheme == "http" and any(e.name == "readme.txt" for e in panel.items)

        def to_readme(a):
            panel = a.shell.active_manager.active_panel
            seen["title"] = panel.location.path
            seen["names"] = [entry.name for entry in panel.items]
            panel.cursor = next(i for i, entry in enumerate(panel.items) if entry.name == "readme.txt")

        def viewing(a):
            window = a.shell.desktop.active_window
            return isinstance(window, FileWindow) and window.viewer.source is not None

        def read(a):
            window = a.shell.desktop.active_window
            source = window.viewer.source
            seen["size"] = source.size

        run_app(app, [Until(lambda a: a.plugins.get("httpindex").state == "started"), look_registered, go,
                      IDLE, Until(there), LISTED, to_readme, KeyEvent("f3"), IDLE, Until(viewing), read])
    assert seen["link"] and seen["https"] == "navigator_plugin_httpindex.drive"
    assert seen["title"] == PurePosixPath("/pub")
    assert seen["names"][0] == ".." and "releases" in seen["names"]
    assert seen["size"] == len("hello from the server\n")
