"""Which snapshots hold a directory, and where its copy is in each.

Four kinds are looked for, from what the file system shows -- nothing is
mounted, and nothing needs root unless the snapshots themselves do:

* **snapper** (Btrfs, openSUSE, Fedora): ``MOUNT/.snapshots/N/snapshot/...``,
  each with its ``info.xml`` (date, description);
* **Timeshift**: in Btrfs mode ``TOP/timeshift-btrfs/snapshots/DATE/@SUBVOLUME/...``
  where the file system's top level is mounted; in rsync mode
  ``FS/timeshift/snapshots/DATE/localhost/ABSOLUTE/PATH`` on any file system;
* **ZFS**: ``MOUNT/.zfs/snapshot/NAME/...`` -- only the names are read, since
  looking inside a ZFS snapshot mounts it; their dates are ``zfs list``'s
  where that answers, else read off the names;
* **NetApp and other NFS servers**: ``DIR/.snapshot/NAME/...`` in the directory
  or one above it on the same mount.

The mounts are ``/proc/self/mountinfo``'s (:func:`parse_mountinfo`), whose
fourth field says which Btrfs subvolume a mount is.  Everything here blocks:
a thread's work.
"""

from __future__ import annotations

import datetime
import os
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

MOUNTINFO = Path("/proc/self/mountinfo")
#: File systems that are no place to look for snapshots.
VIRTUAL = frozenset({"proc", "sysfs", "devtmpfs", "devpts", "tmpfs", "cgroup", "cgroup2", "securityfs", "pstore",
                     "debugfs", "tracefs", "configfs", "fusectl", "mqueue", "hugetlbfs", "bpf", "autofs",
                     "binfmt_misc", "efivarfs", "rpc_pipefs", "nsfs", "overlay", "squashfs", "ramfs"})


@dataclass(frozen=True)
class Mount:
    """One line of mountinfo: what is mounted where."""

    device: str          # major:minor
    root: str            # what of the file system is mounted here (a Btrfs subvolume: ``/@home``)
    point: str
    fstype: str
    source: str


@dataclass(frozen=True)
class Snapshot:
    """One snapshot holding the directory: its kind, when, what it is called, and the directory's copy in it."""

    kind: str            # snapper, timeshift, zfs, netapp
    name: str
    when: float          # 0 when not known
    copy: Path
    description: str = ""
    exists: bool | None = None  # None: not looked (a ZFS snapshot is not mounted to look)

    def label(self) -> str:
        date = datetime.datetime.fromtimestamp(self.when).strftime("%Y-%m-%d %H:%M") if self.when else "????-??-?? ??:??"
        words = [date, {"snapper": "snapper", "timeshift": "Timeshift", "zfs": "ZFS", "netapp": ".snapshot"}[self.kind],
                 self.name]
        if self.description:
            words.append(self.description)
        return "  ".join(words)


@dataclass
class Found:
    """What :func:`find` found: the snapshots, newest first, and what could not be looked into."""

    snapshots: list[Snapshot] = field(default_factory=list)
    #: Places there are snapshots that could not be read (``/.snapshots`` is root's on openSUSE).
    refused: list[str] = field(default_factory=list)


def _unescape(text: str) -> str:
    return re.sub(r"\\([0-7]{3})", lambda m: chr(int(m.group(1), 8)), text)


def parse_mountinfo(text: str) -> list[Mount]:
    found = []
    for line in text.splitlines():
        fields = line.split()
        if "-" not in fields or len(fields) < 10:
            continue
        dash = fields.index("-")
        found.append(Mount(fields[2], _unescape(fields[3]), _unescape(fields[4]), fields[dash + 1],
                           _unescape(fields[dash + 2]) if dash + 2 < len(fields) else ""))
    return found


def mount_of(path: str, mounts: list[Mount]) -> Mount | None:
    """The mount *path* is on: the longest mount point that holds it."""
    best = None
    for mount in mounts:
        point = mount.point.rstrip("/") or "/"
        if path == point or path.startswith(point.rstrip("/") + "/") or point == "/":
            if best is None or len(point) >= len(best.point.rstrip("/") or "/"):
                best = mount
    return best


