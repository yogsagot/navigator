"""The backups plugin's tests: run from Navigator's repository root (``pytest plugins/backups/tests``)
or from ``plugins/backups``.  restic and borg are stood in for by small scripts on ``PATH``
(``fake_restic.py``, ``fake_borg.py``) serving a temporary directory as their one snapshot; tests of the
real restic are skipped where it is not installed."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_backups"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def tools(tmp_path, monkeypatch):
    """``restic`` and ``borg`` on PATH as the fakes, the snapshot's tree, and the log of what they were asked."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("restic", "borg"):
        script = bin_dir / name
        script.write_text(f"#!/bin/sh\nexec {sys.executable} {HERE / f'fake_{name}.py'} \"$@\"\n")
        script.chmod(0o755)
    tree = tmp_path / "tree"
    (tree / "home" / "ann").mkdir(parents=True)
    (tree / "home" / "ann" / "notes.txt").write_text("saved notes\n")
    (tree / "home" / "ann" / ".profile").write_text("x")
    (tree / "etc").mkdir()
    (tree / "etc" / "hosts").write_text("127.0.0.1 localhost\n")
    os.symlink("notes.txt", tree / "home" / "ann" / "link")
    log = tmp_path / "log.jsonl"
    log.touch()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    monkeypatch.setenv("FAKE_TREE", str(tree))
    monkeypatch.setenv("FAKE_LOG", str(log))
    for name in ("RESTIC_PASSWORD", "RESTIC_PASSWORD_FILE", "RESTIC_PASSWORD_COMMAND", "BORG_PASSPHRASE",
                 "BORG_PASSCOMMAND", "BORG_PASSPHRASE_FD", "FAKE_PASSWORD"):
        monkeypatch.delenv(name, raising=False)

    def calls() -> list[dict]:
        return [json.loads(line) for line in log.read_text().splitlines()]

    return tree, calls
