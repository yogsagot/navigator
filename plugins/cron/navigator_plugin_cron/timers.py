"""A systemd timer's service, as the cron window needs it: started now (F5), its journal followed in the
viewer (F3) -- *As root*, through Navigator's root helper's ``journal_follow``, when the user reads only their
own lines of it.

The services plugin's code, copied (2026-12-10): the plugins do not depend on each other, so cron works with or
without Services installed.  Only systemd has timers, so only systemd's part is here.
"""

from __future__ import annotations

import asyncio
import atexit
import errno
import grp
import os
import re
import signal
import subprocess
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.system.elevate import ELEVATION
from navigator.widgets.viewer.commands import FollowEnd
from navigator.widgets.viewer.file_window import FileWindow

#: How many of a unit's last journal lines F3 shows before following it (Services' setting's default).
JOURNAL_LINES = 200


@dataclass(frozen=True, slots=True)
class Unit:
    """A timer's service: its name, and whether it is the user's own (``systemctl --user``)."""

    name: str
    user: bool = False


# -- running systemctl and journalctl (the services plugin's ``common``) ---------------------------------


#: How long one command may take before it is given up on.
TIMEOUT = 30.0


#: What a manager's tools say, in English (``LANG=C``), when they refuse a
#: user: systemd's polkit, OpenRC's own checks, the kernel's.
REFUSALS = ("access denied", "interactive authentication required", "permission denied",
            "superuser access required", "must be root", "operation not permitted")


def run(argv: list[str], timeout: float = TIMEOUT) -> subprocess.CompletedProcess[str]:
    """*argv* run with its output gathered, in English so a refusal can be
    read, and given up on after *timeout* seconds.  Raises ``OSError``."""
    environment = {**os.environ, "LANG": "C", "LC_ALL": "C", "SYSTEMD_PAGER": "", "SYSTEMD_COLORS": "0",
                   "EINFO_COLOR": "NO"}
    try:
        return subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=timeout,
                              stdin=subprocess.DEVNULL, env=environment, check=False)
    except subprocess.TimeoutExpired as error:
        raise OSError(errno.ETIMEDOUT, tr("{name} did not answer in time").format(name=argv[0]), argv[0]) from error


def failure(result: subprocess.CompletedProcess[str], name: str) -> OSError:
    """The ``OSError`` a failed command is: ``EPERM`` when the user was
    refused, so it is offered *As root*; ``EIO`` with what it said otherwise."""
    said = (result.stderr or result.stdout or "").strip() or f"exit status {result.returncode}"
    code = errno.EPERM if any(words in said.lower() for words in REFUSALS) else errno.EIO
    return OSError(code, said.splitlines()[-1].strip(" *") if code == errno.EPERM else said, name)


class Follower:
    """A command (``journalctl --follow``) writing into a file, as the user."""

    def __init__(self, argv: list[str], path: Path) -> None:
        with open(path, "ab") as out:
            self.process = subprocess.Popen(argv, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                            env={**os.environ, "SYSTEMD_PAGER": "", "SYSTEMD_COLORS": "0"},
                                            start_new_session=True)

    @property
    def pid(self) -> int:
        """The command's process id."""
        return self.process.pid

    def stop(self) -> None:
        """Ended, and waited for -- on a thread."""
        stop_process(self.process)


def stop_process(process: subprocess.Popen[Any]) -> None:
    """*process* asked to end, killed if it will not, and waited for."""
    if process.poll() is None:
        try:
            process.send_signal(signal.SIGTERM)
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
        except ProcessLookupError:
            pass


# -- systemd (the services plugin's ``systemd``) --------------------------------------------------------


#: The groups whose members read the whole system journal.
JOURNAL_GROUPS = ("systemd-journal", "adm", "wheel")


def journal_argv(name: str, user: bool, lines: int) -> list[str]:
    """``journalctl`` following *name*'s journal, its last *lines* first."""
    return ["journalctl", "--no-pager", "--follow", "--lines", str(max(0, int(lines))), "--output", "short-iso",
            "--user-unit" if user else "--unit", name]


def can_read_journal(unit: Unit) -> bool:
    """Whether the user reads *unit*'s whole journal as they are: their own
    unit's, or root's, or a member of a group journald lets read it all."""
    if unit.user or os.geteuid() == 0:
        return True
    names = set()
    for gid in {*os.getgroups(), os.getegid()}:
        try:
            names.add(grp.getgrgid(gid).gr_name)
        except KeyError:
            continue
    return any(group in names for group in JOURNAL_GROUPS)


def start(unit: Unit) -> None:
    """``systemctl start`` *unit*, as the user, asking no password.  Raises ``OSError`` -- ``EPERM`` when polkit
    refused it."""
    result = run(["systemctl", *(["--user"] if unit.user else []), "--no-ask-password", "start", "--", unit.name])
    if result.returncode != 0:
        raise failure(result, unit.name)


# -- F3: the journal in the viewer (the services plugin's ``journal_window``) ---------------------------


#: How long to wait for ``journalctl``'s first lines before the viewer opens,
#: so it does not open on an empty file and show nothing until the next tick.
FIRST_LINES = 1.5


