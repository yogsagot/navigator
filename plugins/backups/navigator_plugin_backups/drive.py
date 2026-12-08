"""What restic's and borg's drives share: a repository read by running the
tool, its snapshots (borg: archives) as the root's directories, and what each
holds below them -- all read-only.

The repository is the site's host, written as the tool takes it
(``/srv/backup``, ``sftp:user@host:/repo``, ``ssh://user@host/./repo``),
percent-encoded in a URL (``restic://%2Fsrv%2Fbackup/``).  Each step is a
process of the tool's own; its password goes to it in the environment
(``RESTIC_PASSWORD``, ``BORG_PASSPHRASE``), never on its command line, and
none is asked for when the environment already gives one.  The process is
started in a session of its own with nothing on its input, so a tool that
would ask on the terminal fails instead, which is when Navigator asks.
"""

from __future__ import annotations

import errno
import io
import os
import shutil
import stat
import subprocess
import threading
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import IO, Any

from navkit.i18n import tr

from navigator.lib.drives.base import Child, Drive, DriveGone, FileStat
from navigator.lib.drives.location import Location, Site

DIR_MODE = stat.S_IFDIR | 0o555
FILE_MODE = stat.S_IFREG | 0o444
LINK_MODE = stat.S_IFLNK | 0o777


@dataclass(frozen=True)
class Node:
    """One thing in a snapshot: its name, mode (``st_mode``), size, time and a link's target."""

    name: str
    mode: int
    size: int = 0
    mtime: float = 0.0
    target: str = ""

    @property
    def is_dir(self) -> bool:
        return stat.S_ISDIR(self.mode)

    def facts(self) -> FileStat:
        return FileStat(self.mode, self.size, self.mtime, self.mtime)


class Refused(Exception):
    """The tool refused the password (or wanted one): what ``connect`` turns into ``NeedPassword``."""


