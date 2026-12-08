"""``pkg://``: the installed packages, each a tree of its files read from the disk, nothing written."""

from __future__ import annotations

from pathlib import PurePosixPath

import pytest

from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers

from navigator_plugin_packages import drive


def at(path: str) -> Location:
    return Location(Site("pkg", "", ""), PurePosixPath(path))


def names(packages, path: str) -> list[str]:
    entries, error, _ = packages.scan(at(path), False, "name", free=False)
    assert error is None, error
    return [entry.name for entry in entries]


def test_the_root_lists_the_installed_packages(dpkg):
    packages = drive.connect(Site("pkg", "", ""), Answers())
    assert names(packages, "/") == ["coreutils", "tool", "wrapper"]
    entries = packages.scan(at("/"), False, "name", free=False)[0]
    assert next(e for e in entries if e.name == "coreutils").size == 7000 * 1024


def test_a_package_is_a_tree_of_its_files_read_from_the_disk(dpkg):
    root, _db = dpkg
    packages = drive.connect(Site("pkg", "", ""), Answers())
    inside = f"/coreutils{root}/usr/share/doc/coreutils"
    assert names(packages, inside) == ["..", "copyright"]
    with packages.open_read(at(inside + "/copyright")) as stream:
        assert stream.read() == b"c"
    assert packages.stat(at(f"/coreutils{root}/bin/ls")).st_size == 2
    assert names(packages, f"/coreutils{root}") == ["..", "bin", "usr"]


def test_nothing_is_written_and_an_unknown_package_is_said(dpkg):
    packages = drive.connect(Site("pkg", "", ""), Answers())
    assert not packages.capabilities
    with pytest.raises(OSError):
        packages.open_write(at("/coreutils/x"))
    entries, error, _ = packages.scan(at("/nosuch"), False, "name", free=False)
    assert error and "nosuch" in error
