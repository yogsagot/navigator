"""The openSUSE Build Service's navigator-fm: ``packaging/obs/navigator-fm.spec``
and ``packaging/obs/_service``, the one file the OBS package holds (it clones
the repository and takes the spec from it).  Checked here without rpmbuild:
the dependencies and their floors against pyproject.toml's, the extras as
weak dependencies, the files installed and the tests run, and the service.
The CI's packages workflow builds the spec (``packaging/obs/local-build.sh``)."""

from __future__ import annotations

import re
import tomllib
import xml.etree.ElementTree as ElementTree
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "packaging" / "obs" / "navigator-fm.spec"
SERVICE = ROOT / "packaging" / "obs" / "_service"

#: pyproject.toml's dependencies by the names openSUSE's python3 flavour has them under.
OPENSUSE_NAMES = {
    "pyte": "python3-pyte",
    "pygments": "python3-Pygments",
    "watchdog": "python3-watchdog",
    "markdown-it-py": "python3-markdown-it-py",
    "python-bidi": "python3-python-bidi",
    "arabic-reshaper": "python3-arabic-reshaper",
    "pyyaml": "python3-PyYAML",
    "paramiko": "python3-paramiko",
    "keyring": "python3-keyring",
    "pillow": "python3-Pillow",
}


def _project() -> dict:
    return tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]


def _floors(requirements: list[str]) -> dict[str, str]:
    out = {}
    for requirement in requirements:
        name = re.split(r"[<>=!~\[; ]", requirement, maxsplit=1)[0].lower()
        floor = re.search(r">=\s*([0-9.]+)", requirement)
        out[name] = floor.group(1) if floor else ""
    return out


def _tag(tag: str) -> dict[str, str]:
    """The spec's *tag* lines: each package and its floor."""
    return dict(re.findall(rf"^{tag}:\s+(\S+)(?:\s+>=\s+(\S+))?$", SPEC.read_text(), re.MULTILINE))


def test_every_dependency_is_required_and_built_against_with_pyproject_floor():
    floors = _floors(_project()["dependencies"])
    unknown = floors.keys() - OPENSUSE_NAMES.keys()
    assert not unknown, f"name the openSUSE package of {sorted(unknown)} in OPENSUSE_NAMES and the spec"
    for tag in ("Requires", "BuildRequires"):
        listed = _tag(tag)
        for name, floor in floors.items():
            assert listed.get(OPENSUSE_NAMES[name]) == floor, (tag, name, floor)


def test_every_extra_is_a_weak_dependency():
    weak = _tag("Recommends") | _tag("Suggests")
    for extra in _project()["optional-dependencies"].values():
        for name in _floors(extra):
            if name in OPENSUSE_NAMES:
                assert OPENSUSE_NAMES[name] in weak, name


def test_every_file_the_spec_installs_and_tests_is_in_the_repository_and_packaged():
    text = SPEC.read_text()
    installed = re.findall(r"(packaging/share/[\w./-]+\.\w+)", text)
    tests = re.findall(r"(tests/test_\w+\.py)", text)
    assert len(installed) == 4 and len(tests) == 4
    for path in installed + tests:
        assert (ROOT / path).is_file(), path
    files = text.split("\n%files\n", 1)[1]
    for path in installed:
        assert Path(path).name in files, path


def test_the_version_is_a_placeholder_written_by_the_service_or_local_build():
    # set_version and local-build.sh both rewrite this one line.
    assert re.search(r"^Version:\s+0$", SPEC.read_text(), re.MULTILINE)
    assert re.search(r"^Source0:\s+navigator-%\{version\}\.tar\.gz$", SPEC.read_text(), re.MULTILINE)
    assert "%autosetup -n navigator-%{version}" in SPEC.read_text()


def test_the_service_clones_this_repository_and_takes_the_spec_from_it():
    services = ElementTree.parse(SERVICE).getroot()
    assert [service.get("name") for service in services] == ["obs_scm", "tar", "recompress", "set_version"]
    params = {param.get("name"): param.text for param in services[0]}
    assert params["url"] == "https://github.com/yogsagot/navigator.git"
    # filename + the version make the tarball's name and top directory, which
    # Source0 and %autosetup name.
    assert params["filename"] == "navigator"
    extracted = [(ROOT / param.text).resolve() for param in services[0] if param.get("name") == "extract"]
    assert extracted == [SPEC]


def test_the_changelog_has_a_dated_entry_in_rpm_form():
    # Its latest entry's date is SOURCE_DATE_EPOCH on OBS (and in
    # local-build.sh); without one rpmlint fails the build on the .pyc mtimes.
    changelog = SPEC.read_text().split("\n%changelog\n", 1)[1].splitlines()
    assert re.fullmatch(r"\* \w{3} \w{3} \d\d \d{4} .+ <.+@.+>", changelog[0]), changelog[0]
    assert changelog[1].startswith("- ")
    # OBS sets no SOURCE_DATE_EPOCH from a spec's own %changelog: rpm must.
    assert re.search(r"^%define source_date_epoch_from_changelog 1$", SPEC.read_text(), re.MULTILINE)
