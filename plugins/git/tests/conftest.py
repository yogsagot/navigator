"""The git plugin's tests: run from Navigator's repository root (``pytest plugins/git/tests``)
or from ``plugins/git``.  Each test runs in a ``navigator.testing.Sandbox`` and its own
temporary repositories; ones that need git are skipped without it."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_git"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

needs_git = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")


def git(where: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(where), *args], capture_output=True, text=True, check=True,
                          env={"GIT_AUTHOR_DATE": "2026-01-02T03:04:05", "GIT_COMMITTER_DATE": "2026-01-02T03:04:05",
                               "HOME": str(where), "PATH": "/usr/bin:/bin:/usr/local/bin", "LC_ALL": "C"})
    return done.stdout


def make_repo(where: Path) -> Path:
    """A repository with a root commit, a branch merged back, a tag and a feature branch left open."""
    where.mkdir(parents=True, exist_ok=True)
    git(where, "init", "-q", "-b", "main")
    git(where, "config", "user.name", "Ann")
    git(where, "config", "user.email", "ann@example.org")
    (where / "a.txt").write_text("one\n")
    git(where, "add", "-A")
    git(where, "commit", "-qm", "root commit")
    git(where, "switch", "-qc", "topic")
    (where / "t.txt").write_text("topic\n")
    git(where, "add", "-A")
    git(where, "commit", "-qm", "topic work")
    git(where, "switch", "-q", "main")
    (where / "a.txt").write_text("one\ntwo\n")
    git(where, "commit", "-qam", "second on main")
    git(where, "merge", "-q", "--no-edit", "topic")
    git(where, "tag", "v1")
    git(where, "switch", "-qc", "open")
    (where / "o.txt").write_text("open\n")
    git(where, "add", "-A")
    git(where, "commit", "-qm", "open work")
    git(where, "switch", "-q", "main")
    return where


@pytest.fixture
def repo_dir(tmp_path) -> Path:
    return make_repo(tmp_path / "repo")
