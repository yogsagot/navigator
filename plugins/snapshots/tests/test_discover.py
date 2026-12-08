"""Finding the snapshots that hold a directory: each kind, newest first, and what only root may read."""

from __future__ import annotations

import datetime
import os
from pathlib import Path

from conftest import line, snapper_snapshot

from navigator_plugin_snapshots import discover


def utc(*parts) -> float:
    return datetime.datetime(*parts, tzinfo=datetime.timezone.utc).timestamp()


def test_mountinfo_is_parsed_with_its_escapes_and_subvolumes():
    mounts = discover.parse_mountinfo(line(1, "/@home", "/home/my disk", "btrfs") + "\n" + "garbage\n")
    assert mounts == [discover.Mount("0:40", "/@home", "/home/my disk", "btrfs", "/dev/sda1")]
    assert discover.mount_of("/home/my disk/ann", mounts).point == "/home/my disk"


def test_snapper_snapshots_of_a_directory_newest_first(tmp_path):
    mount = tmp_path / "home"
    (mount / "ann" / "docs").mkdir(parents=True)
    snapper_snapshot(mount, 1, "2026-11-01 08:00:00", "timeline", {"ann/docs/a.txt": "old"})
    snapper_snapshot(mount, 2, "2026-12-01 08:00:00", "before update", {"ann/other.txt": "x"})
    found = discover.find(mount / "ann" / "docs", mountinfo=line(1, "/@home", mount, "btrfs"))
    assert [s.name for s in found.snapshots] == ["#2", "#1"]
    newest, oldest = found.snapshots
    assert newest.when == utc(2026, 12, 1, 8) and newest.description == "before update"
    assert newest.exists is False and oldest.exists is True
    assert oldest.copy == mount / ".snapshots" / "1" / "snapshot" / "ann" / "docs"
    assert "snapper" in oldest.label() and "#1" in oldest.label()


def test_timeshift_btrfs_through_the_mounted_top_level(tmp_path):
    home, top = tmp_path / "home", tmp_path / "top"
    (home / "ann").mkdir(parents=True)
    copy = top / "timeshift-btrfs" / "snapshots" / "2026-12-02_10-00-00" / "@home" / "ann"
    copy.mkdir(parents=True)
    info = line(1, "/@home", home, "btrfs") + "\n" + line(2, "/", top, "btrfs")
    found = discover.find(home / "ann", mountinfo=info)
    assert [(s.kind, s.name, s.copy, s.exists) for s in found.snapshots] == [
        ("timeshift", "2026-12-02_10-00-00", copy, True)]


def test_timeshift_rsync_on_another_disk(tmp_path):
    data, backup = tmp_path / "data", tmp_path / "backup"
    (data / "work").mkdir(parents=True)
    copy = backup / "timeshift" / "snapshots" / "2026-12-03_09-00-00" / "localhost" / str(data / "work").lstrip("/")
    copy.mkdir(parents=True)
    info = line(1, "/", data, "ext4", device="8:1") + "\n" + line(2, "/", backup, "ext4", device="8:17")
    found = discover.find(data / "work", mountinfo=info)
    assert [(s.kind, s.description, s.exists) for s in found.snapshots] == [("timeshift", "rsync", True)]


def test_zfs_names_only_and_dates_from_zfs_list(tmp_path):
    mount = tmp_path / "tank"
    (mount / "proj").mkdir(parents=True)
    (mount / ".zfs" / "snapshot" / "manual").mkdir(parents=True)
    (mount / ".zfs" / "snapshot" / "autosnap_2026-12-04_12:00:00_daily").mkdir()
    found = discover.find(mount / "proj", mountinfo=line(1, "/", mount, "zfs", source="tank/proj"),
                          dates=lambda dataset: {"manual": 100.0} if dataset == "tank/proj" else {})
    by_name = {s.name: s for s in found.snapshots}
    assert by_name["manual"].when == 100.0 and by_name["manual"].exists is None  # not looked into
    assert datetime.datetime.fromtimestamp(by_name["autosnap_2026-12-04_12:00:00_daily"].when).day == 4
    assert by_name["manual"].copy == mount / ".zfs" / "snapshot" / "manual" / "proj"


def test_netapp_snapshot_directory_above(tmp_path):
    mount = tmp_path / "nfs"
    (mount / "team" / "docs").mkdir(parents=True)
    (mount / "team" / ".snapshot" / "hourly.0" / "docs").mkdir(parents=True)
    found = discover.find(mount / "team" / "docs", mountinfo=line(1, "/", mount, "nfs4", source="filer:/vol"))
    assert [(s.kind, s.name, s.copy, s.exists) for s in found.snapshots] == [
        ("netapp", "hourly.0", mount / "team" / ".snapshot" / "hourly.0" / "docs", True)]


def test_snapshots_only_root_may_read_are_said(tmp_path):
    if os.geteuid() == 0:
        return
    mount = tmp_path / "root"
    (mount / ".snapshots").mkdir(parents=True)
    (mount / ".snapshots").chmod(0)
    try:
        found = discover.find(mount, mountinfo=line(1, "/@", mount, "btrfs"))
    finally:
        (mount / ".snapshots").chmod(0o755)
    assert found.snapshots == [] and found.refused == [str(mount / ".snapshots")]


def test_the_live_path_of_a_copy():
    assert discover.live_path("/home/.snapshots/12/snapshot/ann/docs") == Path("/home/ann/docs")
    assert discover.live_path("/.snapshots/3/snapshot") == Path("/")
    assert discover.live_path("/tank/.zfs/snapshot/daily/proj") == Path("/tank/proj")
    assert discover.live_path("/b/timeshift/snapshots/2026/localhost/data/work") == Path("/data/work")
    assert discover.live_path("/home/ann/docs") is None
