"""SMB's link manager: Navigator's generic one read through the plugin's ``LinkForm`` -- the share is the
directory's first name, typed with or without its ``/``.  Was ``tests/test_link_manager.py``'s."""

from __future__ import annotations

from conftest import FakeTerminal

from navigator.widgets.drives.connect_dialog import ConnectRequest
from navigator.widgets.drives.link_manager import LinkManagerDialog


def test_smb_s_share_is_the_directory_s_first_name(schemes, tmp_path, monkeypatch):
    from navigator.__main__ import Navigator

    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    Navigator(tmp_path, tmp_path, terminal=FakeTerminal(100, 30))
    dialog = LinkManagerDialog([], family="smb")
    assert dialog.title == "SMB link (Windows share)" and dialog.directory.label_text == "Sh~a~re/dir"
    assert not dialog.secure.visible
    dialog.host.value = "alice@nas"
    dialog.directory.value = "public/docs"
    assert dialog.accept() == ConnectRequest("smb", "nas", "alice", 0, "/public/docs")
