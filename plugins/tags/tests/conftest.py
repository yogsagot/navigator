"""The tags plugin's tests: run from Navigator's repository root (``pytest plugins/tags/tests``)
or from ``plugins/tags``.  They need a temporary directory whose file system keeps user extended
attributes, and are skipped where it does not."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_tags"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def files(tmp_path):
    """A directory of files, skipping the test where user attributes cannot be kept there."""
    here = tmp_path / "files"
    (here / "deep" / "deeper").mkdir(parents=True)
    for name in ("a.txt", "b.txt", "c.txt", "deep/d.txt", "deep/deeper/e.txt"):
        (here / name).write_text(name)
    try:
        os.setxattr(here / "a.txt", "user.xdg.tags", b"red")
    except OSError as error:
        pytest.skip(f"no user attributes here: {error}")
    return here
