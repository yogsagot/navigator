"""Doing a refused step again as root: ``sudo``, else ``pkexec``.

A departure -- DOS had no permissions to be refused, so DN never asked.  When
a step on the disk fails with ``EACCES``/``EPERM`` the file manager and the
editor offer *As root*; :data:`ELEVATION` then starts
:mod:`navigator.lib.system.roothelper` under ``sudo -S`` (the password asked in
Navigator's own box and written to sudo's stdin, never kept) or ``pkexec``
(polkit's agent asks), and :class:`~navigator.lib.drives.root.RootDrive` sends
it the steps.  It is Navigator's own code that runs as root, so a copy, an
erase or a save does as root exactly what it does without.

**Everything here blocks**: :meth:`Elevation.begin`, :meth:`~Elevation.answer`
and :meth:`~Elevation.call` run on a thread, never the loop.  The helper is
kept for ``[system] root_timeout`` minutes after its last step -- sudo's own
timestamp -- or closed at the end of each operation when that is 0, and
always at exit.  The ``navigator-elevation`` skill has the rules.
"""

from __future__ import annotations

import errno
import os
import pwd
import selectors
import shutil
import socket
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_noop
from navigator.lib.system import bundle
from navigator.lib.system.roothelper import READY, receive, send
from navigator.settings import ELEVATE
from navigator.lib.system.which import which as _which

#: The tools, in the order ``auto`` tries them.
TOOLS = ("sudo", "pkexec")
#: ``[system] elevate``'s choices, which System Setup's *Root access* buttons are in order.
CHOICES = ELEVATE

#: What sudo is told to prompt with, so its asking can be told from its talk.
MARKER = "\x01navigator-password\x01"
#: How long starting the helper may take once nothing more is asked.
START_TIMEOUT = 120.0

#: The errors a step is offered *As root* for.
REFUSED = frozenset({errno.EACCES, errno.EPERM})

#: The helper's program: ``-I`` so nothing of the user's environment or
#: current directory is imported as root, the package found where this one is.
_ROOT = str(Path(__file__).resolve().parents[3])
_BOOT = (f"import sys; sys.path.insert(0, {_ROOT!r}); "
         "from navigator.lib.system.roothelper import main; main()")


#: What the root helper says in its own words: it is a process of its own,
#: started ``-I`` as root with no catalogues, so its messages come back in
#: English and are translated here, as they arrive (``_helper_text``).  Every
#: sentence ``roothelper.py`` raises is one of these; a test keeps them in step.
HELPER_TEXTS = (
    tr_noop("Not an absolute path"),
    tr_noop("Navigator does not signal that process"),
    tr_noop("Not something Navigator does to a service"),
    tr_noop("That manager's states are everyone's to read"),
    tr_noop("Not a console's nonce"),
    tr_noop("Not a service manager Navigator knows"),
    tr_noop("Not a service's name"),
    tr_noop("Not a regular file"),
    tr_noop("Not a file of the user's to write the journal into"),
    tr_noop("Not following a symbolic link another user owns"),
)


def _helper_text(text: Any) -> Any:
    """The helper's *text* in the user's language, where it is one of
    :data:`HELPER_TEXTS`; the system's own words (``strerror``) as they came."""
    return tr(text) if isinstance(text, str) and text in HELPER_TEXTS else text


#: How long closing waits for the helper step under way before shutting the
#: channel under it, and then again for that step to let go (:meth:`close`).
STEP_WAIT = 1.0


@dataclass
class Asked:
    """Starting the helper wants a password; *wrong* when one was refused."""

    prompt: str
    wrong: bool = False


@dataclass
class Refused:
    """Starting the helper failed, for *reason*."""

    reason: str


#: Starting the helper worked.
READY_STATE = "ready"


def refused(error: BaseException) -> bool:
    """Whether *error* is a refusal *As root* could get past."""
    return isinstance(error, OSError) and error.errno in REFUSED


