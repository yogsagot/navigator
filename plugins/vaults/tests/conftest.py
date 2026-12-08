"""The vaults plugin's tests: run from Navigator's repository root (``pytest plugins/vaults/tests``) or from
``plugins/vaults``.  The vault tools are stood in for by ``fake_tool.py`` on ``PATH``; a mount is a
directory the fake fills, and ``tools.is_mounted`` reads the fake's list."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_vaults"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def fakes(tmp_path, monkeypatch):
    """The fakes on PATH, the vaults' plain files, and the log of the tools' runs."""
    from navigator_plugin_vaults import tools as vault_tools

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("gocryptfs", "cryfs", "veracrypt", "fusermount3"):
        script = bin_dir / name
        script.write_text(f"#!/bin/sh\nexec {sys.executable} {HERE / 'fake_tool.py'} {name} \"$@\"\n")
        script.chmod(0o755)
    plain = tmp_path / "plain"
    plain.mkdir()
    (plain / "secret.txt").write_text("the secret")
    log = tmp_path / "log.jsonl"
    log.touch()
    mounted = tmp_path / "mounted"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    monkeypatch.setenv("FAKE_PLAIN", str(plain))
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.setenv("FAKE_MOUNTED", str(mounted))
    monkeypatch.setenv("FAKE_PASSWORD", "open sesame")
    monkeypatch.setattr(vault_tools, "is_mounted",
                        lambda point: mounted.exists() and str(point) in mounted.read_text().split("\n"))

    def calls() -> list[dict]:
        return [json.loads(line) for line in log.read_text().splitlines()]

    return calls


def gocryptfs_vault(directory: Path) -> Path:
    directory.mkdir(parents=True)
    (directory / "gocryptfs.conf").write_text("{}")
    (directory / "gocryptfs.diriv").write_bytes(b"x")
    return directory
