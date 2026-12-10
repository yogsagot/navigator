"""The process that does a refused step as root: run under ``sudo``/``pkexec``.

Not DN's -- DOS had no one to be refused by.  :mod:`navigator.lib.system.elevate`
starts it and is the only thing that talks to it, over its stdin and stdout:
each message is a 4-byte big-endian length and that much JSON, followed by
``size`` raw bytes when the JSON says so.  A request names one *op* from
:data:`OPS`, a closed list of the disk's own steps
(:class:`~navigator.lib.drives.local.LocalDrive`'s methods, so the work is the
very code an unrefused step runs); the answer is ``{"ok": value}`` or
``{"errno", "strerror", "filename"}`` for an ``OSError``.  It says
:data:`READY` once, and ends at the end of its input.

**A step that changes the disk follows no symbolic link another user owns**
(:meth:`_Helper._pinned`): only root's and the asking user's.  The kernel's
``fs.protected_symlinks`` says as much for sticky world-writable directories
(``/tmp``); here it holds everywhere, so a user who may write where root is
working -- a shared directory, their own home being erased -- cannot swap a
directory for a link between two steps and send root's next write, chmod or
unlink somewhere else.  Every directory on the way is held open (``O_PATH``)
and the step is done through ``/proc/self/fd``, so what was checked is what
is changed.  Reads are left alone: the user has root already.
"""

from __future__ import annotations

import errno
import json
import os
import shutil
import stat
import struct
import sys
import tempfile
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import IO, Any

#: Written on stdout, alone on its line, once the helper is listening.
READY = b"NAVROOT1\n"

#: The stat fields beyond the ten a tuple of one holds.
STAT_EXTRA = ("st_atime", "st_mtime", "st_ctime", "st_atime_ns", "st_mtime_ns", "st_ctime_ns",
              "st_blksize", "st_blocks", "st_rdev")


#: Whether steps can be pinned to the directories they were checked in:
#: Linux's ``O_PATH`` and ``/proc/self/fd``.  Elsewhere they go by name.
PINNABLE = hasattr(os, "O_PATH") and os.path.isdir("/proc/self/fd")
#: How many links one path may go through, as the kernel's ``MAXSYMLINKS``.
MAX_LINKS = 40


def asker() -> int:
    """The user who asked for root: sudo's ``SUDO_UID``, pkexec's
    ``PKEXEC_UID``, else whoever runs this (the tests' unprivileged helper)."""
    for name in ("SUDO_UID", "PKEXEC_UID"):
        value = os.environ.get(name, "")
        if value.isdigit():
            return int(value)
    return os.getuid()


#: What a root console's environment keeps of the one Navigator sends: how
#: the console draws and which language it speaks -- nothing that names code
#: to run (``BASH_ENV``, ``ENV``, ``LD_*``, ``PATH``, a ``ZDOTDIR``...).
CONSOLE_KEEP = frozenset({"TERM", "COLORTERM", "LANG", "LANGUAGE", "TERM_PROGRAM", "TERM_PROGRAM_VERSION",
                          "NAVIGATOR"})
#: A root console's ``PATH``: sudo's ``secure_path``, never the user's.
SECURE_PATH = "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
#: How long a root console hung up on has to go before it is killed.
CONSOLE_GRACE = 1.0


class WithFd:
    """An op's answer that hands a file descriptor over too: sent beside the
    reply with ``SCM_RIGHTS``, then closed here."""

    def __init__(self, value: Any, fd: int) -> None:
        self.value = value
        self.fd = fd


def console_environment(passwd: Any, sent: dict[str, str]) -> dict[str, str]:
    """A root console's environment, as ``sudo -i`` gives one: the target
    user's own HOME, USER, LOGNAME, SHELL and a secure PATH, and of *sent*
    only :data:`CONSOLE_KEEP` and the ``LC_*`` locale."""
    env = {name: str(value) for name, value in sent.items()
           if (name in CONSOLE_KEEP or (name.startswith("LC_") and name[3:].isalpha()))
           and isinstance(value, str) and "\0" not in value}
    env.update(HOME=passwd.pw_dir, USER=passwd.pw_name, LOGNAME=passwd.pw_name,
               SHELL=passwd.pw_shell, PATH=SECURE_PATH)
    return env