#: What still runs, stopped at exit if its window never closed.
_LIVE: set[Callable[[], None]] = set()


_LIVE_LOCK = threading.Lock()


def _stop_all() -> None:
    with _LIVE_LOCK:
        stops = list(_LIVE)
        _LIVE.clear()
    for stop in stops:
        try:
            stop()
        except Exception:  # noqa: BLE001 - exiting: nothing to say it to
            pass


def _make_file(unit: Unit) -> Path:
    """An empty file of the user's alone, named after *unit*, to follow."""
    from navigator.lib.system.tempdir import private_dir

    stem = re.sub(r"[^A-Za-z0-9_.@-]", "_", unit.name)[:80]
    fd, name = tempfile.mkstemp(prefix=f"journal-{stem}-", suffix=".log", dir=private_dir())
    os.close(fd)
    return Path(name)


def _first_lines(path: Path, ended: Callable[[], bool]) -> None:
    """Back once *path* holds something, its writer *ended*, or :data:`FIRST_LINES` passed."""
    until = time.monotonic() + FIRST_LINES
    while time.monotonic() < until and not ended():
        try:
            if path.stat().st_size:
                return
        except OSError:
            return
        time.sleep(0.05)


class JournalWindow(FileWindow):
    """The viewer on a unit's journal, following it; closing it stops the follower."""

    def __init__(self, path: Path, *, unit: Unit, stop: Callable[[], None], **kwargs: Any) -> None:
        super().__init__(path, **kwargs)
        self.unit = unit
        self._stop: Callable[[], None] | None = stop
        #: The thread stopping the follower once the window has gone (tests join it).
        self.stopping: threading.Thread | None = None
        self.title = tr("Journal: {unit}").format(unit=unit.name)

    def list_name(self) -> str:
        return self.title

    def short_name(self) -> str:
        return self.unit.name

    # A temporary file: nothing to come back to.

    def remember_history(self) -> None:
        return

    def recall_history(self, *, keep_mode: bool = False) -> None:
        return

    def unmounting(self) -> None:
        super().unmounting()
        stop, self._stop = self._stop, None
        if stop is not None:
            self.stopping = threading.Thread(target=stop, name="nav-journal-stop", daemon=True)
            self.stopping.start()


def _stopper(path: Path, end: Callable[[], None]) -> Callable[[], None]:
    """What ends a follower: *end*, then *path* deleted -- once, from the
    window's close or Navigator's exit, whichever is first."""
    done = threading.Event()

    def stop() -> None:
        if done.is_set():
            return
        done.set()
        with _LIVE_LOCK:
            _LIVE.discard(stop)
        try:
            end()
        finally:
            try:
                path.unlink()
            except OSError:
                pass

    with _LIVE_LOCK:
        _LIVE.add(stop)
    return stop


async def open_journal(window: Any, unit: Unit) -> JournalWindow | None:
    """*unit*'s journal, followed by ``journalctl``, in a viewer on
    *window*'s desktop.  Said in a box when it cannot be; None then."""
    argv, readable = journal_argv(unit.name, unit.user, JOURNAL_LINES), can_read_journal(unit)
    from navigator.lib.viewer import ViewSource

    app = window.application
    desktop = window.parent
    try:
        path = await asyncio.to_thread(_make_file, unit)
    except OSError as error:
        await _say(app, error)
        return None
    stop: Callable[[], None] | None = None
    try:
        root = False
        if not readable and await asyncio.to_thread(ELEVATION.available):
            from navigator.widgets.file_ops.as_root import ask_as_root

            message = tr("Only root and the systemd-journal group read all of {unit}'s journal: "
                         "as you, only your own lines show.").format(unit=unit.name)
            root = await ask_as_root(app, escape_caption(message), title=tr("Journal"))
        if root:
            pid = await asyncio.to_thread(ELEVATION.call, "journal_follow", unit=unit.name, path=str(path),
                                          lines=JOURNAL_LINES)
            ELEVATION.hold()

            def end_as_root() -> None:
                try:
                    ELEVATION.call("journal_stop", pid=pid)
                except OSError:
                    pass  # the helper has gone, and its journals with it
                finally:
                    ELEVATION.unhold()
                    ELEVATION.release()

            stop = _stopper(path, end_as_root)
            await asyncio.to_thread(_first_lines, path, lambda: False)
        else:
            follower = await asyncio.to_thread(Follower, argv, path)
            stop = _stopper(path, follower.stop)
            await asyncio.to_thread(_first_lines, path, lambda: follower.process.poll() is not None)
        source = await asyncio.to_thread(ViewSource, path)
        journal = JournalWindow(path, unit=unit, stop=stop, mode="text", source=source)
    except OSError as error:
        if stop is not None:
            await asyncio.to_thread(stop)
        else:
            path.unlink(missing_ok=True)
        await _say(app, error)
        return None
    desktop.open(journal)
    await journal.on_follow_end(FollowEnd())
    return journal


async def _say(app: Any, error: OSError) -> None:
    await Dialog(title=tr("Journal"), buttons="ok",
                 prompt=escape_caption(error.strerror or str(error))).execute(app)


atexit.register(_stop_all)


__all__ = ["JournalWindow", "Unit", "open_journal", "start"]
