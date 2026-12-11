"""The irc plugin's tests: run from Navigator's repository root (``pytest plugins/irc/tests``) or from
``plugins/irc``.  Every test runs in a ``Sandbox`` of its own, so nothing reaches the user's settings,
database, keyring answers or data directory."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_irc"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_irc")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory, monkeypatch):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``;
    no shell started for the console."""
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield
