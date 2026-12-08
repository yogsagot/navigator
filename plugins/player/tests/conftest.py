"""The player plugin's tests: run from Navigator's repository root (``pytest plugins/player/tests``) or from
``plugins/player``.  mpv is ``fake_mpv.py`` on PATH, which logs what it is told."""

from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_player"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def fake_mpv(tmp_path, monkeypatch):
    """mpv on PATH is the fake; the socket in a short directory (a Unix socket's path is short).  Returns
    a function reading the commands it was sent."""
    from navigator_plugin_player import mpv

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    script = bin_dir / "mpv"
    script.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{Path(__file__).parent / "fake_mpv.py"}" "$@"\n')
    script.chmod(0o755)
    log = tmp_path / "mpv.jsonl"
    log.touch()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_MPV_LOG", str(log))
    short = Path(tempfile.mkdtemp(prefix="np", dir="/tmp"))
    monkeypatch.setattr(mpv, "socket_path", lambda: short / "mpv.sock")

    def calls() -> list[dict]:
        return [json.loads(line) for line in log.read_text().splitlines()]

    yield calls
    shutil.rmtree(short, ignore_errors=True)