def _relative(path: str, point: str) -> str:
    point = point.rstrip("/")
    return path[len(point):].lstrip("/") if point else path.lstrip("/")


def _within(base: Path, relative: str) -> Path:
    return base / relative if relative else base


def _parse_date(text: str, formats: tuple[str, ...], utc: bool = False) -> float:
    for form in formats:
        try:
            moment = datetime.datetime.strptime(text, form)
        except ValueError:
            continue
        if utc:
            moment = moment.replace(tzinfo=datetime.timezone.utc)
        return moment.timestamp()
    return 0.0


def _date_in_name(name: str) -> float:
    """A date in a snapshot's name (``autosnap_2026-12-01_10:00:00_daily``, ``zfs-auto-snap_daily-2026-12-01-1000``)."""
    found = re.search(r"(\d{4})-?(\d{2})-?(\d{2})[_T -]?(\d{2})?[:h-]?(\d{2})?", name)
    if not found:
        return 0.0
    year, month, day, hour, minute = found.groups()
    try:
        return datetime.datetime(int(year), int(month), int(day), int(hour or 0), int(minute or 0)).timestamp()
    except ValueError:
        return 0.0


# -- the kinds -----------------------------------------------------------------------------------


def snapper(mount: Mount, relative: str, found: Found) -> None:
    base = Path(mount.point) / ".snapshots"
    try:
        numbers = [entry for entry in os.scandir(base) if entry.name.isdigit()]
    except PermissionError:
        found.refused.append(str(base))
        return
    except OSError:
        return
    for entry in numbers:
        when, description = 0.0, ""
        try:
            info = ET.parse(Path(entry.path) / "info.xml").getroot()
            when = _parse_date((info.findtext("date") or "").strip(), ("%Y-%m-%d %H:%M:%S",), utc=True)
            description = (info.findtext("description") or "").strip()
        except (OSError, ET.ParseError):
            pass
        copy = _within(Path(entry.path) / "snapshot", relative)
        found.snapshots.append(Snapshot("snapper", f"#{entry.name}", when, copy, description, copy.is_dir()))


def timeshift_btrfs(mount: Mount, relative: str, mounts: list[Mount], found: Found) -> None:
    """Where the Btrfs file system's top level (root ``/``) is mounted, its ``timeshift-btrfs`` snapshots."""
    subvolume = mount.root.strip("/").split("/")[0] if mount.root.strip("/") else ""
    if not subvolume:
        return
    inside = "/".join(mount.root.strip("/").split("/")[1:])
    for top in mounts:
        if top.device != mount.device or top.root != "/" or top.fstype != "btrfs":
            continue
        base = Path(top.point) / "timeshift-btrfs" / "snapshots"
        try:
            dates = list(os.scandir(base))
        except PermissionError:
            found.refused.append(str(base))
            continue
        except OSError:
            continue
        for entry in dates:
            copy = _within(Path(entry.path) / subvolume, "/".join(p for p in (inside, relative) if p))
            when = _parse_date(entry.name, ("%Y-%m-%d_%H-%M-%S",))
            found.snapshots.append(Snapshot("timeshift", entry.name, when, copy, "btrfs", copy.is_dir()))


def timeshift_rsync(path: str, mounts: list[Mount], found: Found) -> None:
    seen = set()
    for each in mounts:
        if each.fstype in VIRTUAL or each.point in seen:
            continue
        seen.add(each.point)
        base = Path(each.point) / "timeshift" / "snapshots"
        try:
            dates = list(os.scandir(base))
        except PermissionError:
            found.refused.append(str(base))
            continue
        except OSError:
            continue
        for entry in dates:
            copy = Path(entry.path) / "localhost" / path.lstrip("/")
            when = _parse_date(entry.name, ("%Y-%m-%d_%H-%M-%S",))
            found.snapshots.append(Snapshot("timeshift", entry.name, when, copy, "rsync", copy.is_dir()))


