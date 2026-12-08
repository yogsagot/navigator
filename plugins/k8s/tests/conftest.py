"""The k8s plugin's tests: run from Navigator's repository root (``pytest plugins/k8s/tests``)
or from ``plugins/k8s``.  ``kubectl`` is stood in for by ``fake_kubectl.py`` on ``PATH``, serving
a temporary tree of namespaces, pods and containers whose ``exec`` runs the drive's own scripts here."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_k8s"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def cluster(tmp_path, monkeypatch):
    """The fake cluster's root (namespaces default and kube-system) and the log of kubectl's calls."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    script = bin_dir / "kubectl"
    script.write_text(f"#!/bin/sh\nexec {sys.executable} {HERE / 'fake_kubectl.py'} \"$@\"\n")
    script.chmod(0o755)
    root = tmp_path / "cluster"
    app = root / "default" / "web-1" / "app"
    (app / "etc").mkdir(parents=True)
    (app / "etc" / "hosts").write_text("127.0.0.1 localhost\n")
    (app / "srv").mkdir()
    (root / "default" / "web-1" / "sidecar").mkdir(parents=True)
    (root / "default" / "batch-1" / "job").mkdir(parents=True)
    (root / "default" / "batch-1" / ".pending").write_text("")
    (root / "kube-system").mkdir()
    log = tmp_path / "log.jsonl"
    log.touch()
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    monkeypatch.setenv("FAKE_K8S", str(root))
    monkeypatch.setenv("FAKE_LOG", str(log))
    return root, lambda: [json.loads(line) for line in log.read_text().splitlines()]
