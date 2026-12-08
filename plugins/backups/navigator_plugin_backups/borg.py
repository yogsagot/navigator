"""BorgBackup repositories as a drive: ``borg://REPOSITORY/ARCHIVE/path``
(borg 1.x's command line).

The root lists the archives under their own names; an archive's contents are
read once, whole (``borg list --json-lines REPO::ARCHIVE``: borg has no
cheaper way to list one directory), and kept; a file's bytes are ``borg
extract --stdout``.  borg is told not to ask about a moved or unencrypted
repository: it says so as a failure instead.
"""

from __future__ import annotations

import errno
import json
import shutil
import stat
from pathlib import PurePosixPath
from typing import Any

from navkit.i18n import tr

from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers

from navigator_plugin_backups.drive import DIR_MODE, BackupDrive, Node, Refused
from navigator_plugin_backups.timefmt import seconds

_KINDS = {"d": stat.S_IFDIR, "-": stat.S_IFREG, "l": stat.S_IFLNK, "c": stat.S_IFCHR, "b": stat.S_IFBLK,
          "p": stat.S_IFIFO, "s": stat.S_IFSOCK}


def available() -> str | None:
    """Why borg repositories cannot be read here, or None."""
    return None if shutil.which("borg") else tr("Reading borg repositories needs the borg command (borgbackup)")


def _mode(text: str, kind: str) -> int:
    """``-rw-r--r--`` (or ``drwxr-xr-x``) as ``st_mode``: a letter in a place is its bit (``S``/``T``, set
    without execute, are not)."""
    bits = 0
    for index, letter in enumerate(text[1:10]):
        if letter in "rwxst":
            bits |= 1 << (8 - index)
    return _KINDS.get(kind or text[:1], stat.S_IFREG) | bits


class BorgDrive(BackupDrive):
    program = "borg"
    password_variables = ("BORG_PASSPHRASE", "BORG_PASSCOMMAND", "BORG_PASSPHRASE_FD")
    password_variable = "BORG_PASSPHRASE"

    def __init__(self, site: Site, *, password: str | None = None) -> None:
        super().__init__(site, password=password)
        #: Each archive read: its directories, each a dict of what is in it.
        self._archives: dict[str, dict[PurePosixPath, dict[str, Node]]] = {}

    def extra_environment(self) -> dict[str, str]:
        return {"BORG_RELOCATED_REPO_ACCESS_IS_OK": "no", "BORG_UNKNOWN_UNENCRYPTED_REPO_ACCESS_IS_OK": "no",
                "BORG_DISPLAY_PASSPHRASE": "no"}

    def failure(self, status: int, text: str, where: Any) -> Exception:
        lower = text.lower()
        if "passphrase" in lower:
            return Refused(self.last_line(text))
        reason = self.last_line(text) or tr("borg failed ({status})").format(status=status)
        if "does not exist" in lower or "not a valid repository" in lower or "no such file" in lower:
            return OSError(errno.ENOENT, reason, str(where))
        return OSError(errno.EIO, reason, str(where))

    def read_snapshots(self) -> list[tuple[str, str, Node]]:
        data = json.loads(self.run(["list", "--json", self.repository], self.repository) or b"{}")
        found = []
        for archive in data.get("archives", ()):
            name = archive.get("name") or archive.get("archive", "")
            if not name:
                continue
            found.append((name, name, Node(name, DIR_MODE, 0, seconds(archive.get("time") or archive.get("start", "")))))
        return found

    def archive(self, name: str, where: Location) -> dict[PurePosixPath, dict[str, Node]]:
        with self._lock:
            known = self._archives.get(name)
        if known is not None:
            return known
        output = self.run(["list", "--json-lines", f"{self.repository}::{name}"], where)
        tree: dict[PurePosixPath, dict[str, Node]] = {PurePosixPath("/"): {}}
        for line in output.splitlines():
            try:
                item = json.loads(line)
            except ValueError:
                continue
            path = PurePosixPath("/", item.get("path", "").lstrip("/"))
            if path == PurePosixPath("/"):
                continue
            kind = item.get("type", "-")
            node = Node(path.name, _mode(item.get("mode", ""), kind), int(item.get("size") or 0),
                        seconds(item.get("mtime", "")),
                        (item.get("linktarget") or item.get("source") or "") if kind == "l" else "")
            # Directories borg did not list (a path given at backup time) are made on the way.
            for parent in reversed(path.parents):
                if parent not in tree:
                    tree[parent] = {}
                    tree[parent.parent].setdefault(parent.name, Node(parent.name, DIR_MODE))
            tree[path.parent][path.name] = node
            if node.is_dir:
                tree.setdefault(path, {})
        with self._lock:
            self._archives[name] = tree
        return tree

    def read_directory(self, snapshot_id: str, path: PurePosixPath, where: Location) -> dict[str, Node]:
        found = self.archive(snapshot_id, where).get(path)
        if found is None:
            raise OSError(errno.ENOENT, tr("Not in the archive"), str(where))
        return found

    def read_arguments(self, snapshot_id: str, path: PurePosixPath) -> list[str]:
        return ["extract", "--stdout", f"{self.repository}::{snapshot_id}", str(path).lstrip("/")]


def connect(site: Site, answers: Answers) -> BorgDrive:
    """*site*'s repository, its archives listed to prove it: raises ``NeedPassword`` when borg wants a passphrase."""
    from navigator_plugin_backups.connecting import connect_with

    return connect_with(BorgDrive, site, answers)


__all__ = ["BorgDrive", "available", "connect"]
