"""The vcs plugin's tests: run from Navigator's repository root (``pytest plugins/vcs/tests``) or from
``plugins/vcs``.  hg, svn and jj are stood in for by ``fake_vcs.py`` on ``PATH``, printing what a test
puts in a file; the outputs in ``tests/data`` are the real tools' formats."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_vcs"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def tools(tmp_path, monkeypatch):
    """``hg``, ``svn`` and ``jj`` on PATH as the fake; a function setting what one prints; the log of calls."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("hg", "svn", "jj"):
        script = bin_dir / name
        script.write_text(f"#!/bin/sh\nexec {sys.executable} {HERE / 'fake_vcs.py'} {name} \"$@\"\n")
        script.chmod(0o755)
    log = tmp_path / "log.jsonl"
    log.touch()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    monkeypatch.setenv("FAKE_LOG", str(log))

    def prints(name: str, output: bytes | str) -> None:
        path = tmp_path / f"{name}.out"
        path.write_bytes(output.encode() if isinstance(output, str) else output)
        monkeypatch.setenv(f"FAKE_{name.upper()}_OUT", str(path))

    def calls() -> list[dict]:
        return [json.loads(line) for line in log.read_text().splitlines()]

    return prints, calls
