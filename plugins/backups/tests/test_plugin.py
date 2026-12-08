"""The plugin loaded by Navigator's own loader: a panel taken to a repository, and repositories on the disk told apart."""

from __future__ import annotations

from pathlib import PurePosixPath

from conftest import PACKAGE

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app

from navigator_plugin_backups import repository_kind


def test_a_panel_lists_a_repositorys_snapshots_and_goes_into_one(tools, tmp_path):
    from navigator.lib.drives import sessions
    from navigator.lib.drives.location import Location, Site

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=tmp_path)

        def go(a):
            seen["schemes"] = (sessions.module_name("restic"), sessions.module_name("borg"))
            panel = a.shell.active_manager.active_panel
            a.shell.spawn(a.shell.go_remote(panel, Location(Site("restic", "", "/srv/restic"), PurePosixPath("/"))))

        def listed(a):
            panel = a.shell.active_manager.active_panel
            return panel.location.site.scheme == "restic" and any(e.name.endswith("_ab12cd34") for e in panel.items)

        def into(a):
            panel = a.shell.active_manager.active_panel
            seen["title"] = panel.location.site.host
            snapshot = next(e.name for e in panel.items if e.name.endswith("_ab12cd34"))
            seen["snapshot"] = snapshot
            a.shell.spawn(a.shell.go_remote(panel, Location(panel.location.site, PurePosixPath(f"/{snapshot}/home/ann"))))

        def inside(a):
            panel = a.shell.active_manager.active_panel
            return panel.location.path.name == "ann" and any(e.name == "notes.txt" for e in panel.items)

        def look(a):
            seen["names"] = [e.name for e in a.shell.active_manager.active_panel.items]

        run_app(app, [Until(lambda a: a.plugins.get("backups").state == "started"), go, IDLE, Until(listed),
                      LISTED, into, IDLE, Until(inside), LISTED, look])
    assert seen["schemes"] == ("navigator_plugin_backups.restic", "navigator_plugin_backups.borg")
    assert seen["title"] == "/srv/restic"
    assert seen["names"] == ["..", ".profile", "link", "notes.txt"]  # hidden files shown, as Navigator starts


def test_repositories_on_the_disk_are_told_apart(tmp_path):
    restic_repo = tmp_path / "r"
    for name in ("keys", "snapshots", "data"):
        (restic_repo / name).mkdir(parents=True)
    (restic_repo / "config").write_bytes(b"\x00encrypted")
    borg_repo = tmp_path / "b"
    (borg_repo / "data").mkdir(parents=True)
    (borg_repo / "config").write_text("[repository]\nversion = 1\n")
    plain = tmp_path / "p"
    plain.mkdir()
    (plain / "config").write_text("x")
    assert repository_kind(restic_repo) == "restic"
    assert repository_kind(borg_repo) == "borg"
    assert repository_kind(plain) == ""
