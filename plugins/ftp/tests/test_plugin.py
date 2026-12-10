"""FTP's link manager: Navigator's generic one read through the plugin's ``LinkForm`` -- the TLS box is the
scheme, ``ftps`` ticked and ``ftp`` not, unticked for a new link.  Was ``tests/test_link_manager.py``'s."""

from __future__ import annotations

import pytest

from conftest import FakeTerminal, Until, run_app

from navkit.events import KeyEvent
from navigator.lib.drives import profiles
from navigator.widgets.drives.connect_dialog import ConnectRequest
from navigator.widgets.drives.link_manager import LinkManagerDialog, entries_for


@pytest.fixture
def kept(schemes):
    profiles.save("mirror", "ftp", "ftp.example")
    profiles.save("vault", "ftps", "secure.example", "eve", 990, "/pub")


@pytest.fixture
def desk(kept, tmp_path, monkeypatch):
    from navigator.__main__ import Navigator

    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    return Navigator(tmp_path, tmp_path, terminal=FakeTerminal(100, 30))


def lines(dialog):
    return (dialog.host.value, dialog.user.value, dialog.port.value, dialog.directory.value, dialog.label.value)


def test_the_manager_lists_both_schemes_and_its_tls_box_is_the_scheme(desk):
    assert [e.name for e in entries_for("ftps")] == ["mirror", "vault"]
    dialog = LinkManagerDialog(entries_for("ftps"), family="ftps")
    assert dialog.title == "FTP link" and dialog.secure.visible and dialog.secure.value == 0
    dialog._fill(1)
    assert dialog.secure.value == 1 and lines(dialog) == ("secure.example", "eve", "990", "/pub", "vault")
    dialog.secure.value = 0
    assert dialog.changed
    dialog.secure.value = 1
    dialog.host.value = "other.example"
    assert dialog.accept() == ConnectRequest("ftps", "other.example", "eve", 990, "/pub")


def test_ftp_saves_the_scheme_its_box_says(desk):
    dialog = LinkManagerDialog(entries_for("ftps"), family="ftps")
    run_app(desk, [lambda a: a.spawn(dialog.execute(a)), Until(lambda a: a.modal is dialog),
                   lambda a: dialog._fill(0), lambda a: setattr(dialog.secure, "value", 1),
                   lambda a: a.spawn(dialog.save_link()), Until(lambda a: "saved" in dialog.missing.text),
                   KeyEvent("escape")])
    assert profiles.find("mirror").scheme == "ftps"


def test_an_ftp_drive_is_a_system_s_root():
    """Find File's names under ``/proc`` and the like count on it, as an SFTP drive's do."""
    from navigator_plugin_ftp.drive import FtpDrive

    assert FtpDrive.system_root
