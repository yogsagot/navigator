"""The plugin in Navigator: Enter on a vault asks its password (again when wrong), the panel goes inside,
Lock takes it out and unmounts, retrying while busy."""

from __future__ import annotations

from pathlib import Path

from conftest import PACKAGE, gocryptfs_vault

from navkit.events import KeyEvent

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _password_box(a):
    return type(a.modal).__name__ == "PasswordDialog"


def _type(text):
    def act(a):
        a.modal.entry.value = text
    return act


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def test_open_with_a_wrong_then_right_password_and_lock(fakes, tmp_path, monkeypatch):
    from navigator_plugin_vaults.commands import LockVault

    monkeypatch.setenv("FAKE_BUSY_ONCE", "1")
    files = tmp_path / "files"
    vault = gocryptfs_vault(files / "Private")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=vault)

        def on_conf(a):
            panel = a.shell.active_manager.active_panel
            panel.cursor = [e.name for e in panel.items].index("gocryptfs.conf")

        def inside(a):
            panel = a.shell.active_manager.active_panel
            return any(e.name == "secret.txt" for e in panel.items)

        def look(a):
            panel = a.shell.active_manager.active_panel
            seen["point"] = Path(panel.path)
            seen["prompt"] = None

        run_app(app, [Until(lambda a: a.plugins.get("vaults").state == "started"), LISTED, on_conf,
                      KeyEvent("enter"), Until(_password_box), _type("wrong"), KeyEvent("enter"),
                      Until(lambda a: _password_box(a) and "Wrong password" in a.modal.prompt), _type("open sesame"),
                      KeyEvent("enter"), IDLE, Until(inside), LISTED, look,
                      _run(LockVault), IDLE, Until(lambda a: Path(a.shell.active_manager.active_panel.path) == files),
                      LISTED, lambda a: seen.update(after=a.shell.active_manager.active_panel.selected.name)])
    assert seen["point"].name.startswith("Private-") and "vaults" in seen["point"].parts
    assert seen["after"] == "Private"  # back on the vault, in the directory holding it
    assert not seen["point"].exists()
    assert [c["tool"] for c in fakes()].count("fusermount3") == 2  # busy once, then unmounted