class Elevation:
    """The one root helper, started on demand and shared by every step."""

    def __init__(self) -> None:
        self._process: subprocess.Popen[bytes] | None = None
        #: Our end of the helper's stdin and stdout, one socket: a pipe could
        #: be opened again through ``/proc/<pid>/fd`` by any process of the
        #: user's and fed requests; a socket cannot (``ENXIO``).
        self._socket: socket.socket | None = None
        self._channel: Any = None
        self._lock = threading.Lock()
        self._stderr = b""
        self._last = 0.0
        #: Files a window keeps open through the helper (F3's): while any
        #: is, neither the idle timeout nor :meth:`release` closes it.
        self._held = 0
        self._reaper: threading.Thread | None = None
        #: The command to start instead of a tool's: the tests run the helper
        #: unprivileged with it.
        self.command: list[str] | None = None

    # -- what there is ---------------------------------------------------------

    def tool(self) -> str | None:
        """The tool ``[system] elevate`` names and is installed, or None."""
        from navigator.settings import SETTINGS

        chosen = SETTINGS.system.elevate
        if chosen == "off":
            return None
        for name in TOOLS if chosen == "auto" else (chosen,):
            if _which(name):
                return name
        return None

    def available(self) -> bool:
        """Whether *As root* may be offered: not root already, and a tool to ask."""
        if self.command is not None:
            return True
        return hasattr(os, "geteuid") and os.geteuid() != 0 and self.tool() is not None

    @property
    def running(self) -> bool:
        """Whether the root helper is up: started, still running and ready for calls."""
        return self._process is not None and self._process.poll() is None and self._ready

    _ready = False
    #: Set by :meth:`close` while it waits for the lock: a step that gets
    #: the lock first refuses rather than goes to the helper.
    _closing = False

    def argv(self, tool: str) -> list[str]:
        """The command line that starts the root helper through *tool* (``sudo`` or ``pkexec``), or
        :attr:`command` when a test set one."""
        # ``-B``: nothing imported as root writes a ``.pyc`` -- it would be
        # root's, in the user's tree (or site-packages), and outlive this.
        helper = [sys.executable, "-I", "-B", "-c", _BOOT]
        if bundle.APPIMAGE is not None:
            # Root cannot read the image's FUSE mount, so it runs the image
            # file, which mounts its own copy; AppRun starts the helper.
            helper = [str(bundle.APPIMAGE), bundle.ROOT_HELPER_ARGUMENT]
        if self.command is not None:
            return list(self.command)
        if tool == "sudo":
            return ["sudo", "-S", "-p", MARKER, "--", *helper]
        return [tool, *helper]

    # -- starting ----------------------------------------------------------------

    def begin(self) -> Asked | Refused | str:
        """Start the helper: :data:`READY_STATE`, a password :class:`Asked`
        for, or why not.  Already running answers ready."""
        with self._lock:
            if self.running:
                return READY_STATE
            self._shut()
            tool = self.tool() if self.command is None else "test"
            if tool is None:
                return Refused("sudo or pkexec is needed to work as root")
            ours, theirs = socket.socketpair()
            try:
                # No terminal of ours for either tool: sudo's asking comes
                # through the pipe, and pkexec -- with no polkit agent, as
                # over ssh -- has no terminal to fall back to asking on, which
                # Navigator is drawing on in raw mode; it refuses instead, and
                # says why.  An agent is the login session's, not the
                # terminal's, so it still asks where there is one.
                self._process = subprocess.Popen(
                    self.argv(tool), stdin=theirs, stdout=theirs,
                    stderr=subprocess.PIPE, start_new_session=True, bufsize=0,
                )
            except OSError as error:
                self._process = None
                ours.close()
                return Refused(error.strerror or str(error))
            finally:
                theirs.close()
            self._socket = ours
            self._channel = ours.makefile("rwb", buffering=0)
            # Nor may a process of the user's attach to this one, or open its
            # /proc files, while it speaks for root.
            _set_dumpable(False)
            self._stderr = b""
            return self._wait()

    def answer(self, password: str | None) -> Asked | Refused | str:
        """Give sudo *password* (None gives up): what :meth:`begin` answers."""
        with self._lock:
            process = self._process
            if process is None:
                return Refused("not started")
            if password is None:
                self._shut()
                return Refused("")
            try:
                assert self._socket is not None
                self._socket.sendall(password.encode() + b"\n")
            except OSError as error:
                self._shut()
                return Refused(error.strerror or str(error))
            return self._wait()

    def _wait(self) -> Asked | Refused | str:
        """Read sudo's talk and the helper's first line until one says what next."""
        process = self._process
        assert process is not None and self._socket is not None and process.stderr is not None
        out, err = self._socket.fileno(), process.stderr.fileno()
        seen_out = b""
        talk_from = len(self._stderr)
        deadline = time.monotonic() + START_TIMEOUT
        with selectors.DefaultSelector() as selector:
            selector.register(out, selectors.EVENT_READ)
            selector.register(err, selectors.EVENT_READ)
            open_fds = {out, err}
            while open_fds:
                left = deadline - time.monotonic()
                if left <= 0:
                    self._shut()
                    return Refused("no answer from the authentication agent")
                for key, _ in selector.select(min(left, 1.0)):
                    # One byte of the helper's at a time, so nothing of what
                    # comes after READY is read past.
                    data = os.read(key.fd, 1 if key.fd == out else 4096)
                    if not data:
                        selector.unregister(key.fd)
                        open_fds.discard(key.fd)
                        continue
                    if key.fd == out:
                        seen_out += data
                        if seen_out == READY:
                            self._started()
                            return READY_STATE
                        if not READY.startswith(seen_out):
                            self._shut()
                            return Refused(seen_out.decode(errors="replace").strip())
                        continue
                    self._stderr += data
                    marker = MARKER.encode()
                    if marker in self._stderr[talk_from:]:
                        before = self._stderr[talk_from:].split(marker)[0].decode(errors="replace")
                        self._stderr = self._stderr.replace(marker, b"\n")
                        user = _user()
                        return Asked(f"[sudo] password for {user}:" if user else "[sudo] password:",
                                     wrong="sorry" in before.lower())
        process.wait()
        reason = self._stderr.decode(errors="replace").strip().splitlines()
        self._shut()
        return Refused(reason[-1] if reason else f"exit status {process.returncode}")

    def _started(self) -> None:
        self._ready = True
        self._last = time.monotonic()
        process = self._process
        assert process is not None and process.stderr is not None
        threading.Thread(target=_drain, args=(process.stderr,), daemon=True, name="root-stderr").start()
        if self._reaper is None or not self._reaper.is_alive():
            self._reaper = threading.Thread(target=self._reap, daemon=True, name="root-reaper")
            self._reaper.start()

    # -- steps -------------------------------------------------------------------

    def call(self, op: str, payload: bytes = b"", **args: Any) -> Any:
        """One step as root: its answer, or the ``OSError`` it raised there."""
        value, _ = self.call_data(op, payload, **args)
        return value

    def call_data(self, op: str, payload: bytes = b"", **args: Any) -> tuple[Any, bytes]:
        """One step as root, as :meth:`call` is, with the bytes the helper sent back beside its answer.  ``OSError``
        when root access is not open, the helper ended, or the step failed there."""
        with self._lock:
            if self._closing or not self.running or self._channel is None:
                raise OSError(errno.EACCES, tr("Root access is not open"), args.get("path"))
            try:
                send(self._channel, {"op": op, "args": args}, payload)
                message, data = receive(self._channel)
            except (OSError, EOFError, ValueError) as error:
                self._shut()
                raise OSError(errno.EIO, tr("The root helper ended: {error}").format(error=error), args.get("path")) from None
            self._last = time.monotonic()
        if "ok" not in message:
            raise OSError(message.get("errno") or errno.EIO, _helper_text(message.get("strerror")),
                          message.get("filename"))
        return message["ok"], data

    def call_fd(self, op: str, **args: Any) -> tuple[Any, int]:
        """One step as root that hands a file descriptor back -- a root
        console's pty master: its answer and the descriptor, received with
        ``SCM_RIGHTS`` right after the reply (the channel reads nothing
        ahead: ``buffering=0``)."""
        with self._lock:
            if self._closing or not self.running or self._channel is None or self._socket is None:
                raise OSError(errno.EACCES, tr("Root access is not open"), args.get("path"))
            try:
                send(self._channel, {"op": op, "args": args})
                message, _ = receive(self._channel)
                fd = -1
                if message.get("fd"):
                    _, fds, _, _ = socket.recv_fds(self._socket, 1, 1)
                    if not fds:
                        raise ValueError("no descriptor came with the answer")
                    fd = fds[0]
            except (OSError, EOFError, ValueError) as error:
                self._shut()
                raise OSError(errno.EIO, tr("The root helper ended: {error}").format(error=error), args.get("path")) from None
            self._last = time.monotonic()
        if "ok" not in message:
            raise OSError(message.get("errno") or errno.EIO, _helper_text(message.get("strerror")),
                          message.get("filename"))
        if fd < 0:
            raise OSError(errno.EIO, tr("The root helper handed no descriptor back"))
        return message["ok"], fd

    # -- ending ------------------------------------------------------------------

    def hold(self) -> None:
        """A file stays open through the helper until :meth:`unhold`."""
        with self._lock:
            self._held += 1

    def unhold(self) -> None:
        """Let go of a file :meth:`hold` kept open."""
        with self._lock:
            self._held = max(0, self._held - 1)

    def release(self) -> None:
        """An operation is over: with ``root_timeout`` 0, close the helper
        now -- unless a window still holds a file open through it."""
        from navigator.settings import SETTINGS

        with self._lock:
            if SETTINGS.system.root_timeout <= 0 and not self._held:
                self._shut()

    def close(self) -> None:
        """The helper ended, waiting only for the step under way.

        **Steps queued for the lock are turned away, not run first**: a
        tree on ``root:///`` asks a directory's children for each row, each
        on its own thread, and the lock is not first come first served --
        quitting waited behind all of them (or more, as they kept coming).

        **Nor does it wait for ever on the step under way**: one stuck in the
        helper -- a directory on a network mount that has stopped answering,
        which a tree on ``root:///`` probes row by row -- held Alt+X with it.
        After :data:`STEP_WAIT` the channel is shut under it, so its read ends
        and it lets go; if even that does not free the lock, closing gives up
        waiting and quitting goes on.
        """
        self._closing = True
        try:
            if not self._lock.acquire(timeout=STEP_WAIT):
                ours = self._socket
                if ours is not None:
                    try:
                        ours.shutdown(socket.SHUT_RDWR)  # wakes the step's read
                    except OSError:
                        pass
                if not self._lock.acquire(timeout=STEP_WAIT):
                    return
            try:
                self._shut()
            finally:
                self._lock.release()
        finally:
            self._closing = False

    def _shut(self) -> None:
        self._held = 0
        process, self._process = self._process, None
        channel, self._channel = self._channel, None
        ours, self._socket = self._socket, None
        self._ready = False
        # The helper ends at the end of its input; root's process cannot be
        # killed by us, and need not be.
        for stream in (channel, ours):
            try:
                if stream is not None:
                    stream.close()
            except OSError:
                pass
        if ours is not None:
            _set_dumpable(True)
        if process is None:
            return
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            try:
                process.kill()
            except OSError:
                pass

    def _reap(self) -> None:
        from navigator.settings import SETTINGS

        while True:
            time.sleep(10)
            minutes = SETTINGS.system.root_timeout
            with self._lock:
                if self._process is None:
                    return
                if minutes > 0 and not self._held and time.monotonic() - self._last > minutes * 60:
                    self._shut()
                    return


