"""The api plugin's tests: run from Navigator's repository root (``pytest plugins/api/tests``) or from
``plugins/api``.  Every test runs in a ``Sandbox`` of its own; ``fixtures/`` holds a collection laid out as
Bruno lays one out."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_api"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_api")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory, monkeypatch):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``;
    no shell started for the console."""
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


#: The collection's ``.env``: written by :func:`shop`, not kept in ``fixtures/`` -- the repository's
#: ``.gitignore`` keeps every ``.env`` out of git, so a committed one would never reach a checkout.
DOTENV = 'baseUrl=http://from-dotenv\nexport SHOP_KEY="k-123"\n# a comment\n'


@pytest.fixture
def shop(tmp_path) -> Path:
    """A copy of ``fixtures/shop``, a collection to read and change, with its ``.env``."""
    target = tmp_path / "shop"
    shutil.copytree(FIXTURES / "shop", target)
    (target / ".env").write_text(DOTENV)
    return target
