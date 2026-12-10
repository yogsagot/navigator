"""The rclone plugin's tests: run from Navigator's repository root (``pytest plugins/rclone/tests``) or from
``plugins/rclone``.  Every test runs in a ``Sandbox`` of its own; ``schemes`` speaks the plugin's schemes
without it loaded (the drive's own tests), ``navigator()`` is Navigator with it (the link manager's)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_rclone"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import IDLE, LISTED, FakeTerminal, Sandbox, Until, plugin_app, run_app, settle  # noqa: E402,F401

#: The first step of a run with the plugin: started.
STARTED = Until(lambda app: app.plugins.get("rclone").state == "started")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``."""
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


@pytest.fixture
def schemes():
    """The plugin's schemes spoken without the plugin loaded, as it speaks them."""
    from navigator.lib.drives import sessions

    from navigator_plugin_rclone import register_schemes

    before = set(sessions.SCHEMES)
    register_schemes(sessions.register_scheme)
    yield
    sessions.SESSIONS.close_all()
    for scheme in set(sessions.SCHEMES) - before:
        sessions.unregister_scheme(scheme)


def navigator(where: Path, size: tuple[int, int] = (100, 30)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered (begin a run with
    :data:`STARTED`)."""
    return plugin_app(PACKAGE, size=size, directory=where)
