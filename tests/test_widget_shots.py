"""The widget showroom's pictures (``tools/widget_shots.py``, the ``developer-docs`` skill) are what its
pages' examples paint today."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import widget_shots  # noqa: E402


def test_the_pictures_are_fresh():
    assert widget_shots.main(["--check"]) == 0, "run ./venv/bin/python tools/widget_shots.py"
