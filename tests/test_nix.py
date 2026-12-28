"""nixpkgs' navigator-fm: ``packaging/nix/package.nix``, the template,
``packaging/nix/update.sh``, which writes the published copy for a release, and
``packaging/nix/nar_hash.py``, which hashes the tag's tarball as
``fetchFromGitHub`` does.  Checked here without Nix: the dependencies against
pyproject.toml's, the files the package installs and the tests it runs, the
NAR hash of a small tree, and update.sh on a tarball of its own.

nar_hash.py was checked once against a hash nixpkgs publishes: python-bidi's
v0.6.11 tag hashes to ``sha256-sDr/i7MC3aNAzl/+cDbstS5QBdQqVtaLlG09qsl7krU=``,
the ``hash`` in nixpkgs' pkgs/development/python-modules/python-bidi/default.nix.
To repeat it, download
https://github.com/MeirKriheli/python-bidi/archive/refs/tags/v0.6.11.tar.gz and
run ``python3 packaging/nix/nar_hash.py`` on it."""

from __future__ import annotations

import io
import re
import shutil
import subprocess
import sys
import tarfile
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "packaging" / "nix" / "package.nix"
UPDATE = ROOT / "packaging" / "nix" / "update.sh"
sys.path.insert(0, str(ROOT / "packaging" / "nix"))

from nar_hash import nar_hash  # noqa: E402

#: pyproject.toml's dependencies by the names nixpkgs' python3Packages has them under.
NIX_NAMES = {
    "pyte": "pyte",
    "pygments": "pygments",
    "watchdog": "watchdog",
    "markdown-it-py": "markdown-it-py",
    "python-bidi": "python-bidi",
    "arabic-reshaper": "arabic-reshaper",
    "pyyaml": "pyyaml",
    "paramiko": "paramiko",
    "keyring": "keyring",
    "pillow": "pillow",
}

#: The optional extras, by the argument that turns each on.
EXTRAS = {"sftp": "withSftp", "keyring": "withKeyring", "images": "withImages"}


def _names(requirements: list[str]) -> set[str]:
    return {re.split(r"[<>=!~\[; ]", requirement, maxsplit=1)[0].lower() for requirement in requirements}


def _dependencies() -> str:
    """The text of the library's ``dependencies = ...;``."""
    return PACKAGE.read_text().split("dependencies =", 1)[1].split("\n\n", 1)[0]


def test_every_dependency_of_navigator_is_a_dependency_of_the_package():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    wanted = _names(project["dependencies"])
    unknown = wanted - NIX_NAMES.keys()
    assert not unknown, f"name the nixpkgs package of {sorted(unknown)} in NIX_NAMES and package.nix"
    always = _dependencies().split("[", 1)[1].split("]", 1)[0]
    assert {NIX_NAMES[name] for name in wanted} <= set(always.split())


def test_every_extra_is_behind_its_own_argument():
    extras = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["optional-dependencies"]
    text = _dependencies()
    for extra, argument in EXTRAS.items():
        names = " ".join(NIX_NAMES[name] for name in sorted(_names(extras[extra])))
        assert f"lib.optionals {argument} [ {names} ]" in text, extra
        assert f"{argument} ? true," in PACKAGE.read_text(), argument


def test_every_file_the_package_installs_and_tests_is_in_the_repository():
    text = PACKAGE.read_text()
    paths = re.findall(r"install -Dm644 (\S+)", text) + re.findall(r"installManPage (\S+)", text)
    paths += re.findall(r'"(tests/\S+\.py)"', text)
    assert len(paths) >= 8
    for path in paths:
        assert (ROOT / path).is_file(), path


def test_nav_runs_the_environment_interpreter_isolated_from_the_working_directory():
    text = PACKAGE.read_text()
    assert 'exec ${env.interpreter} -sP -m navigator "\\$@"' in text
    # The environment must set no variable the console would hand on.
    assert "permitUserSite = true;" in text


