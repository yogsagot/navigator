"""The packages plugin's tests: run from Navigator's repository root (``pytest plugins/packages/tests``)
or from ``plugins/packages``.  Package databases are built under ``tmp_path`` in each format, the
files they list are real files there, and ``rpm`` is stood in for by a script."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_packages"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


@pytest.fixture
def dpkg(tmp_path, monkeypatch):
    """A system under ``tmp_path/root`` with a merged /usr (``bin -> usr/bin``) and its dpkg database,
    put in place of the real one: ``coreutils`` owns ``bin/ls`` (listed by its old path), ``tool`` owns
    ``usr/bin/tool`` diverted to ``tool.real`` by ``wrapper``."""
    from navigator_plugin_packages import index

    root = tmp_path / "root"
    (root / "usr" / "bin").mkdir(parents=True)
    (root / "usr" / "share" / "doc" / "coreutils").mkdir(parents=True)
    os.symlink("usr/bin", root / "bin")
    (root / "usr" / "bin" / "ls").write_text("ls")
    (root / "usr" / "bin" / "tool.real").write_text("real tool")
    (root / "usr" / "bin" / "tool").write_text("wrapper")
    (root / "usr" / "share" / "doc" / "coreutils" / "copyright").write_text("c")
    db = tmp_path / "dpkg"
    (db / "info").mkdir(parents=True)
    (db / "info" / "coreutils.list").write_text(
        f"/.\n{root}/bin\n{root}/bin/ls\n{root}/usr\n{root}/usr/share\n{root}/usr/share/doc\n"
        f"{root}/usr/share/doc/coreutils\n{root}/usr/share/doc/coreutils/copyright\n")
    (db / "info" / "tool:amd64.list").write_text(f"/.\n{root}/usr\n{root}/usr/bin\n{root}/usr/bin/tool\n")
    (db / "info" / "wrapper.list").write_text(f"/.\n{root}/usr/bin\n")
    (db / "status").write_text(
        "Package: coreutils\nStatus: install ok installed\nVersion: 9.4-3\nInstalled-Size: 7000\n\n"
        "Package: tool\nStatus: install ok installed\nArchitecture: amd64\nVersion: 1.0\nInstalled-Size: 10\n\n"
        "Package: wrapper\nStatus: install ok installed\nVersion: 2\n\n"
        "Package: gone\nStatus: deinstall ok config-files\nVersion: 1\n")
    (db / "diversions").write_text(f"{root}/usr/bin/tool\n{root}/usr/bin/tool.real\nwrapper\n")
    monkeypatch.setattr(index, "DPKG_INFO", db / "info")
    monkeypatch.setattr(index, "DPKG_STATUS", db / "status")
    monkeypatch.setattr(index, "DPKG_DIVERSIONS", db / "diversions")
    monkeypatch.setattr(index, "PACMAN_LOCAL", tmp_path / "no-pacman")
    index.forget()
    yield root, db
    index.forget()
