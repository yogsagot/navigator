"""The projects plugin's tests: run from Navigator's repository root (``pytest plugins/projects/tests``) or from
``plugins/projects``.  Every test runs in a ``Sandbox`` of its own; ``navigator()`` is Navigator with the plugin
loaded."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_projects"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, LISTED, FakeTerminal, Sandbox, Until, plugin_app, run_app, settle  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_projects")

#: The first step of a run with the plugin: started.
STARTED = Until(lambda app: app.plugins.get("projects").state == "started")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's -- a sandbox beside, never inside, ``tmp_path``."""
    from navigator import settings

    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        # As Navigator's own suite has it: F2 writes at once, panels in the simple view.
        settings.SETTINGS.confirmations.save = False
        settings.SETTINGS.panel_defaults.view_mode = "simple"
        yield


def navigator(where: Path, size: tuple[int, int] = (80, 24)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered (begin a run with
    :data:`STARTED`)."""
    return plugin_app(PACKAGE, size=size, directory=where)