def pack_stat(st: os.stat_result) -> list[Any]:
    """*st* as JSON can carry it: its ten fields, and the extra ones it has by name."""
    return [list(st), {name: getattr(st, name) for name in STAT_EXTRA if hasattr(st, name)}]


def unpack_stat(value: list[Any]) -> os.stat_result:
    """The ``os.stat_result`` :func:`pack_stat` made *value* of."""
    return os.stat_result(tuple(value[0]), value[1])


def send(stream: IO[bytes], message: dict[str, Any], payload: bytes = b"") -> None:
    """Write *message* and its *payload* to *stream* as one frame -- a four-byte length, the JSON, the payload
    (its ``size`` added to the message) -- and flush."""
    if payload:
        message = {**message, "size": len(payload)}
    body = json.dumps(message).encode()
    view = memoryview(struct.pack(">I", len(body)) + body + payload)
    while view:
        written = stream.write(view)
        view = view[len(view) if written is None else written:]
    stream.flush()


def _exact(stream: IO[bytes], count: int) -> bytes:
    data = b""
    while len(data) < count:
        piece = stream.read(count - len(data))
        if not piece:
            raise EOFError
        data += piece
    return data


def receive(stream: IO[bytes]) -> tuple[dict[str, Any], bytes]:
    """One message and its payload; ``EOFError`` at the end."""
    (length,) = struct.unpack(">I", _exact(stream, 4))
    message = json.loads(_exact(stream, length))
    size = message.get("size", 0)
    return message, _exact(stream, size) if size else b""