def _tree_tarball(path: Path, top: str) -> Path:
    """A tarball of a small tree with a directory, an executable and a symbolic link."""
    def add(archive: tarfile.TarFile, name: str, kind: bytes, data: bytes = b"", mode: int = 0o644,
            target: str = "") -> None:
        info = tarfile.TarInfo(f"{top}/{name}" if name else top)
        info.type, info.mode, info.linkname, info.size = kind, mode, target, len(data)
        archive.addfile(info, io.BytesIO(data) if data else None)

    with tarfile.open(path, "w:gz") as archive:
        add(archive, "", tarfile.DIRTYPE, mode=0o755)
        add(archive, "README.md", tarfile.REGTYPE, b"x\n")
        add(archive, "bin", tarfile.DIRTYPE, mode=0o755)
        add(archive, "bin/run", tarfile.REGTYPE, b"#!/bin/sh\n", mode=0o755)
        add(archive, "empty", tarfile.DIRTYPE, mode=0o755)
        add(archive, "link", tarfile.SYMTYPE, target="README.md")
    return path


def test_nar_hash_of_a_small_tree(tmp_path):
    # Pinned when nar_hash.py agreed with nixpkgs on python-bidi (module docstring).
    assert nar_hash(str(_tree_tarball(tmp_path / "t.tar.gz", "navigator-1.0"))) == \
        "sha256-zohJ06SZcZiW8TZlwIrBamHpnkDT4HjFAj7PP5v1Q/s="


def test_nar_hash_sees_the_executable_bit_and_not_the_top_directory_name(tmp_path):
    one = nar_hash(str(_tree_tarball(tmp_path / "one.tar.gz", "navigator-1.0")))
    assert nar_hash(str(_tree_tarball(tmp_path / "two.tar.gz", "something-else"))) == one
    with tarfile.open(tmp_path / "three.tar.gz", "w:gz") as archive:
        info = tarfile.TarInfo("top/run")
        info.size, info.mode = 10, 0o644
        archive.addfile(info, io.BytesIO(b"#!/bin/sh\n"))
    with tarfile.open(tmp_path / "four.tar.gz", "w:gz") as archive:
        info = tarfile.TarInfo("top/run")
        info.size, info.mode = 10, 0o755
        archive.addfile(info, io.BytesIO(b"#!/bin/sh\n"))
    assert nar_hash(str(tmp_path / "three.tar.gz")) != nar_hash(str(tmp_path / "four.tar.gz"))


@pytest.mark.skipif(not shutil.which("bash"), reason="bash is not installed")
def test_update_writes_the_published_package(tmp_path):
    tarball = _tree_tarball(tmp_path / "source.tar.gz", "navigator-9.8.7")
    out = tmp_path / "nix"
    subprocess.run(["bash", str(UPDATE), "9.8.7", str(tarball)],
                   env={"OUT": str(out), "PYTHON": sys.executable, "PATH": "/usr/bin:/bin"},
                   check=True, capture_output=True, text=True)
    published = (out / "package.nix").read_text()
    assert '  version = "9.8.7";\n' in published
    assert f'hash = "{nar_hash(str(tarball))}";' in published and "fakeHash" not in published
    assert "    maintainers = with lib.maintainers; [ yogsagot ];\n" in published
    # Otherwise the template, less its first paragraph (about this repository).
    text = PACKAGE.read_text()
    template = re.search(r'^  version = "(.*)";$', text, re.M).group(1)
    assert published.replace('"9.8.7"', f'"{template}"', 1).replace(
        f'"{nar_hash(str(tarball))}"', "lib.fakeHash").replace(
        "with lib.maintainers; [ yogsagot ]", "[ ]") == text.split("\n#\n", 1)[1]
    assert published.startswith("# Why not one buildPythonApplication")


@pytest.mark.skipif(not shutil.which("bash"), reason="bash is not installed")
def test_update_refuses_a_tarball_of_another_version(tmp_path):
    tarball = _tree_tarball(tmp_path / "source.tar.gz", "navigator-1.0.0")
    done = subprocess.run(["bash", str(UPDATE), "9.8.7", str(tarball)],
                          env={"OUT": str(tmp_path / "nix"), "PYTHON": sys.executable, "PATH": "/usr/bin:/bin"},
                          capture_output=True, text=True)
    assert done.returncode != 0 and "navigator-1.0.0" in done.stderr
    assert not (tmp_path / "nix" / "package.nix").exists()
