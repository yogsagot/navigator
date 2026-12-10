"""The encryption plugin's tests: run from Navigator's repository root (``pytest plugins/encryption/tests``)
or from ``plugins/encryption``.  Every test runs in a ``Sandbox`` of its own, outside the directories it
encrypts; ``navigator()`` is Navigator with the plugin loaded, ``section`` the plugin's settings without it.
Those needing gpg or age are skipped without them."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_encryption"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import FakeTerminal, Sandbox, Until, plugin_app, run_app  # noqa: E402,F401
import navml  # noqa: E402

# The tests import the package's components before the loader registers it (as it does when the plugin
# loads): their markup halves spliced in from the first import.
navml.register("navigator_plugin_encryption")

#: The first step of every run: the plugin started.
STARTED = Until(lambda app: app.plugins.get("encryption").state == "started")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``."""
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


@pytest.fixture
def section():
    """``[plugin_encryption]`` registered as the plugin registers it, for a test that has no plugin loaded."""
    from navigator import settings

    from navigator_plugin_encryption.settings import EncryptionData

    settings.register_section(EncryptionData)
    yield
    settings.unregister_section(EncryptionData)


def navigator(where: Path, size: tuple[int, int] = (80, 24)):
    """Navigator on a fake terminal of *size*, both panels on *where*, the plugin registered (started by
    ``run_app``: begin with :data:`STARTED`)."""
    return plugin_app(PACKAGE, size=size, directory=where)