class _Helper:
    def __init__(self, trusted: frozenset[int] | None = None) -> None:
        from navigator.lib.drives.local import LOCAL

        self.drive = LOCAL
        #: Whose symbolic links a step that changes the disk may follow.
        self.trusted = frozenset({0, asker()}) if trusted is None else trusted
        #: Open files, by the number the client knows them by.
        self.files: dict[int, IO[bytes]] = {}
        self.next = 1
        #: ``write_file``'s text, gathered before it is written.
        self.pending: dict[int, tuple[IO[bytes], str]] = {}
        #: Services' journals followed as root, by pid: ended with the helper.
        self.journals: dict[int, Any] = {}
        #: Root consoles, by pid, and the directory of each one's rc files.
        self.consoles: dict[int, str] = {}

    @staticmethod
    def _where(path: str) -> Any:
        from navigator.lib.drives.location import Location

        return Location.of(Path(path))

    @contextmanager
    def _pinned(self, path: str, follow: bool = False) -> Iterator[str]:
        """*path* as a name to change it by, every directory on the way held
        open and reached through no link but a trusted one.  *follow* goes
        through a link at the end too, so the last name is never a link
        followed.  Raises ``ELOOP`` for another user's link."""
        if not PINNABLE:
            yield path
            return
        if not os.path.isabs(path):
            raise OSError(errno.EINVAL, "Not an absolute path", path)
        held = [os.open("/", os.O_PATH | os.O_DIRECTORY)]
        try:
            pending = [part for part in path.split("/") if part not in ("", ".")]
            links = 0
            name = "."
            while pending:
                part = pending.pop(0)
                if part == "..":
                    if len(held) > 1:
                        os.close(held.pop())
                    name = "."
                    continue
                last = not pending
                try:
                    fd = os.open(part, os.O_PATH | os.O_NOFOLLOW, dir_fd=held[-1])
                except FileNotFoundError:
                    if last:
                        name = part
                        break
                    raise
                st = os.fstat(fd)
                if stat.S_ISLNK(st.st_mode) and (follow or not last):
                    os.close(fd)
                    if st.st_uid not in self.trusted:
                        raise OSError(errno.ELOOP, "Not following a symbolic link another user owns", path)
                    links += 1
                    if links > MAX_LINKS:
                        raise OSError(errno.ELOOP, os.strerror(errno.ELOOP), path)
                    target = os.readlink(part, dir_fd=held[-1])
                    if target.startswith("/"):
                        while len(held) > 1:
                            os.close(held.pop())
                    pending[:0] = [piece for piece in target.split("/") if piece not in ("", ".")]
                    name = "."
                    continue
                if last:
                    os.close(fd)
                    name = part
                    break
                held.append(fd)
                name = "."
            yield f"/proc/self/fd/{held[-1]}/{name}"
        finally:
            for fd in held:
                os.close(fd)

    def _keep(self, handle: IO[bytes]) -> int:
        number, self.next = self.next, self.next + 1
        self.files[number] = handle
        return number

    # -- the ops -----------------------------------------------------------------

    def stat(self, path: str) -> Any:
        return pack_stat(self.drive.stat(self._where(path)))

    def lstat(self, path: str) -> Any:
        return pack_stat(self.drive.lstat(self._where(path)))

    def lexists(self, path: str) -> bool:
        return os.path.lexists(path)

    def exists(self, path: str) -> bool:
        return os.path.exists(path)

    def is_dir(self, path: str) -> bool:
        return os.path.isdir(path)

    def is_link(self, path: str) -> bool:
        return os.path.islink(path)

    def names(self, path: str) -> list[str]:
        return self.drive.names(self._where(path))

    def children(self, path: str) -> list[Any]:
        return [[name, pack_stat(st) if isinstance(st, os.stat_result)
                 else {"errno": st.errno, "strerror": st.strerror}]
                for name, st in self.drive.children(self._where(path))]

    def readlink(self, path: str) -> str:
        return os.readlink(path)

    def listing(self, path: str, show_hidden: bool, sort: str, free: bool, options: dict[str, Any]) -> Any:
        """A panel's read of *path*, as the disk's own (``listing.read_listing``),
        its entries packed: a panel browsing as root (``RootSiteDrive.scan``)."""
        from navigator.lib.drives.listing import read_listing

        entries, error, space = read_listing(Path(path), show_hidden, sort, free=free, **options)
        # A list, not a tuple: a tuple answered is ``(value, payload)``.
        return [[[entry.name, entry.is_dir, entry.size, entry.mode, entry.mtime, entry.is_link,
                 entry.link_target, entry.uid, entry.gid, entry.counted, entry.nlink] for entry in entries], error, space]

    def realpath(self, path: str) -> str:
        return str(Path(path).resolve())

    def writable(self, path: str) -> bool:
        return os.access(path, os.W_OK)

    def mkdir(self, path: str, mode: int) -> None:
        with self._pinned(path) as there:
            os.mkdir(there, mode)

    def makedirs(self, path: str) -> None:
        parts = [part for part in path.split("/") if part]
        for count in range(1, len(parts) + 1):
            with self._pinned("/" + "/".join(parts[:count])) as there:
                try:
                    os.mkdir(there)
                except FileExistsError:
                    if not os.path.isdir(there):
                        raise

    def rmdir(self, path: str) -> None:
        with self._pinned(path) as there:
            os.rmdir(there)

    def unlink(self, path: str) -> None:
        with self._pinned(path) as there:
            os.unlink(there)

    def rename(self, source: str, dest: str) -> None:
        with self._pinned(source) as old, self._pinned(dest) as new:
            os.rename(old, new)

    def replace(self, source: str, dest: str) -> None:
        with self._pinned(source) as old, self._pinned(dest) as new:
            os.replace(old, new)

    def symlink(self, target: str, path: str) -> None:
        with self._pinned(path) as there:
            os.symlink(target, there)

    def link(self, source: str, dest: str) -> None:
        with self._pinned(source) as old, self._pinned(dest) as new:
            os.link(old, new, follow_symlinks=False)

    def chmod(self, path: str, mode: int) -> None:
        # No lchmod on Linux: the file itself held open, so a link put in
        # its place after the check is not what is changed.
        with self._pinned(path, follow=True) as there:
            if not PINNABLE:
                os.chmod(there, mode)
                return
            fd = os.open(there, os.O_PATH | os.O_NOFOLLOW)
            try:
                if stat.S_ISLNK(os.fstat(fd).st_mode):
                    raise OSError(errno.ELOOP, os.strerror(errno.ELOOP), path)
                os.chmod(f"/proc/self/fd/{fd}", mode)
            finally:
                os.close(fd)

    def chown(self, path: str, uid: int, gid: int, follow: bool) -> None:
        # Followed here, the end is never a link: changed as named.
        with self._pinned(path, follow=follow) as there:
            os.chown(there, uid, gid, follow_symlinks=not PINNABLE and follow)

    def kill(self, pid: int, signal: int) -> None:
        """Utilities > Process list's signal, to a process the user could not
        signal.  Never init, nor this helper, nor what started it."""
        if pid <= 1 or pid in (os.getpid(), os.getppid()):
            raise OSError(errno.EPERM, "Navigator does not signal that process", str(pid))
        os.kill(pid, signal)

    # Utilities > Services: a closed list of managers, each with its closed
    # list of verbs, on a checked name -- as ``kill`` refuses init.  The
    # command line is always the backend's, never the client's.

    def service(self, manager: str, verb: str, unit: str) -> None:
        """*verb* done to *unit* by *manager*'s backend (``systemctl``,
        ``rc-service``/``rc-update``), for a service the user could not start,
        stop, enable... alone."""
        from navigator.lib.system import rootservices as services

        backend = self._backend(manager)
        if verb not in backend.verbs:
            raise OSError(errno.EINVAL, "Not something Navigator does to a service", str(verb))
        backend.act(services.Unit(self._name(backend, unit), backend=backend.name), verb)

    def service_states(self, manager: str) -> dict[str, list[str]]:
        """Services' states the user may not read (runit's ``supervise/``):
        *manager*'s own fixed status command, run as root; no name or
        command comes from the client."""
        backend = self._backend(manager)
        if not backend.states_need_root:
            raise OSError(errno.EINVAL, "That manager's states are everyone's to read", str(manager))
        return {name: list(state) for name, state in backend.states().items()}

    def after_edit(self, manager: str) -> None:
        """Services' F4: what makes an edit saved as root count -- systemd's
        daemon-reload; nothing for a manager that needs nothing."""
        backend = self._backend(manager)
        if backend.reload_after_edit:
            backend.after_edit(False)

    def journal_follow(self, unit: str, path: str, lines: int) -> int:
        """Services' F3 *As root*: ``journalctl --follow`` on *unit*, written
        into *path* -- an existing file of the asking user's, never a link,
        never created -- until :meth:`journal_stop` or this helper's end."""
        from navigator.lib.system.rootservices import systemd

        name = self._name(systemd.BACKEND, unit)
        with self._pinned(path) as there:
            flags = os.O_WRONLY | os.O_APPEND | (os.O_NOFOLLOW if PINNABLE else 0)
            fd = os.open(there, flags)
        try:
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode) or info.st_uid not in self.trusted:
                raise OSError(errno.EPERM, "Not a file of the user's to write the journal into", path)
            import subprocess

            process = subprocess.Popen(systemd.journal_argv(name, False, int(lines)), stdout=fd,
                                       stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True,
                                       env={**os.environ, "SYSTEMD_PAGER": "", "SYSTEMD_COLORS": "0"})
        finally:
            os.close(fd)
        self.journals[process.pid] = process
        return process.pid

    def journal_stop(self, pid: int) -> None:
        """The journal :meth:`journal_follow` started as *pid* ended; any
        other number is no business of this op's."""
        from navigator.lib.system import rootservices as services

        process = self.journals.pop(int(pid), None)
        if process is not None:
            services.stop_process(process)

    def console(self, nonce: str, cwd: str, columns: int, lines: int, env: dict[str, str],
                feeds_zoxide: bool = False) -> WithFd:
        """Utilities > *Elevate root access*: the console's shell as root, on
        a pty of its own, its master handed back -- no program but the
        helper's user's login shell (bash, zsh or sh; bash otherwise), with
        Navigator's hook written into a directory of root's, root's own
        environment (:func:`console_environment`) and in *cwd* if it can be
        reached through no other user's link, else root's home."""
        import pty
        import pwd
        import re

        from navigator.lib.system import subshell
        from navkit.process import set_winsize

        if not re.fullmatch(r"[0-9a-f]{8,64}", nonce):
            raise OSError(errno.EINVAL, "Not a console's nonce")
        passwd = pwd.getpwuid(os.getuid())
        shell = passwd.pw_shell if Path(passwd.pw_shell).name in ("bash", "zsh", "sh", "dash") else None
        shell = shell or shutil.which("bash", path=SECURE_PATH) or "/bin/sh"
        directory = tempfile.mkdtemp(prefix="navigator-root-shell-")
        try:
            argv, extra = subshell.shell_argv(shell, Path(directory), nonce, bool(feeds_zoxide))
            extra.pop("NAV_USER_ZDOTDIR", None)
            environment = {**console_environment(passwd, dict(env)), **extra}

            def start(there: str) -> tuple[int, int]:
                pid, master = pty.fork()
                if pid == 0:  # the shell; never returns
                    try:
                        try:
                            os.chdir(there)
                        except OSError:
                            os.chdir(passwd.pw_dir)
                        os.execve(argv[0], argv, environment)
                    finally:
                        os._exit(127)
                return pid, master

            try:
                with self._pinned(cwd, follow=True) as there:
                    pid, master = start(there)
            except OSError:
                pid, master = start(passwd.pw_dir)  # cwd unreachable, or through another user's link
        except BaseException:
            shutil.rmtree(directory, ignore_errors=True)
            raise
        try:
            set_winsize(master, int(columns), int(lines))
        except OSError:
            pass
        self.consoles[pid] = directory
        return WithFd([pid, Path(argv[0]).name], master)

    def console_stop(self, pid: int) -> None:
        """A root console :meth:`console` started is hung up on; any other
        number is no business of this op's."""
        directory = self.consoles.pop(int(pid), None)
        if directory is not None:
            _end_console(int(pid), directory)

    def _reap_consoles(self) -> None:
        """Root consoles that ended by themselves (``exit`` typed): collected,
        and their rc files removed."""
        for pid in list(self.consoles):
            try:
                done, _ = os.waitpid(pid, os.WNOHANG)
            except ChildProcessError:
                done = pid
            if done:
                shutil.rmtree(self.consoles.pop(pid), ignore_errors=True)

    def _stop_consoles(self) -> None:
        while self.consoles:
            _end_console(*self.consoles.popitem())

    def _stop_journals(self) -> None:
        from navigator.lib.system import rootservices as services

        while self.journals:
            services.stop_process(self.journals.popitem()[1])

    @staticmethod
    def _backend(manager: str) -> Any:
        from navigator.lib.system import rootservices as services

        backend = services.BACKENDS.get(manager) if isinstance(manager, str) else None
        if backend is None:
            raise OSError(errno.EINVAL, "Not a service manager Navigator knows", str(manager))
        return backend

    @staticmethod
    def _name(backend: Any, unit: str) -> str:
        if not isinstance(unit, str) or not backend.valid_name(unit) or not backend.installed(unit):
            raise OSError(errno.EINVAL, "Not a service's name", str(unit))
        return unit

    def utime(self, path: str, atime_ns: int, mtime_ns: int, follow: bool) -> None:
        with self._pinned(path, follow=follow) as there:
            os.utime(there, ns=(atime_ns, mtime_ns), follow_symlinks=not PINNABLE and follow)

    # Extended attributes (and the ACLs in them) and inode flags, Alt+E's:
    # each on the name _pinned gives, whose end is never a link followed.

    def listxattr(self, path: str, follow: bool) -> list[str]:
        with self._pinned(path, follow=follow) as there:
            return os.listxattr(there, follow_symlinks=not PINNABLE and follow)

    def getxattr(self, path: str, name: str, follow: bool) -> tuple[None, bytes]:
        with self._pinned(path, follow=follow) as there:
            return None, os.getxattr(there, name, follow_symlinks=not PINNABLE and follow)

    def setxattr(self, path: str, name: str, follow: bool, data: bytes = b"") -> None:
        with self._pinned(path, follow=follow) as there:
            os.setxattr(there, name, data, follow_symlinks=not PINNABLE and follow)

    def removexattr(self, path: str, name: str, follow: bool) -> None:
        with self._pinned(path, follow=follow) as there:
            os.removexattr(there, name, follow_symlinks=not PINNABLE and follow)

    def get_flags(self, path: str, follow: bool) -> int:
        from navigator.lib.file_ops import fsflags

        with self._pinned(path, follow=follow) as there:
            return fsflags.get_flags(there, follow=not PINNABLE and follow)

    def set_flags(self, path: str, flags: int, follow: bool) -> None:
        from navigator.lib.file_ops import fsflags

        with self._pinned(path, follow=follow) as there:
            fsflags.set_flags(there, flags, follow=not PINNABLE and follow)

    def copystat(self, source: str, dest: str, follow: bool) -> None:
        try:
            with self._pinned(dest, follow=follow) as there:
                shutil.copystat(source, there, follow_symlinks=follow)
        except OSError:
            pass

    def open_read(self, path: str) -> int:
        return self._keep(open(path, "rb"))

    def open_write(self, path: str, append: bool, mode: int) -> int:
        # LocalDrive's flags, the end not a link: a trusted one is followed
        # by _pinned, and one put there since is refused (O_NOFOLLOW).
        with self._pinned(path, follow=True) as there:
            flags = os.O_WRONLY | os.O_CREAT | (os.O_APPEND if append else os.O_TRUNC)
            if PINNABLE:
                flags |= os.O_NOFOLLOW
            return self._keep(os.fdopen(os.open(there, flags, mode), "wb"))

    def open_update(self, path: str) -> int:
        """F3's Shift+F2 *As root*: an existing file opened to be written in
        place -- never created, never truncated, the end not a link (as
        ``open_write``), and only a regular file."""
        with self._pinned(path, follow=True) as there:
            flags = os.O_RDWR
            if PINNABLE:
                flags |= os.O_NOFOLLOW
            fd = os.open(there, flags)
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            os.close(fd)
            raise OSError(errno.EINVAL, "Not a regular file", path)
        return self._keep(os.fdopen(fd, "r+b", buffering=0))

    def write_at(self, handle: int, offset: int, data: bytes = b"") -> int:
        """*data* at *offset*, the file's position untouched: F3's bytes typed in hex."""
        return os.pwrite(self.files[handle].fileno(), data, offset)

    def read(self, handle: int, count: int) -> tuple[None, bytes]:
        return None, self.files[handle].read(count)

    def read_at(self, handle: int, offset: int, count: int) -> tuple[None, bytes]:
        """*count* bytes at *offset*, the file's position untouched: F3's chunks."""
        return None, os.pread(self.files[handle].fileno(), count, offset)

    def write(self, handle: int, data: bytes) -> int:
        return self.files[handle].write(data)

    def sync(self, handle: int) -> None:
        self.drive.sync(self.files[handle])

    def close(self, handle: int) -> None:
        file = self.files.pop(handle, None)
        self.pending.pop(handle, None)
        if file is not None:
            file.close()

    def begin_text(self, path: str) -> int:
        """``write_file``'s first half: somewhere private to gather the text in."""
        handle = tempfile.TemporaryFile()
        number = self._keep(handle)
        self.pending[number] = (handle, path)
        return number

    def write_text(self, handle: int, backup: bool, check_lock: bool = False) -> None:
        """``write_file``'s second half: the text gathered put in its file, as
        the editor writes one -- in a single rename, owner and mode kept.
        *check_lock* where the asking Navigator could not look itself."""
        from navigator.lib.editor.save import write_file

        file, path = self.pending.pop(handle)
        self.files.pop(handle, None)
        try:
            file.seek(0)
            # Locks were asked about by the Navigator asking, where it could:
            # the lock it holds itself would refuse this process.  Its links
            # resolved here, through trusted ones only, not by write_file.
            with self._pinned(path, follow=True) as there:
                write_file(Path(there), iter(lambda: file.read(1 << 20), b""), None, backup,
                           check_lock=check_lock, follow=not PINNABLE)
        finally:
            file.close()