def code_paths() -> list[Path]:
    """What the helper runs as root: the interpreter (the name started and
    what it resolves to), this package, and where its imports come from --
    including a virtualenv's ``site-packages``, whose ``.pth`` files run at
    start even under ``-I``."""
    import sysconfig

    if bundle.APPIMAGE is not None:
        # The image file is what root runs (ElevationManager.argv).
        return [bundle.APPIMAGE]
    paths = [Path(sys.executable), Path(sys.executable).resolve(), Path(_ROOT) / "navigator"]
    for key in ("purelib", "platlib"):
        paths.append(Path(sysconfig.get_paths()[key]))
    return list(dict.fromkeys(paths))


def untrusted_code(paths: list[Path] | None = None) -> Path | None:
    """The first of :func:`code_paths` (or *paths*) the user could change --
    their own, or writable by group or others -- else None.

    Root then runs what anything working as the user can rewrite: no worse
    than ``sudo ~/script``, and what a checkout or a virtualenv is, so it is
    said in the question rather than refused.  The packaged install is
    root's and says nothing.  A directory is judged by itself, not every file
    in it."""
    me = os.getuid()
    for path in code_paths() if paths is None else paths:
        try:
            st = path.lstat()
        except OSError:
            continue
        if st.st_uid == me or (st.st_mode & 0o022 and not st.st_mode & 0o1000 and not path.is_symlink()):
            return path
    return None


def _user() -> str:
    """Who sudo asks the password of: the real user, not ``$USER``."""
    try:
        return pwd.getpwuid(os.getuid()).pw_name
    except KeyError:
        return os.environ.get("USER") or ""


#: ``prctl``'s ``PR_SET_DUMPABLE``.
_PR_SET_DUMPABLE = 4


def _set_dumpable(dumpable: bool) -> None:
    """Whether processes of the user's may ptrace this one and open its
    ``/proc/<pid>`` files -- refused while the helper is open, so nothing can
    take over the channel to root through them.  Linux only; elsewhere a
    no-op."""
    if not sys.platform.startswith("linux"):
        return
    try:
        import ctypes

        libc = ctypes.CDLL(None, use_errno=True)
        libc.prctl(_PR_SET_DUMPABLE, int(dumpable), 0, 0, 0)
    except (OSError, AttributeError):
        pass


def _drain(stream: Any) -> None:
    try:
        while stream.read(4096):
            pass
    except (OSError, ValueError):
        pass


#: The one helper.
ELEVATION = Elevation()


__all__ = ["CHOICES", "ELEVATION", "Asked", "Elevation", "READY_STATE", "REFUSED", "Refused", "code_paths",
           "refused", "untrusted_code"]
