"""Installed packages as a read-only drive: ``pkg:///PACKAGE/path``.

The root lists the installed packages, each with its installed size and,
where the database says, when; a package is a directory tree of the paths it
installed, each one the real file's -- its size, time and bytes read from the
disk -- so F3 views it and F5 copies it out.  A path the package listed that
is not on the disk (removed, diverted) is shown empty.  Nothing is written.
"""

from __future__ import annotations

import errno
import os
import stat
import threading
from pathlib import Path, PurePosixPath
from typing import IO, Any

from navkit.i18n import tr

from navigator.lib.drives.base import Child, Drive, DriveGone, FileStat
from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers

from navigator_plugin_packages import index

DIR_MODE = stat.S_IFDIR | 0o555


def available() -> str | None:
    return index.available()


def split(location: Location) -> tuple[str, str]:
    """``(package, real path)`` -- ``("", "/")`` at the root, ``(name, "/")`` at a package's top."""
    parts = [part for part in location.path.parts if part not in ("/", ".")]
    if not parts:
        return "", "/"
    return parts[0], "/" + "/".join(parts[1:])


class PackagesDrive(Drive):
    """The installed packages of this system's database."""

    capabilities = frozenset()
    seekable = True

    def __init__(self, site: Site, database: index.Index) -> None:
        self.site = site
        self.database = database
        self.on_lost: Any = None
        self._lock = threading.Lock()
        #: Each package's tree, made when first looked into: directory -> names.
        self._trees: dict[str, dict[str, set[str]]] = {}

    def get_dir(self, location: Location) -> str:
        return f"PKG:{location.path}"

    def real_name(self, location: Location) -> str:
        return split(location)[1]

    def _tree(self, package: str) -> dict[str, set[str]]:
        with self._lock:
            known = self._trees.get(package)
        if known is not None:
            return known
        files = self.database.files(package)
        if not files and package not in self.database.packages:
            raise OSError(errno.ENOENT, tr("No package {name} is installed").format(name=package), package)
        tree: dict[str, set[str]] = {"/": set()}
        for path in files:
            path = path.rstrip("/") or "/"
            if path == "/":
                continue
            parent, name = os.path.split(path)
            tree.setdefault(parent or "/", set()).add(name)
            # The directories on the way, which a list may leave out.
            while parent not in ("", "/"):
                above, below = os.path.split(parent)
                tree.setdefault(above or "/", set()).add(below)
                parent = above
        with self._lock:
            self._trees[package] = tree
        return tree

    def _facts(self, package: str, real: str) -> FileStat:
        tree = self._tree(package)
        try:
            found = os.lstat(real)
        except OSError:
            return FileStat(DIR_MODE if real in tree else stat.S_IFREG | 0o444)
        mode = found.st_mode
        if real in tree and not stat.S_ISDIR(mode):
            # It holds other paths the package listed: a directory here, though a link
            # on the disk (``/bin`` -> ``usr/bin`` on a merged /usr).
            mode = DIR_MODE
        return FileStat(mode, 0 if stat.S_ISDIR(mode) else found.st_size, found.st_mtime, found.st_atime,
                        found.st_uid, found.st_gid)

    def children(self, location: Location) -> list[Child]:
        self.database.fresh()
        package, real = split(location)
        if not package:
            return [(name, FileStat(DIR_MODE, each.size, each.when, each.when))
                    for name, each in sorted(self.database.packages.items())]
        names = self._tree(package).get(real.rstrip("/") or "/")
        if names is None:
            raise OSError(errno.ENOTDIR if real in self._tree(package) else errno.ENOENT,
                          os.strerror(errno.ENOENT), str(location))
        return [(name, self._facts(package, os.path.join(real, name))) for name in sorted(names)]

    def scan(self, location: Location, show_hidden: bool, sort: str, *, free: bool,
             **options: Any) -> tuple[list, str | None, tuple[int, str] | None]:
        from navigator.lib.appearance import filetypes
        from navigator.lib.drives.listing import DirEntry, order_entries

        mask = options.get("mask", filetypes.ALL_FILES)
        filtered = mask.strip() not in ("", filetypes.ALL_FILES)
        entries = [] if location.is_root else [DirEntry("..", True, 0, DIR_MODE)]
        try:
            children = self.children(location)
        except OSError as error:
            return entries, error.strerror or str(error), None
        for name, facts in children:
            is_dir = stat.S_ISDIR(facts.st_mode)
            if not show_hidden and name.startswith("."):
                continue
            if filtered and not is_dir and not filetypes.in_filter(name, mask):
                continue
            is_link = stat.S_ISLNK(facts.st_mode)
            target = None
            if is_link:
                try:
                    target = os.readlink(os.path.join(split(location)[1], name))
                except OSError:
                    pass
            entries.append(DirEntry(name, is_dir, facts.st_size, facts.st_mode, facts.st_mtime, is_link, target,
                                    facts.st_uid, facts.st_gid))
        order = {key: options[key] for key in ("executables_first", "archives_first", "reverse") if key in options}
        return order_entries(entries, sort, **order), None, None

    def lstat(self, location: Location) -> Any:
        package, real = split(location)
        if not package:
            return FileStat(DIR_MODE)
        if real == "/":
            self.database.fresh()
            if package not in self.database.packages:
                raise OSError(errno.ENOENT, os.strerror(errno.ENOENT), str(location))
            return FileStat(DIR_MODE)
        return self._facts(package, real)

    def stat(self, location: Location) -> Any:
        package, real = split(location)
        facts = self.lstat(location)
        if package and real != "/" and stat.S_ISLNK(facts.st_mode):
            try:
                found = os.stat(real)
                return FileStat(found.st_mode, found.st_size, found.st_mtime, found.st_atime)
            except OSError:
                pass
        return facts

    def readlink(self, location: Location) -> str:
        return os.readlink(split(location)[1])

    def open_read(self, location: Location) -> IO[bytes]:
        package, real = split(location)
        if not package or real == "/":
            raise OSError(errno.EISDIR, os.strerror(errno.EISDIR), str(location))
        return open(real, "rb")

    def open_write(self, location: Location, *, append: bool = False, mode: int = 0o666) -> IO[bytes]:
        raise OSError(errno.EROFS, os.strerror(errno.EROFS), str(location))

    def writable(self, location: Location, st: Any) -> bool:
        return False

    def describe(self) -> list[tuple[str, str]]:
        return [("Kind", self.database.kind)]


def connect(site: Site, answers: Answers) -> PackagesDrive:
    """This system's packages: nothing to connect to, the database found."""
    database = index.system_index()
    if database is None:
        raise DriveGone("pkg", index.available() or "")
    return PackagesDrive(site, database)


__all__ = ["PackagesDrive", "available", "connect", "split"]