#: What a client may ask for: the names of :class:`_Helper`'s ops.
OPS = frozenset(
    name for name, value in vars(_Helper).items()
    if not name.startswith("_") and callable(value)
)


def _end_console(pid: int, directory: str) -> None:
    """*pid*'s session hung up, killed after :data:`CONSOLE_GRACE` if it is
    still there, collected; its rc files removed."""
    import signal
    import time

    try:
        os.killpg(pid, signal.SIGHUP)
        os.killpg(pid, signal.SIGCONT)
    except OSError:
        pass
    deadline = time.monotonic() + CONSOLE_GRACE
    while True:
        try:
            done, _ = os.waitpid(pid, os.WNOHANG)
        except ChildProcessError:
            break
        if done:
            break
        if time.monotonic() >= deadline:
            try:
                os.killpg(pid, signal.SIGKILL)
            except OSError:
                pass
            try:
                os.waitpid(pid, 0)
            except ChildProcessError:
                pass
            break
        time.sleep(0.02)
    shutil.rmtree(directory, ignore_errors=True)


def serve(reader: IO[bytes], writer: IO[bytes]) -> None:
    """Answer the requests read from *reader* on *writer* until the end; the journals followed and consoles
    run as root end with it."""
    helper = _Helper()
    try:
        _serve(helper, reader, writer)
    finally:
        # A journal followed as root ends with the helper, never left behind,
        # and so does a root console.
        helper._stop_journals()
        helper._stop_consoles()


