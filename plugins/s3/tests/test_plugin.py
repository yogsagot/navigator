"""The plugin in Navigator: Utilities > Link > S3 is Navigator's link manager read through the plugin's
``LinkForm`` -- Amazon's endpoint to start from, HTTPS ticked, the bucket the directory's first name --
and sends the panel into a bucket on moto's S3 server."""

from __future__ import annotations

import pytest

from conftest import PACKAGE

from navkit.events import KeyEvent
from navigator.testing import LISTED, Sandbox, Until, plugin_app, run_app


def test_the_plugin_lists_s3_where_the_links_are_with_its_own_lines(tmp_path):
    from navigator.lib.drives import sessions
    from navigator.widgets.drives.link_manager import LinkManagerDialog, family_of

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=tmp_path)

        def look(a):
            entry = sessions.link_entry("s3")
            seen["entry"] = (entry.caption, entry.manager, entry.form.plain)
            seen["family"] = family_of("s3+http")
            dialog = LinkManagerDialog([], family="s3")
            seen["lines"] = (dialog.title, dialog.host.label_text, dialog.user.label_text,
                             dialog.directory.label_text, dialog.host.value, dialog.secure.value)
            dialog.directory.value = "photos"
            seen["https"] = dialog.accept()
            dialog.secure.value = 0
            seen["http"] = dialog.accept().scheme
            seen["question"] = entry.form.password("key@minio", True)

        run_app(app, [Until(lambda a: a.plugins.get("s3").state == "started"), look])
    assert seen["entry"] == ("S~3~ (Amazon S3)...", True, "s3+http") and seen["family"] == "s3"
    assert seen["lines"] == ("S3 link", "End~p~oint", "Access ~k~ey", "~B~ucket/dir", "s3.amazonaws.com", 1)
    assert (seen["https"].scheme, seen["https"].host, seen["https"].path) == ("s3", "s3.amazonaws.com", "/photos")
    assert seen["http"] == "s3+http"
    assert seen["question"] == "Wrong secret key for key@minio. Try again:"
    # Stopped: neither scheme is spoken any more.
    assert "s3" not in sessions.SCHEMES and "s3+http" not in sessions.SCHEMES


def test_utilities_s3_link_sends_the_panel_into_a_bucket(tmp_path, monkeypatch):
    moto_server = pytest.importorskip("moto.server")
    from pathlib import PurePosixPath

    from navigator.lib.drives import Location, Site
    from navigator.lib.drives.sessions import SESSIONS, Answers
    from navigator.widgets.shell.commands import PluginLink

    server = moto_server.ThreadedMotoServer(ip_address="127.0.0.1", port=0, verbose=False)
    server.start()
    host, port = server.get_host_and_port()
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    for name in ("AWS_PROFILE", "AWS_DEFAULT_PROFILE", "AWS_SESSION_TOKEN"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    seen: dict = {}
    try:
        with Sandbox(tmp_path / "sandbox"):
            app = plugin_app(PACKAGE, directory=tmp_path)

            def bucket(a):
                setup = SESSIONS.connect(Site("s3+http", "", host, port), Answers())
                setup.mkdir(Location(setup.site, PurePosixPath("/panel-bucket")))
                with setup.open_write(Location(setup.site, PurePosixPath("/panel-bucket/a.txt"))) as writer:
                    writer.write(b"a")
                SESSIONS.close_all()

            def fill(a):
                seen.update(title=a.modal.title, endpoint=a.modal.host.value, tls=a.modal.secure.value)
                a.modal.host.value = f"{host}:{port}"
                a.modal.secure.value = 0
                a.modal.directory.value = "panel-bucket"

            def panel(a):
                return a.shell.active_manager.active_panel

            run_app(app, [
                Until(lambda a: a.plugins.get("s3").state == "started"), bucket,
                lambda a: a.spawn(a.run_command(PluginLink("s3"))),
                Until(lambda a: type(a.modal).__name__ == "LinkManagerDialog"),
                fill, KeyEvent("enter"),
                Until(lambda a: [e.name for e in panel(a).items] == ["..", "a.txt"], timeout=10), LISTED,
                lambda a: seen.update(where=panel(a).title_location),
            ], timeout=30)
    finally:
        SESSIONS.close_all()
        server.stop()
    assert seen["title"] == "S3 link" and seen["endpoint"] == "s3.amazonaws.com" and seen["tls"] == 1
    assert seen["where"] == f"S3:{host}:/panel-bucket"
