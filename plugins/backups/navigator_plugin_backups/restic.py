"""restic repositories as a drive: ``restic://REPOSITORY/SNAPSHOT/path``.

The root lists the snapshots, each named by its time and short id
(``2026-12-08_101500_ab12cd34``); inside one, a directory is ``restic ls
--json SNAPSHOT DIR`` (what is directly in it), a file's bytes ``restic dump
SNAPSHOT FILE``.  Every listing read is kept, a snapshot never changing.
"""

from __future__ import annotations

import errno
import json
import shutil
import stat
import time
from pathlib import PurePosixPath
from typing import Any

from navkit.i18n import tr

from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers

from navigator_plugin_backups.drive import DIR_MODE, BackupDrive, Node, Refused
from navigator_plugin_backups.timefmt import seconds

#: restic's exit status for a password it would not take (0.17 and later).
WRONG_PASSWORD = 12
#: ... and for a repository that is not there.
NO_REPOSITORY = 10


def available() -> str | None:
    """Why restic repositories cannot be read here, or None."""
    return None if shutil.which("restic") else tr("Reading restic repositories needs the restic command")


class ResticDrive(BackupDrive):
    program = "restic"
    password_variables = ("RESTIC_PASSWORD", "RESTIC_PASSWORD_FILE", "RESTIC_PASSWORD_COMMAND")
    password_variable = "RESTIC_PASSWORD"

    def __init__(self, site: Site, *, password: str | None = None) -> None:
        super().__init__(site, password=password)
        self._directories: dict[tuple[str, PurePosixPath], dict[str, Node]] = {}

    def failure(self, status: int, text: str, where: Any) -> Exception:
        lower = text.lower()
        if status == WRONG_PASSWORD or "wrong password" in lower or "empty password" in lower or (
                "password" in lower and ("no key" in lower or "reading" in lower or "resolving" in lower)):
            return Refused(self.last_line(text))
        reason = self.last_line(text).removeprefix("Fatal: ") or tr("restic failed ({status})").format(status=status)
        if status == NO_REPOSITORY or "does not exist" in lower or "no such file" in lower or "not found" in lower:
            return OSError(errno.ENOENT, reason, str(where))
        return OSError(errno.EIO, reason, str(where))

    def base(self) -> list[str]:
        return ["--repo", self.repository, "--no-lock", "--quiet"]

    def read_snapshots(self) -> list[tuple[str, str, Node]]:
        data = json.loads(self.run([*self.base(), "snapshots", "--json"], self.repository) or b"[]")
        found = []
        for snapshot in data or ():
            moment = seconds(snapshot.get("time", ""))
            short = snapshot.get("short_id") or snapshot.get("id", "")[:8]
            name = f"{time.strftime('%Y-%m-%d_%H%M%S', time.localtime(moment))}_{short}"
            found.append((name, snapshot.get("id") or short, Node(name, DIR_MODE, 0, moment)))
        return found

    def read_directory(self, snapshot_id: str, path: PurePosixPath, where: Location) -> dict[str, Node]:
        key = (snapshot_id, path)
        with self._lock:
            known = self._directories.get(key)
        if known is not None:
            return known
        output = self.run([*self.base(), "ls", "--json", snapshot_id, str(path)], where)
        found: dict[str, Node] = {}
        for line in output.splitlines():
            try:
                item = json.loads(line)
            except ValueError:
                continue
            if not isinstance(item, dict) or item.get("struct_type", "node") != "node":
                continue
            item_path = PurePosixPath(item.get("path", ""))
            if item_path.parent != path or item_path == path:
                continue
            found[item_path.name] = _node(item)
        if not found and path != PurePosixPath("/") and not _is_directory(output, path):
            raise OSError(errno.ENOENT, tr("Not in the snapshot"), str(where))
        with self._lock:
            self._directories[key] = found
        return found

    def read_arguments(self, snapshot_id: str, path: PurePosixPath) -> list[str]:
        return [*self.base(), "dump", snapshot_id, str(path)]


def _node(item: dict[str, Any]) -> Node:
    kind = item.get("type", "file")
    mode = int(item.get("mode") or 0) & 0o7777
    if kind == "dir":
        mode |= stat.S_IFDIR
    elif kind == "symlink":
        mode |= stat.S_IFLNK
    else:
        mode |= stat.S_IFREG
    return Node(item.get("name") or PurePosixPath(item.get("path", "")).name, mode or stat.S_IFREG | 0o444,
                int(item.get("size") or 0), seconds(item.get("mtime", "")), item.get("link_target", "") or "")


def _is_directory(output: bytes, path: PurePosixPath) -> bool:
    """Whether restic's listing named *path* itself, as a directory: an empty one."""
    for line in output.splitlines():
        try:
            item = json.loads(line)
        except ValueError:
            continue
        if isinstance(item, dict) and item.get("path") == str(path) and item.get("type") == "dir":
            return True
    return False


def connect(site: Site, answers: Answers) -> ResticDrive:
    """*site*'s repository, its snapshots listed to prove it: raises ``NeedPassword`` when restic wants one."""
    from navigator_plugin_backups.connecting import connect_with

    return connect_with(ResticDrive, site, answers)


__all__ = ["ResticDrive", "available", "connect"]