def _send_fd(writer: IO[bytes], fd: int) -> None:
    """*fd* to the client, on the socket *writer* writes to, after the reply
    just flushed: one byte with ``SCM_RIGHTS``."""
    import socket

    sock = socket.socket(fileno=os.dup(writer.fileno()))
    try:
        socket.send_fds(sock, [b"F"], [fd])
    finally:
        sock.close()


def _serve(helper: _Helper, reader: IO[bytes], writer: IO[bytes]) -> None:
    writer.write(READY)
    writer.flush()
    while True:
        try:
            message, payload = receive(reader)
        except EOFError:
            return
        helper._reap_consoles()
        op = message.get("op")
        args = message.get("args", {})
        if payload:
            args["data"] = payload
        method: Callable[..., Any] | None = getattr(helper, op, None) if op in OPS else None
        try:
            if method is None:
                raise OSError(22, f"unknown request {op!r}")
            value = method(**args)
        except OSError as error:
            send(writer, {"errno": error.errno, "strerror": error.strerror or str(error),
                          "filename": error.filename and str(error.filename)})
            continue
        except Exception as error:  # noqa: BLE001 - said to the client, never lost
            send(writer, {"errno": 5, "strerror": f"{type(error).__name__}: {error}", "filename": None})
            continue
        if isinstance(value, WithFd):
            try:
                send(writer, {"ok": value.value, "fd": True})
                _send_fd(writer, value.fd)
            finally:
                os.close(value.fd)
        elif isinstance(value, tuple):
            send(writer, {"ok": value[0]}, value[1])
        else:
            send(writer, {"ok": value})


def main() -> None:
    """The helper's entry point: serve on standard input and output."""
    serve(sys.stdin.buffer, sys.stdout.buffer)


if __name__ == "__main__":
    main()
