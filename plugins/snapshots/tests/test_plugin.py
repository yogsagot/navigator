"""The plugin in Navigator: the box of snapshots, the panels put side by side, the compare window, the file's versions."""

from __future__ import annotations

from pathlib import Path

import pytest
from conftest import PACKAGE, line, snapper_snapshot

from navkit.events import KeyEvent

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


@pytest.fixture
def home(tmp_path, monkeypatch):
    """A Btrfs ``home`` with two snapper snapshots of ``ann/docs``, its mounts in place of the system's."""
    from navigator_plugin_snapshots import discover

    mount = tmp_path / "home"
    (mount / "ann" / "docs").mkdir(parents=True)
    (mount / "ann" / "docs" / "a.txt").write_text("now")
    snapper_snapshot(mount, 1, "2026-11-01 08:00:00", "timeline", {"ann/docs/a.txt": "november"})
    snapper_snapshot(mount, 2, "2026-12-01 08:00:00", "timeline", {"ann/docs/a.txt": "december", "ann/docs/b.txt": "x"})
    info = tmp_path / "mountinfo"
    info.write_text(line(1, "/@home", mount, "btrfs") + "\n")
    monkeypatch.setattr(discover, "MOUNTINFO", info)
    return mount


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def _popup(a):
    from navml.widgets.menu.popup_menu import PopupMenu

    return isinstance(a.modal, PopupMenu)


def _paths(a):
    manager = a.shell.active_manager
    return Path(manager.active_panel.path), Path(manager.passive_panel.path)


def test_previous_versions_puts_the_newest_beside_now(home, tmp_path):
    from navigator_plugin_snapshots.commands import PreviousVersions

    docs = home / "ann" / "docs"
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=docs)
        run_app(app, [Until(lambda a: a.plugins.get("snapshots").state == "started"), LISTED,
                      _run(PreviousVersions), Until(_popup), KeyEvent("enter"), IDLE, LISTED,
                      lambda a: seen.update(paths=_paths(a))])
    assert seen["paths"] == (home / ".snapshots" / "2" / "snapshot" / "ann" / "docs", docs)


def test_compare_with_snapshot_opens_the_synchronize_window(home, tmp_path):
    from navigator.widgets.manager.sync_window import SyncWindow

    from navigator_plugin_snapshots.commands import CompareWithSnapshot

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=home / "ann" / "docs")
        seen: dict = {}
        run_app(app, [Until(lambda a: a.plugins.get("snapshots").state == "started"), LISTED,
                      _run(CompareWithSnapshot), Until(_popup), KeyEvent("enter"),
                      Until(lambda a: isinstance(a.shell.desktop.active_window, SyncWindow), timeout=5),
                      lambda a: seen.update(window=type(a.shell.desktop.active_window).__name__)])
    assert seen["window"] == "SyncWindow"


def test_versions_of_a_file_are_a_listing_newest_first(home, tmp_path):
    from navigator_plugin_snapshots.commands import FileVersions

    docs = home / "ann" / "docs"
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=docs)

        def on_a(a):
            panel = a.shell.active_manager.active_panel
            panel.cursor = [entry.name for entry in panel.items].index("a.txt")

        def look(a):
            panel = a.shell.active_manager.active_panel
            seen["title"] = panel.found.title if panel.found else None
            seen["dirs"] = [str(entry.directory) for entry in panel.items if entry.name == "a.txt"]

        run_app(app, [Until(lambda a: a.plugins.get("snapshots").state == "started"), LISTED, on_a,
                      _run(FileVersions), IDLE, Until(lambda a: a.shell.active_manager.active_panel.found is not None),
                      LISTED, look])
    assert seen["title"] == "a.txt: 2 versions"
    assert seen["dirs"] == [str(home / ".snapshots" / n / "snapshot" / "ann" / "docs") for n in ("2", "1")]


def test_no_snapshots_is_said(tmp_path, monkeypatch):
    from navigator_plugin_snapshots import discover
    from navigator_plugin_snapshots.commands import PreviousVersions

    plain = tmp_path / "plain"
    plain.mkdir()
    info = tmp_path / "mountinfo"
    info.write_text(line(1, "/", plain, "ext4") + "\n")
    monkeypatch.setattr(discover, "MOUNTINFO", info)
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=plain)
        run_app(app, [Until(lambda a: a.plugins.get("snapshots").state == "started"), LISTED,
                      _run(PreviousVersions), Until(lambda a: a.modal is not None),
                      lambda a: seen.update(prompt=getattr(a.modal, "prompt", "")), KeyEvent("enter")])
    assert "No snapshot holds this directory" in seen["prompt"]
