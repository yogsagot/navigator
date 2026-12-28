"""The classic snap: ``build-aux/snap/snapcraft.yaml`` and ``packaging/snap/nav``.
Checked without snapcraft (packages.yml builds it): classic confinement, the
part building the AppImage's tree, the files it names, and the launcher's
command line."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
SNAPCRAFT = ROOT / "build-aux" / "snap" / "snapcraft.yaml"
LAUNCHER = ROOT / "packaging" / "snap" / "nav"


def _project() -> dict:
    return yaml.safe_load(SNAPCRAFT.read_text())


def test_the_snap_is_classic_on_core24_for_both_architectures():
    project = _project()
    assert project["confinement"] == "classic" and project["base"] == "core24"
    assert set(project["platforms"]) == {"amd64", "arm64"}
    assert project["apps"]["navigator-fm"]["command"] == "bin/nav"


def test_the_part_is_the_appimage_tree_and_installs_the_launcher():
    build = _project()["parts"]["navigator"]["override-build"]
    assert 'packaging/appimage/build.sh "$arch" --appdir-only "$CRAFT_PART_INSTALL"' in build
    assert "packaging/snap/nav" in build and LAUNCHER.is_file() and os.access(LAUNCHER, os.X_OK)
    # The desktop file and metainfo it names are the ones build.sh installs.
    for path in (_project()["apps"]["navigator-fm"]["desktop"], *_project()["parts"]["navigator"]["parse-info"]):
        assert (ROOT / "packaging" / "share" / Path(path).relative_to("usr/share")).is_file(), path


def test_the_desktop_rewrite_matches_the_desktop_file():
    desktop = (ROOT / "packaging/share/applications/org.navigatorfm.Navigator.desktop").read_text()
    assert re.search(r"^Exec=nav ", desktop, re.M) and re.search(r"^TryExec=", desktop, re.M)


@pytest.mark.skipif(not shutil.which("sh"), reason="sh is not installed")
def test_the_launcher_runs_the_snaps_interpreter_with_its_tree(tmp_path):
    python = tmp_path / "opt" / "python3.12" / "bin" / "python3.12"
    python.parent.mkdir(parents=True)
    python.write_text('#!/bin/sh\nfor a in "$@"; do printf "%s\\n" "$a"; done\n')
    python.chmod(0o755)
    done = subprocess.run([str(LAUNCHER), "--version"], capture_output=True, text=True, check=True,
                          env={"SNAP": str(tmp_path), "PATH": os.environ.get("PATH", "/usr/bin:/bin")})
    lines = done.stdout.splitlines()
    assert lines[:2] == ["-sP", "-c"]
    assert lines[-2:] == [f"{tmp_path}/usr/lib/navigator-fm", "--version"]
