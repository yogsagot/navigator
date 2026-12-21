"""The Gentoo overlay: ``packaging/gentoo/repo/`` (navigator-fm's live ebuild,
the release ebuilds' template, and python-bidi and arabic-reshaper, which
neither Gentoo nor GURU has), ``packaging/gentoo/update.sh``, which writes
the overlay for a release, and ``publish.sh``, which pushes it to its own
repository.  Checked here without Portage: the dependencies and
their floors against pyproject.toml's, the extras as optfeature hints, the
files the ebuild installs and the tests it runs, the Manifests, metadata.xml,
and update.sh on a tarball of its own.  The CI's packages workflow emerges it
(``packaging/gentoo/local-build.sh``)."""

from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import tarfile
import tomllib
import xml.etree.ElementTree as ElementTree
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT / "packaging" / "gentoo" / "repo"
LIVE = REPO / "app-misc" / "navigator-fm" / "navigator-fm-9999.ebuild"
UPDATE = ROOT / "packaging" / "gentoo" / "update.sh"

#: pyproject.toml's dependencies by the names Gentoo packages them under.
GENTOO_NAMES = {
    "pyte": "dev-python/pyte",
    "pygments": "dev-python/pygments",
    "watchdog": "dev-python/watchdog",
    "markdown-it-py": "dev-python/markdown-it-py",
    "python-bidi": "dev-python/python-bidi",
    "arabic-reshaper": "dev-python/arabic-reshaper",
    "pyyaml": "dev-python/pyyaml",
    "paramiko": "dev-python/paramiko",
    "keyring": "dev-python/keyring",
    "pillow": "dev-python/pillow",
}


def _project() -> dict:
    return tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]


def _floors(requirements: list[str]) -> dict[str, str]:
    """Each requirement's name and its ``>=`` floor."""
    out = {}
    for requirement in requirements:
        name = re.split(r"[<>=!~\[; ]", requirement, maxsplit=1)[0].lower()
        floor = re.search(r">=\s*([0-9.]+)", requirement)
        out[name] = floor.group(1) if floor else ""
    return out


def _ebuilds() -> list[Path]:
    return sorted(REPO.glob("*/*/*.ebuild"))


def test_every_dependency_is_in_rdepend_with_pyproject_floor():
    rdepend = LIVE.read_text().split('RDEPEND="', 1)[1].split('"', 1)[0]
    atoms = dict(re.findall(r">=(\S+?)-([0-9][0-9.]*)\[\$\{PYTHON_USEDEP\}\]", rdepend))
    floors = _floors(_project()["dependencies"])
    unknown = floors.keys() - GENTOO_NAMES.keys()
    assert not unknown, f"name the Gentoo package of {sorted(unknown)} in GENTOO_NAMES and the ebuild"
    for name, floor in floors.items():
        assert atoms.get(GENTOO_NAMES[name]) == floor, (name, floor, atoms)


def test_every_extra_is_an_optfeature():
    text = LIVE.read_text()
    for extra in _project()["optional-dependencies"].values():
        for name in _floors(extra):
            if name in GENTOO_NAMES:
                assert re.search(rf'optfeature "[^"]+" {GENTOO_NAMES[name]}$', text, re.MULTILINE), name


def test_every_ebuild_has_gentoo_header_and_the_same_pythons():
    requires = re.search(r">=\s*3\.(\d+)", _project()["requires-python"]).group(1)
    for ebuild in _ebuilds():
        lines = ebuild.read_text().splitlines()
        assert re.fullmatch(r"# Copyright (\d{4}-)?\d{4} Gentoo Authors", lines[0]), ebuild
        assert lines[1] == "# Distributed under the terms of the GNU General Public License v2", ebuild
        assert "EAPI=8" in lines, ebuild
        compat = re.search(r"^PYTHON_COMPAT=\( python3_\{(\d+)\.\.(\d+)\} \)$", ebuild.read_text(), re.MULTILINE)
        assert compat and compat.group(1) == requires, ebuild


def test_every_file_the_ebuild_installs_and_tests_is_in_the_repository():
    text = LIVE.read_text()
    paths = re.findall(r"(packaging/share/[\w./-]+\.\w+)", text) + re.findall(r"(tests/test_\w+\.py)", text)
    assert len(paths) >= 8
    for path in paths:
        assert (ROOT / path).is_file(), path


def test_dependency_manifests_name_what_their_ebuilds_fetch():
    for package, distfile in (("python-bidi", "python-bidi-0.4.2.tar.gz"),
                              ("arabic-reshaper", "arabic_reshaper-3.1.0.tar.gz")):
        directory = REPO / "dev-python" / package
        (ebuild,) = directory.glob("*.ebuild")
        version = ebuild.stem.rsplit("-", 1)[1]
        assert version in distfile
        lines = (directory / "Manifest").read_text().splitlines()
        # The distfile, and its PyPI provenance where the ebuild verifies one.
        wanted = [distfile] + ([f"{distfile}.provenance"] if "PYPI_VERIFY_REPO=" in ebuild.read_text() else [])
        assert [line.split()[1] for line in lines] == wanted, package
        for line in lines:
            assert re.fullmatch(r"DIST \S+ \d+ BLAKE2B [0-9a-f]{128} SHA512 [0-9a-f]{128}", line), line
        # The packaged version satisfies navigator-fm's floor.
        floor = _floors(_project()["dependencies"])[package]
        assert tuple(map(int, version.split("."))) >= tuple(map(int, floor.split("."))), package


