"""The lsp plugin's tests: run from Navigator's repository root (``pytest plugins/lsp/tests``) or from
``plugins/lsp``.  Every test runs in a ``Sandbox`` of its own, and ``navigator()`` is Navigator with the
plugin loaded; ``lsp_fake_server.py`` beside them is the language server they talk to."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_lsp"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, FakeTerminal, Sandbox, Until, plugin_app, run_app  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_lsp")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory, monkeypatch):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``;
    no shell started for the console."""
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


def started(app) -> bool:
    return app.plugins.get("lsp").state == "started"
