"""navigator.lib.system.procfs: Linux's files read as files, and the text made for macOS
in the format the parsers read (built from fake records here; from the real system on macOS)."""

import sys

import pytest

from navigator.lib.file_ops.filefind import disk_mounts
from navigator.lib.system import procfs
from navigator.lib.system.diskinfo import mount_of
from navigator.lib.system.memory import meminfo
from navigator.lib.system.volumes import mount_options, parse_mounts


def _statfs(source: str, point: str, kind: str, flags: int) -> bytes:
    record = bytearray(procfs.STATFS_SIZE)
    record[64:68] = flags.to_bytes(4, sys.byteorder)
    record[72:72 + len(kind)] = kind.encode()
    record[88:88 + len(point.encode())] = point.encode()
    record[1112:1112 + len(source)] = source.encode()
    return bytes(record)


def test_a_file_is_read_as_a_file_on_every_system(tmp_path, monkeypatch):
    monkeypatch.setattr(procfs, "DARWIN", True)
    table = tmp_path / "mounts"
    table.write_text("/dev/sda1 / ext4 rw 0 0\n")
    assert procfs.read_text(table) == "/dev/sda1 / ext4 rw 0 0\n"


def test_on_macos_the_known_files_are_made(monkeypatch):
    monkeypatch.setattr(procfs, "DARWIN", True)
    monkeypatch.setitem(procfs.SYNTHESIZED, procfs.MOUNTS, lambda: "made\n")
    assert procfs.read_text(procfs.MOUNTS) == "made\n"
    monkeypatch.setitem(procfs.SYNTHESIZED, procfs.MOUNTS, lambda: (_ for _ in ()).throw(ValueError("no")))
    with pytest.raises(OSError):
        procfs.read_text(procfs.MOUNTS)


def test_statfs_records_become_mount_lines_the_parsers_read():
    records = (_statfs("/dev/disk3s1s1", "/", "apfs", 0x1 | 0x4000)
               + _statfs("/dev/disk3s5", "/System/Volumes/Data", "apfs", 0x1000)
               + _statfs("/dev/disk4s1", "/Volumes/My Disk", "msdos", 0x8 | 0x10))
    text = procfs.mount_lines(records)
    assert parse_mounts(text) == [("/dev/disk3s1s1", "/", "apfs"), ("/dev/disk3s5", "/System/Volumes/Data", "apfs"),
                                  ("/dev/disk4s1", "/Volumes/My Disk", "msdos")]
    assert mount_options(text)["/"].startswith("ro") and mount_options(text)["/Volumes/My Disk"] == "rw,nosuid,nodev"
    from pathlib import Path

    assert mount_of(Path("/Volumes/My Disk/a.txt"), text)[0] == "/Volumes/My Disk"


def test_meminfo_lines_read_back():
    values = meminfo(procfs.meminfo_lines(16 << 30, 6 << 30, 2 << 30, 1 << 30))
    assert values["MemTotal"] == 16 << 30 and values["MemAvailable"] == 6 << 30 and values["SwapFree"] == 1 << 30


@pytest.mark.skipif(sys.platform != "darwin", reason="the real macOS interfaces")
def test_on_this_mac_the_files_describe_the_system():
    mounts = procfs.read_text(procfs.MOUNTS)
    assert ("/" in [point for _, point, _ in parse_mounts(mounts)])
    assert disk_mounts(mounts)
    values = meminfo(procfs.read_text(procfs.MEMINFO))
    assert 0 < values["MemAvailable"] <= values["MemTotal"]
    assert "model name" in procfs.read_text(procfs.CPUINFO)
    assert float(procfs.read_text(procfs.UPTIME).split()[0]) > 0
    assert "macOS" in procfs.read_text(procfs.OS_RELEASE)
