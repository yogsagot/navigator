"""The s3 plugin's tests: run from Navigator's repository root (``pytest plugins/s3/tests``) or from
``plugins/s3``.  The drive's tests talk to moto's S3 server in a thread (``moto[server]``, in Navigator's
``requirements-dev.txt``); without moto or boto3 they are skipped."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_s3"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

from navigator.testing import FakeTerminal, Until, run_app  # noqa: E402,F401 -- what the tests import from here


@pytest.fixture
def schemes():
    """``s3`` and ``s3+http`` spoken without the plugin loaded, as the plugin speaks them."""
    from navigator.lib.drives import sessions

    from navigator_plugin_s3 import PLAIN, SECURE, register_schemes

    register_schemes(sessions.register_scheme)
    yield
    sessions.SESSIONS.close_all()
    for scheme in (SECURE, PLAIN):
        sessions.unregister_scheme(scheme)
