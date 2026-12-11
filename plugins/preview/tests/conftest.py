"""The preview plugin's tests: run from Navigator's repository root (``pytest plugins/preview/tests``)
or from ``plugins/preview``.  Every test runs in a ``Sandbox`` of its own, and ``navigator()`` is
Navigator with the plugin loaded."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_preview"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app  # noqa: E402,F401


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory, monkeypatch):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``;
    no shell started for the console."""
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


def navigator(where: Path, size: tuple[int, int] = (100, 30)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered (started by
    ``run_app``)."""
    return plugin_app(PACKAGE, size=size, directory=where)


def started(app) -> bool:
    return app.plugins.get("preview").state == "started"