class BackupDrive(Drive):
    """A repository's snapshots, through its tool.  Subclasses say how to ask it."""

    capabilities = frozenset()
    #: The tool's command name, and what the panel's title calls the drive.
    program = ""
    #: The environment variables that already give the tool a password.
    password_variables: tuple[str, ...] = ()
    #: The one Navigator sets.
    password_variable = ""

    def __init__(self, site: Site, *, password: str | None = None) -> None:
        self.site = site
        self.repository = site.host
        self.password = password
        self.on_lost: Any = None
        self._lock = threading.Lock()
        #: The snapshots, by the name the root shows them under.
        self._snapshots: dict[str, Node] | None = None
        self._ids: dict[str, str] = {}

    # -- the tool ------------------------------------------------------------------------------

    def command(self) -> str:
        found = shutil.which(self.program)
        if found is None:
            raise DriveGone(self.repository, tr("The {program} command is not installed").format(program=self.program))
        return found

    def environment(self) -> dict[str, str]:
        env = dict(os.environ)
        if self.password is not None and not any(env.get(name) for name in self.password_variables):
            env[self.password_variable] = self.password
        env.update(self.extra_environment())
        return env

    def extra_environment(self) -> dict[str, str]:
        return {}

    def start(self, arguments: list[str]) -> subprocess.Popen[bytes]:
        """The tool run with *arguments*, its output to read."""
        return subprocess.Popen([self.command(), *arguments], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, env=self.environment(), start_new_session=True)

    def run(self, arguments: list[str], where: Any) -> bytes:
        """The tool's whole output for *arguments*; its failure an ``OSError`` (:meth:`failure`)."""
        process = self.start(arguments)
        output, errors = process.communicate()
        if process.returncode != 0:
            raise self.failure(process.returncode, errors.decode("utf-8", errors="replace"), where)
        return output

    def failure(self, status: int, text: str, where: Any) -> Exception:
        """What the tool's failure is: :class:`Refused` for a password, else an ``OSError``."""
        raise NotImplementedError

    @staticmethod
    def last_line(text: str) -> str:
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return lines[-1] if lines else ""

    # -- what subclasses answer ----------------------------------------------------------------

    def read_snapshots(self) -> list[tuple[str, str, Node]]:
        """Each snapshot: the name shown, the id the tool knows it by, and its directory node."""
        raise NotImplementedError

    def read_directory(self, snapshot_id: str, path: PurePosixPath, where: Location) -> dict[str, Node]:
        """What is directly in *path* of the snapshot."""
        raise NotImplementedError

    def read_arguments(self, snapshot_id: str, path: PurePosixPath) -> list[str]:
        """The arguments that write one file's bytes to the output."""
        raise NotImplementedError

    # -- the drive -------------------------------------------------------------------------------

    def snapshots(self, *, fresh: bool = False) -> dict[str, Node]:
        with self._lock:
            known = self._snapshots
        if known is not None and not fresh:
            return known
        found = self.read_snapshots()
        with self._lock:
            self._snapshots = {name: node for name, _id, node in found}
            self._ids = {name: snapshot_id for name, snapshot_id, _node in found}
            return self._snapshots

    def split(self, location: Location) -> tuple[str, PurePosixPath]:
        """``(snapshot name, path inside it)``; ``("", "/")`` at the root."""
        parts = [part for part in location.path.parts if part not in ("/", ".")]
        if not parts:
            return "", PurePosixPath("/")
        return parts[0], PurePosixPath("/", *parts[1:])

    def snapshot_id(self, name: str, where: Location) -> str:
        if name not in self.snapshots():
            raise OSError(errno.ENOENT, tr("No snapshot {name}").format(name=name), str(where))
        return self._ids[name]

    def listing(self, location: Location) -> dict[str, Node]:
        if location.is_root:
            return self.snapshots(fresh=True)
        name, inner = self.split(location)
        return self.read_directory(self.snapshot_id(name, location), inner, location)

    def get_dir(self, location: Location) -> str:
        from navigator.lib.drives.sessions import protocol_sign

        return f"{protocol_sign(self.site.scheme)}:{self.repository}:{location.path}"

    def real_name(self, location: Location) -> str:
        return f"{self.repository}:{location.path}"

    def scan(self, location: Location, show_hidden: bool, sort: str, *, free: bool,
             **options: Any) -> tuple[list, str | None, tuple[int, str] | None]:
        from navigator.lib.appearance import filetypes
        from navigator.lib.drives.listing import DirEntry, order_entries

        mask = options.get("mask", filetypes.ALL_FILES)
        filtered = mask.strip() not in ("", filetypes.ALL_FILES)
        entries = [] if location.is_root else [DirEntry("..", True, 0, DIR_MODE)]
        try:
            nodes = self.listing(location)
        except DriveGone:
            raise
        except OSError as error:
            return entries, error.strerror or str(error), None
        for node in nodes.values():
            if not show_hidden and node.name.startswith(".") and not location.is_root:
                continue
            if filtered and not node.is_dir and not filetypes.in_filter(node.name, mask):
                continue
            entry = DirEntry(node.name, node.is_dir, node.size, node.mode, node.mtime)
            if node.target:
                entry.is_link = True
                entry.link_target = node.target
            entries.append(entry)
        order = {key: options[key] for key in ("executables_first", "archives_first", "reverse") if key in options}
        return order_entries(entries, sort, **order), None, None

    def children(self, location: Location) -> list[Child]:
        return [(node.name, node.facts()) for node in self.listing(location).values()]

    def lstat(self, location: Location) -> Any:
        if location.is_root:
            return FileStat(DIR_MODE)
        parent = self.listing(location.parent) if not location.parent.is_root else self.snapshots()
        node = parent.get(location.name)
        if node is None:
            raise OSError(errno.ENOENT, os.strerror(errno.ENOENT), str(location))
        return node.facts()

    def stat(self, location: Location) -> Any:
        facts = self.lstat(location)
        if stat.S_ISLNK(facts.st_mode):
            raise OSError(errno.ENOENT, tr("A link inside a backup is not followed"), str(location))
        return facts

    def readlink(self, location: Location) -> str:
        node = self.listing(location.parent).get(location.name)
        if node is None or not node.target:
            raise OSError(errno.EINVAL, os.strerror(errno.EINVAL), str(location))
        return node.target

    def open_read(self, location: Location) -> IO[bytes]:
        name, inner = self.split(location)
        if not name or inner == PurePosixPath("/"):
            raise OSError(errno.EISDIR, os.strerror(errno.EISDIR), str(location))
        process = self.start(self.read_arguments(self.snapshot_id(name, location), inner))
        return io.BufferedReader(_Output(self, process, location))

    def open_write(self, location: Location, *, append: bool = False, mode: int = 0o666) -> IO[bytes]:
        raise OSError(errno.EROFS, os.strerror(errno.EROFS), str(location))

    def writable(self, location: Location, st: Any) -> bool:
        return False

    def describe(self) -> list[tuple[str, str]]:
        return [("Archive", self.repository)]

    def close(self) -> None:
        with self._lock:
            self._snapshots = None


class _Output(io.RawIOBase):
    """The tool's output, a file's bytes; its failure an ``OSError`` once it ends."""

    def __init__(self, drive: BackupDrive, process: subprocess.Popen[bytes], where: Location) -> None:
        super().__init__()
        self._drive, self._process, self._where = drive, process, where
        self._done = False

    def readable(self) -> bool:
        return True

    def readinto(self, buffer: Any) -> int:
        stdout = self._process.stdout
        assert stdout is not None
        data = stdout.read1(len(buffer)) if hasattr(stdout, "read1") else stdout.read(len(buffer))
        if not data and not self._done:
            self._done = True
            errors = self._process.stderr.read() if self._process.stderr is not None else b""
            status = self._process.wait()
            if status != 0:
                failure = self._drive.failure(status, errors.decode("utf-8", errors="replace"), self._where)
                raise failure if isinstance(failure, OSError) else OSError(errno.EACCES, str(failure), str(self._where))
        buffer[:len(data)] = data
        return len(data)

    def close(self) -> None:
        if not self.closed:
            process = self._process
            if process.poll() is None:
                process.kill()
            process.wait()
            for stream in (process.stdout, process.stderr):
                if stream is not None:
                    stream.close()
        super().close()
