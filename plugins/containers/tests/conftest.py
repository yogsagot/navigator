"""The containers plugin's tests: run from Navigator's repository root (``pytest plugins/containers/tests``)
or from ``plugins/containers``.  ``docker``, ``podman`` and ``adb`` are stood in for by ``fake_engine.py`` on
``PATH`` (``fake_engines``), which runs what it is given on this machine."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_containers"
FAKE = Path(__file__).with_name("fake_engine.py")
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture(autouse=True)
def _no_android_sdk(monkeypatch):
    """No test finds the developer's own Android SDK (``~/Android/Sdk``): adb
    is the fake on ``PATH`` or missing.  A test of the SDK lookup puts
    ``adb.sdk_dirs`` back (``adb.SDK_DIRS``)."""
    from navigator_plugin_containers import adb

    monkeypatch.setattr(adb, "sdk_dirs", lambda: [])


@pytest.fixture
def schemes():
    """``docker``, ``podman`` and ``adb`` spoken without the plugin loaded, as the plugin speaks them."""
    from navigator.lib.drives import sessions

    from navigator_plugin_containers import register_schemes

    register_schemes(sessions.register_scheme)
    yield
    sessions.SESSIONS.close_all()
    for scheme in ("docker", "podman", "adb"):
        sessions.unregister_scheme(scheme)


@pytest.fixture
def fake_engines(tmp_path, monkeypatch):
    """``docker``, ``podman`` and ``adb`` on ``PATH``, all the fake; its
    state directory, where ``containers.json`` and ``devices.json`` say
    what exists."""
    bin_dir = tmp_path / "fake-bin"
    bin_dir.mkdir()
    state = tmp_path / "fake-state"
    state.mkdir()
    for name in ("docker", "podman", "adb"):
        script = bin_dir / name
        script.write_text(f'#!/bin/sh\nFAKE_ENGINE_NAME={name} exec "{sys.executable}" "{FAKE}" "$@"\n')
        script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_ENGINE_STATE", str(state))
    (state / "containers.json").write_text(json.dumps([
        {"name": "Box", "image": "alpine:3", "running": True, "workdir": str(tmp_path)},
        {"name": "stopped", "image": "alpine:3", "running": False},
    ]))
    (state / "devices.json").write_text(json.dumps([
        {"serial": "R58M123ABC", "state": "device", "model": "Pixel_7"},
        {"serial": "LOCKED1", "state": "unauthorized", "model": ""},
    ]))
    return state