def test_metadata_parses_and_names_a_maintainer():
    for metadata in sorted(REPO.glob("*/*/metadata.xml")):
        root = ElementTree.parse(metadata).getroot()
        assert root.tag == "pkgmetadata"
        assert root.find("maintainer/email") is not None, metadata
    assert (REPO / "profiles" / "repo_name").read_text().strip() == "navigator-fm"


def _tarball(path: Path, top: str) -> Path:
    (path.parent / top).mkdir()
    (path.parent / top / "README.md").write_text("x\n")
    with tarfile.open(path, "w:gz") as archive:
        archive.add(path.parent / top, arcname=top)
    return path


def _update(tmp_path: Path, version: str, tarball: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", str(UPDATE), version, str(tarball)],
                          env={"OUT": str(tmp_path / "overlay"), "PYTHON": sys.executable, "PATH": "/usr/bin:/bin"},
                          capture_output=True, text=True)


@pytest.mark.skipif(not shutil.which("bash"), reason="bash is not installed")
def test_update_writes_the_release_ebuild_and_its_manifest(tmp_path):
    tarball = _tarball(tmp_path / "source.tar.gz", "navigator-9.8.7")
    done = _update(tmp_path, "9.8.7", tarball)
    assert done.returncode == 0, done.stderr
    package = tmp_path / "overlay" / "app-misc" / "navigator-fm"
    assert (package / "navigator-fm-9.8.7.ebuild").read_text() == LIVE.read_text()
    assert (package / "navigator-fm-9999.ebuild").exists()
    data = tarball.read_bytes()
    assert (package / "Manifest").read_text() == (
        f"DIST navigator-fm-9.8.7.gh.tar.gz {len(data)} BLAKE2B {hashlib.blake2b(data).hexdigest()} "
        f"SHA512 {hashlib.sha512(data).hexdigest()}\n")
    assert (tmp_path / "overlay" / "dev-python" / "python-bidi" / "Manifest").exists()


@pytest.mark.skipif(not shutil.which("bash"), reason="bash is not installed")
@pytest.mark.parametrize("version", ["9.8.7", "0.1.0a1"])
def test_update_refuses_another_version_or_an_unmapped_one(tmp_path, version):
    top = "navigator-1.0.0" if version == "9.8.7" else f"navigator-{version}"
    done = _update(tmp_path, version, _tarball(tmp_path / "source.tar.gz", top))
    assert done.returncode != 0 and done.stderr
    assert not (tmp_path / "overlay").exists()


def test_every_helper_the_ebuild_calls_comes_from_an_eclass_it_inherits():
    # A helper whose eclass is missing is only a QA notice, "command not
    # found", and the file it installs is silently left out (the first CI run
    # lost the desktop entry and the icon that way).
    text = LIVE.read_text()
    inherited = set(re.search(r"^inherit (.+)$", text, re.MULTILINE).group(1).split())
    for helpers, eclass in ((("domenu", "doicon", "newicon", "make_desktop_entry"), "desktop"),
                            (("optfeature",), "optfeature"), (("xdg_pkg_postinst",), "xdg")):
        if any(re.search(rf"^\s+{helper}\b", text, re.MULTILINE) for helper in helpers):
            assert eclass in inherited, eclass


@pytest.mark.skipif(not (shutil.which("bash") and shutil.which("git")), reason="bash or git is not installed")
def test_publish_makes_the_overlay_the_whole_of_its_repository(tmp_path):
    # The first release pushes into an empty repository; a second run of the
    # same release finds nothing to commit.
    remote = tmp_path / "remote.git"
    subprocess.run(["git", "init", "--quiet", "--bare", str(remote)], check=True)
    tarball = _tarball(tmp_path / "source.tar.gz", "navigator-9.8.7")
    env = {"OVERLAY_URL": str(remote), "PYTHON": sys.executable, "PATH": "/usr/bin:/bin",
           "HOME": str(tmp_path)}
    for message in ("pushed", "already holds"):
        done = subprocess.run(["bash", str(ROOT / "packaging" / "gentoo" / "publish.sh"), "9.8.7", str(tarball)],
                              env=env, capture_output=True, text=True)
        assert done.returncode == 0, done.stderr
        assert message in done.stdout
    listed = subprocess.run(["git", "--git-dir", str(remote), "ls-tree", "-r", "--name-only", "master"],
                            capture_output=True, text=True, check=True).stdout.split()
    assert "profiles/repo_name" in listed and "README.md" in listed
    assert "app-misc/navigator-fm/navigator-fm-9.8.7.ebuild" in listed
    assert "app-misc/navigator-fm/Manifest" in listed
    log = subprocess.run(["git", "--git-dir", str(remote), "log", "--format=%s", "master"],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    assert log == ["app-misc/navigator-fm: 9.8.7"]


@pytest.mark.skipif(not (shutil.which("bash") and shutil.which("git")), reason="bash or git is not installed")
def test_publish_without_a_version_pushes_the_live_ebuild_alone(tmp_path):
    remote = tmp_path / "remote.git"
    subprocess.run(["git", "init", "--quiet", "--bare", str(remote)], check=True)
    done = subprocess.run(["bash", str(ROOT / "packaging" / "gentoo" / "publish.sh")],
                          env={"OVERLAY_URL": str(remote), "PATH": "/usr/bin:/bin", "HOME": str(tmp_path)},
                          capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    listed = subprocess.run(["git", "--git-dir", str(remote), "ls-tree", "-r", "--name-only", "master"],
                            capture_output=True, text=True, check=True).stdout.split()
    package = sorted(name for name in listed if name.startswith("app-misc/navigator-fm/"))
    assert package == ["app-misc/navigator-fm/metadata.xml", "app-misc/navigator-fm/navigator-fm-9999.ebuild"]
