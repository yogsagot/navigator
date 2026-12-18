"""navigator-fm's COPR: the three specs in ``packaging/copr/`` and
``srpm.sh``, which COPR's make_srpm method runs through ``.copr/Makefile``.
rpmbuild is not needed here: srpm.sh's preparation runs with
``NAV_SRPM_PREPARE_ONLY=1``, and the specs are read as text."""

from __future__ import annotations

import re
import shutil
import subprocess
import tarfile
import tomllib
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.version import Version

import navigator

ROOT = Path(__file__).resolve().parent.parent
COPR = ROOT / "packaging" / "copr"


def _field(spec: Path, name: str) -> str:
    return re.search(rf"^{name}:\s*(\S+)", spec.read_text(), re.MULTILINE).group(1)


def test_the_copr_builds_versions_navigator_accepts():
    """python-bidi and arabic-reshaper come from this COPR project: the
    versions its specs build must satisfy pyproject.toml's requirements."""
    requirements = {Requirement(text).name.lower(): Requirement(text)
                    for text in tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["dependencies"]}
    for spec, name in (("python-bidi.spec", "python-bidi"), ("python-arabic-reshaper.spec", "arabic-reshaper")):
        version = Version(_field(COPR / spec, "Version"))
        assert requirements[name].specifier.contains(version), (spec, version, requirements[name])


def test_every_file_the_spec_installs_or_tests_is_in_the_repository():
    text = (COPR / "navigator-fm.spec").read_text()
    paths = re.findall(r"\b(packaging/share/\S+|tests/test_\w+\.py)", text)
    assert paths
    for path in paths:
        assert (ROOT / path).is_file(), path


@pytest.mark.skipif(not shutil.which("git") or not (ROOT / ".git").exists(), reason="needs a git checkout")
def test_srpm_prepares_the_commit_with_the_package_s_version(tmp_path):
    done = subprocess.run(["make", "-f", ".copr/Makefile", "srpm", f"outdir={tmp_path}",
                           "spec=packaging/copr/navigator-fm.spec"], cwd=ROOT, capture_output=True, text=True,
                          env={"PATH": "/usr/bin:/bin", "NAV_SRPM_PREPARE_ONLY": "1"})
    assert done.returncode == 0, done.stderr
    version = navigator.__version__
    spec = (tmp_path / "navigator-fm.spec").read_text()
    assert re.search(rf"^Version:\s+{re.escape(version)}$", spec, re.MULTILINE)
    release = re.search(r"^Release:\s+(\S+)%\{\?dist\}$", spec, re.MULTILINE).group(1)
    # 1 on the release tag; otherwise below it, naming the commit.
    assert release == "1" or re.fullmatch(r"0\.\d+\.git[0-9a-f]{12}", release), release
    with tarfile.open(tmp_path / f"navigator-{version}.tar.gz") as archive:
        names = archive.getnames()
    assert f"navigator-{version}/pyproject.toml" in names
    assert f"navigator-{version}/packaging/share/man/nav.1" in names
