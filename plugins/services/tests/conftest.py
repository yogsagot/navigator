"""The services plugin's tests: run from Navigator's repository root (``pytest plugins/services/tests``) or from
``plugins/services``.  Every test runs in a ``Sandbox`` of its own, with ``[plugin_services]`` registered as the
plugin registers it; ``navigator()`` is Navigator with the plugin loaded, handed what the test set there."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_services"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, LISTED, FakeTerminal, Sandbox, Until, plugin_app, run_app, settle  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_services")

#: The first step of a run with the plugin: started.
STARTED = Until(lambda app: app.plugins.get("services").state == "started")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's -- a sandbox beside, never inside, ``tmp_path`` -- and
    the plugin's settings section there, for a test to set before Navigator starts."""
    from navigator import settings

    from navigator_plugin_services.settings import ServicesData

    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        # As Navigator's own suite has it: F2 writes at once, panels in the simple view.
        settings.SETTINGS.confirmations.save = False
        settings.SETTINGS.panel_defaults.view_mode = "simple"
        settings.register_section(ServicesData)
        yield
        settings.unregister_section(ServicesData)


def navigator(where: Path, size: tuple[int, int] = (80, 24)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered -- its section
    handed over with what the test set in it (begin a run with :data:`STARTED`)."""
    from navigator import settings

    from navigator_plugin_services.settings import ServicesData

    settings.unregister_section(ServicesData)
    return plugin_app(PACKAGE, size=size, directory=where)


@pytest.fixture(autouse=True)
def root_side_stands_still(monkeypatch):
    """Navigator's root helper's copy (``navigator.lib.system.rootservices``) runs nothing here: its ops are
    Navigator's own tests' (``tests/test_rootservices.py``), and a real ``systemctl`` would ask for a password."""
    from navigator.lib.system.rootservices import common

    def refuse(argv, timeout=common.TIMEOUT):
        raise AssertionError(f"a test ran a real command through the root side: {argv}")

    monkeypatch.setattr(common, "run", refuse)


#: What a test must never run for real: a service manager acting, or asking polkit for a password.
REAL = frozenset({"systemctl", "journalctl", "rc-service", "rc-update", "rc-status", "sv", "service", "update-rc.d",
                  "chkconfig", "pkexec", "sudo"})


@pytest.fixture(autouse=True)
def no_service_manager(monkeypatch):
    """The plugin's own ``common.run`` refuses the service managers' programs: a test stands in for them."""
    import os

    from navigator_plugin_services.services import common

    real_run = common.run

    def guarded(argv, *args, **kwargs):
        if os.path.basename(argv[0]) in REAL:
            raise AssertionError(f"a test ran a real service manager: {argv}")
        return real_run(argv, *args, **kwargs)

    monkeypatch.setattr(common, "run", guarded)