def zfs_dates(dataset: str) -> dict[str, float]:
    """``zfs list``'s creation time of each snapshot of *dataset*, by name; empty without ``zfs``."""
    if not dataset or shutil.which("zfs") is None:
        return {}
    try:
        done = subprocess.run(["zfs", "list", "-Hp", "-t", "snapshot", "-o", "name,creation", "-d", "1", dataset],
                              capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return {}
    dates = {}
    for line in done.stdout.splitlines():
        name, _, created = line.partition("\t")
        if "@" in name and created.strip().isdigit():
            dates[name.split("@", 1)[1]] = float(created.strip())
    return dates


def zfs(mount: Mount, relative: str, found: Found, dates: Callable[[str], dict[str, float]] = zfs_dates) -> None:
    base = Path(mount.point) / ".zfs" / "snapshot"
    try:
        names = os.listdir(base)
    except PermissionError:
        found.refused.append(str(base))
        return
    except OSError:
        return
    known = dates(mount.source) if names else {}
    for name in names:
        when = known.get(name) or _date_in_name(name)
        found.snapshots.append(Snapshot("zfs", name, when, _within(base / name, relative), "", None))


def netapp(path: str, mount: Mount, found: Found) -> None:
    """``.snapshot`` in the directory or one above it, up to its mount point."""
    point = Path(mount.point)
    here = Path(path)
    for directory in (here, *here.parents):
        base = directory / ".snapshot"
        try:
            names = os.listdir(base)
        except PermissionError:
            found.refused.append(str(base))
            return
        except OSError:
            names = None
        if names is not None:
            relative = os.path.relpath(path, directory)
            for name in names:
                snapshot = base / name
                try:
                    when = snapshot.stat().st_mtime
                except OSError:
                    when = 0.0
                copy = snapshot if relative == "." else snapshot / relative
                found.snapshots.append(Snapshot("netapp", name, when, copy, "", copy.is_dir()))
            return
        if directory == point or directory == directory.parent:
            return


# -- all of them ----------------------------------------------------------------------------------


def find(path: Path | str, *, mountinfo: str | None = None,
         dates: Callable[[str], dict[str, float]] = zfs_dates) -> Found:
    """Every snapshot holding the directory *path*, newest first."""
    real = os.path.realpath(path)
    text = mountinfo if mountinfo is not None else MOUNTINFO.read_text()
    mounts = parse_mountinfo(text)
    found = Found()
    mount = mount_of(real, mounts)
    if mount is None:
        return found
    relative = _relative(real, mount.point)
    if mount.fstype == "btrfs":
        snapper(mount, relative, found)
        timeshift_btrfs(mount, relative, mounts, found)
    if mount.fstype == "zfs":
        zfs(mount, relative, found, dates)
    if mount.fstype.startswith("nfs") or mount.fstype in ("cifs", "smb3"):
        netapp(real, mount, found)
    timeshift_rsync(real, mounts, found)
    found.snapshots.sort(key=lambda each: each.when, reverse=True)
    return found


#: A path inside a snapshot, and how much of it is the snapshot: what comes after is the live path's.
_INSIDE = (
    re.compile(r"^(?P<mount>.*?)/\.snapshots/\d+/snapshot(?P<rest>/.*)?$"),
    re.compile(r"^(?P<mount>.*?)/\.zfs/snapshot/[^/]+(?P<rest>/.*)?$"),
    re.compile(r"^.*?/timeshift/snapshots/[^/]+/localhost(?P<rest>/.*)?$"),
    re.compile(r"^(?P<mount>.*?)/\.snapshot/[^/]+(?P<rest>/.*)?$"),
)


def live_path(path: Path | str) -> Path | None:
    """The path a snapshot's copy *path* is of, or None when *path* is in no snapshot."""
    text = str(path)
    for pattern in _INSIDE:
        matched = pattern.match(text)
        if matched:
            rest = matched.group("rest") or ""
            mount = matched.groupdict().get("mount")
            return Path((mount or "") + rest or "/") if mount is not None else Path(rest or "/")
    return None
