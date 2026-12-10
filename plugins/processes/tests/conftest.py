"""The processes plugin's tests: run from Navigator's repository root (``pytest plugins/processes/tests``) or from
``plugins/processes``.  Every test runs in a ``Sandbox`` of its own, with ``[plugin_processes]`` registered as the
plugin registers it; ``navigator()`` is Navigator with the plugin loaded, handed what the test set there."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_processes"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, LISTED, FakeTerminal, Sandbox, Until, plugin_app, run_app, settle  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_processes")

#: The first step of a run with the plugin: started.
STARTED = Until(lambda app: app.plugins.get("processes").state == "started")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's -- a sandbox beside, never inside, ``tmp_path`` -- and
    the plugin's settings section there, for a test to set before Navigator starts."""
    from navigator import settings

    from navigator_plugin_processes.settings import ProcessesData

    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        # As Navigator's own suite has it: F2 writes at once, panels in the simple view.
        settings.SETTINGS.confirmations.save = False
        settings.SETTINGS.panel_defaults.view_mode = "simple"
        settings.register_section(ProcessesData)
        yield
        settings.unregister_section(ProcessesData)


def navigator(where: Path, size: tuple[int, int] = (80, 24)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered -- its section
    handed over with what the test set in it (begin a run with :data:`STARTED`)."""
    from navigator import settings

    from navigator_plugin_processes.settings import ProcessesData

    settings.unregister_section(ProcessesData)
    return plugin_app(PACKAGE, size=size, directory=where)
