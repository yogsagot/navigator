"""The desktop entry, AppStream metadata and icon under ``packaging/share/``,
which the ``.deb`` and ``.rpm`` install (``packaging/linux/build.sh``): valid
by the freedesktop tools when they are installed, and naming one another by
the one application id."""

from __future__ import annotations

import configparser
import shutil
import subprocess
import xml.etree.ElementTree as ElementTree
from pathlib import Path

import pytest

SHARE = Path(__file__).resolve().parent.parent / "packaging" / "share"
APPLICATION_ID = "org.navigatorfm.Navigator"
DESKTOP = SHARE / "applications" / f"{APPLICATION_ID}.desktop"
METAINFO = SHARE / "metainfo" / f"{APPLICATION_ID}.metainfo.xml"
ICON = SHARE / "icons" / "hicolor" / "scalable" / "apps" / f"{APPLICATION_ID}.svg"


def test_the_three_files_name_one_another():
    entry = configparser.ConfigParser(interpolation=None)
    entry.optionxform = str
    entry.read(DESKTOP)
    section = entry["Desktop Entry"]
    assert section["Icon"] == APPLICATION_ID and ICON.exists()
    assert section["Terminal"] == "true"
    assert section["TryExec"] == "nav" and section["Exec"].split()[0] == "nav"
    component = ElementTree.parse(METAINFO).getroot()
    assert component.findtext("id") == APPLICATION_ID
    assert component.findtext("launchable") == DESKTOP.name
    assert component.findtext("provides/binary") == "nav"
    ElementTree.parse(ICON)  # well-formed


@pytest.mark.skipif(not shutil.which("desktop-file-validate"), reason="desktop-file-utils is not installed")
def test_the_desktop_entry_is_valid():
    done = subprocess.run(["desktop-file-validate", str(DESKTOP)], capture_output=True, text=True)
    assert done.returncode == 0 and not done.stdout.strip(), done.stdout + done.stderr


@pytest.mark.skipif(not shutil.which("appstreamcli"), reason="appstream is not installed")
def test_the_metainfo_is_valid():
    done = subprocess.run(["appstreamcli", "validate", "--no-net", str(METAINFO)], capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
