"""Encrypting where the disk refuses permission: asked *As root* once for the batch, and written through
Navigator's root helper -- the helper run as the user here, the refused directory made writable when the
question is answered.  Was ``tests/test_elevate.py``'s until encryption became this plugin."""

from __future__ import annotations

import asyncio
import os
import sys

import pytest

from conftest import STARTED, Until, navigator, run_app

from navigator.lib.drives.location import Location
from navigator.lib.system import elevate
from navigator.lib.system.elevate import ELEVATION, READY_STATE

IS_ROOT = hasattr(os, "geteuid") and os.geteuid() == 0


@pytest.fixture
def helper(monkeypatch):
    """The helper, run as the user, closed afterwards; the checkout trusted, as Navigator's suite does."""
    from navigator.lib.drives import root, unmount

    monkeypatch.setattr("navigator.widgets.file_ops.as_root.untrusted_code", lambda: None)
    ELEVATION.command = [sys.executable, "-I", "-c", elevate._BOOT]
    yield ELEVATION
    root._HOLDERS.clear()
    unmount(root.ROOT_SITE)
    ELEVATION.close()
    ELEVATION.command = None


@pytest.mark.skipif(IS_ROOT, reason="root is refused nothing")
def test_encrypting_in_a_refused_directory_asks_once_and_goes_on_as_root(helper, tmp_path, monkeypatch):
    from navigator_plugin_encryption import encrypt, operations

    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    shut = tmp_path / "shut"
    shut.mkdir()
    for name in ("a.txt", "b.txt"):
        (shut / name).write_text(name)
    os.chmod(shut, 0o500)
    asked: list = []

    async def yes(app, message, *, title=None):
        asked.append(message)
        os.chmod(shut, 0o700)
        return await asyncio.to_thread(ELEVATION.begin) == READY_STATE

    monkeypatch.setattr("navigator.widgets.file_ops.as_root.ask_as_root", yes)

    def fake(plan, options, job):
        # The tool's place: its output written as the real one's is, through the job's drive.
        with encrypt._drive(plan.target, job).open_write(plan.target) as out:
            out.write(b"sealed")

    monkeypatch.setattr(encrypt, "encrypt_one", fake)

    async def answer(self, app_):
        return {"tool": "gpg", "method": "passphrase", "passphrase": "p", "recipients": [], "armor": False,
                "delete_originals": False}

    monkeypatch.setattr("navigator_plugin_encryption.encrypt_dialog.EncryptDialog.execute", answer)
    app = navigator(tmp_path, size=(100, 30))

    def tag(a):
        a.manager.left.marked = frozenset({"a.txt", "b.txt"})

    try:
        run_app(app, [
            STARTED, lambda a: setattr(a.manager.left, "location", Location.of(shut)),
            Until(lambda a: "a.txt" in [e.name for e in a.manager.left.items]), tag,
            lambda a: a.manager.spawn(operations.encrypt_files(a.manager, a.manager.left)),
            Until(lambda a: (shut / "b.txt.gpg").exists(), timeout=10),
        ])
    finally:
        os.chmod(shut, 0o700)
    assert len(asked) == 1 and "2 files were refused permission" in asked[0]
    assert (shut / "a.txt.gpg").read_bytes() == b"sealed"
