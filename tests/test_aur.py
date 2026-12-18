"""The AUR's navigator-fm: ``packaging/aur/PKGBUILD``, the template, and
``packaging/aur/update.sh``, which writes the published PKGBUILD and
``.SRCINFO`` for a release.  Checked here without pacman: the dependencies
against pyproject.toml's, the files package() installs, and update.sh on a
small tarball of its own."""

from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import tarfile
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PKGBUILD = ROOT / "packaging" / "aur" / "PKGBUILD"
UPDATE = ROOT / "packaging" / "aur" / "update.sh"

#: pyproject.toml's dependencies by the names Arch packages them under.
ARCH_NAMES = {
    "pyte": "python-pyte",
    "pygments": "python-pygments",
    "watchdog": "python-watchdog",
    "markdown-it-py": "python-markdown-it-py",
    "python-bidi": "python-bidi",
    "arabic-reshaper": "python-arabic-reshaper",
    "pyyaml": "python-yaml",
}

pytestmark = pytest.mark.skipif(not shutil.which("bash"), reason="bash is not installed")


def _array(name: str) -> list[str]:
    """One of the PKGBUILD's arrays, as bash reads it."""
    done = subprocess.run(["bash", "-c", f'source "$1"; printf "%s\\n" "${{{name}[@]}}"', "_", str(PKGBUILD)],
                          capture_output=True, text=True, check=True)
    return done.stdout.splitlines()


def test_every_dependency_of_navigator_is_a_dependency_of_the_package():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    wanted = {re.split(r"[<>=!~\[; ]", requirement, maxsplit=1)[0].lower()
              for requirement in project["dependencies"]}
    unknown = wanted - ARCH_NAMES.keys()
    assert not unknown, f"name the Arch package of {sorted(unknown)} in ARCH_NAMES and the PKGBUILD"
    assert {ARCH_NAMES[name] for name in wanted} <= set(_array("depends"))


def test_every_file_package_installs_is_in_the_repository():
    body = PKGBUILD.read_text().split("package() {", 1)[1]
    paths = re.findall(r"install -Dm644 (\S+)", body)
    assert paths
    for path in paths:
        assert (ROOT / path).is_file(), path


def _tarball(tmp_path: Path, top: str) -> Path:
    (tmp_path / top).mkdir()
    (tmp_path / top / "README.md").write_text("x\n")
    path = tmp_path / "source.tar.gz"
    with tarfile.open(path, "w:gz") as archive:
        archive.add(tmp_path / top, arcname=top)
    return path


def test_update_writes_the_published_pkgbuild_and_srcinfo(tmp_path):
    tarball = _tarball(tmp_path, "navigator-9.8.7")
    out = tmp_path / "aur"
    subprocess.run(["bash", str(UPDATE), "9.8.7", str(tarball)], env={"OUT": str(out), "PKGREL": "2",
                   "PATH": "/usr/bin:/bin"}, check=True, capture_output=True, text=True)
    digest = hashlib.sha256(tarball.read_bytes()).hexdigest()
    published = (out / "PKGBUILD").read_text()
    assert "pkgver=9.8.7\n" in published and "pkgrel=2\n" in published
    assert f"sha256sums=('{digest}')" in published and "SKIP" not in published
    srcinfo = (out / ".SRCINFO").read_text()
    assert srcinfo.startswith("pkgbase = navigator-fm\n") and srcinfo.endswith("\npkgname = navigator-fm\n")
    for line in ("\tpkgver = 9.8.7", "\tpkgrel = 2", f"\tsha256sums = {digest}", "\tconflicts = nav",
                 "\tdepends = python-bidi", "\toptdepends = 7zip: 7z and rar archives",
                 "\tsource = navigator-fm-9.8.7.tar.gz::"
                 "https://github.com/yogsagot/navigator/archive/refs/tags/v9.8.7.tar.gz"):
        assert line + "\n" in srcinfo, line


def test_update_refuses_a_tarball_of_another_version(tmp_path):
    tarball = _tarball(tmp_path, "navigator-1.0.0")
    done = subprocess.run(["bash", str(UPDATE), "9.8.7", str(tarball)],
                          env={"OUT": str(tmp_path / "aur"), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True)
    assert done.returncode != 0 and "navigator-1.0.0" in done.stderr
    assert not (tmp_path / "aur" / "PKGBUILD").exists()
