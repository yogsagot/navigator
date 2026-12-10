"""The dirsizes plugin's tests: run from Navigator's repository root (``pytest plugins/dirsizes/tests``)
or from ``plugins/dirsizes``.  Every test runs in a ``Sandbox`` of its own, outside the directory it
measures, and ``navigator()`` is Navigator with the plugin loaded."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_dirsizes"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import LISTED, Sandbox, Until, plugin_app, run_app  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_dirsizes")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``."""
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


def navigator(where: Path, size: tuple[int, int] = (80, 24)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered (started by
    ``run_app``)."""
    return plugin_app(PACKAGE, size=size, directory=where)


def started(app) -> bool:
    return app.plugins.get("dirsizes").state == "started"
