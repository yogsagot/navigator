"""mpv, run in the background and told what to play through its JSON IPC socket.

:func:`start` runs ``mpv --idle`` detached -- in a session of its own, no
terminal, its input from nowhere -- listening on a socket in Navigator's
private directory; an mpv already listening there (left playing by the last
session) is used as it is.  :class:`Client` writes commands as JSON lines,
each with a ``request_id``, and a thread of its own reads the answers and
the events: the properties it observes (what is playing, where, the queue,
paused, the volume) are kept in :attr:`Client.state`, and ``on_change`` is
called -- on that thread -- when one changes.
"""

from __future__ import annotations

import itertools
import json
import os
import shlex
import shutil
import socket
import subprocess
import threading
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

#: What the window shows, observed so a change arrives as it happens.
OBSERVED = ("playlist", "playlist-pos", "pause", "time-pos", "duration", "volume", "media-title", "idle-active")


class MpvError(OSError):
    """mpv answered with an error, or could not be reached."""


def socket_path() -> Path:
    from navigator.lib.system.tempdir import private_dir

    return private_dir() / f"mpv-{os.getuid()}.sock"


def missing() -> str:
    """What keeps mpv from playing ("" when nothing does): the command not installed."""
    from navkit.i18n import tr

    return "" if shutil.which("mpv") else tr("the mpv command is not installed (package mpv)")


def start(path: Path, options: str = "", *, wait: float = 5.0) -> None:
    """``mpv --idle`` listening on *path*, unless one already is: blocks until the socket answers."""
    if _answers(path):
        return
    try:
        path.unlink()
    except OSError:
        pass
    argv = ["mpv", "--idle=yes", "--no-terminal", "--force-window=no", f"--input-ipc-server={path}",
            *shlex.split(options)]
    subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     start_new_session=True, close_fds=True)
    end = time.monotonic() + wait
    while time.monotonic() < end:
        if _answers(path):
            return
        time.sleep(0.05)
    raise MpvError("mpv did not start listening")


def _answers(path: Path) -> bool:
    if not path.exists():
        return False
    probe = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        probe.settimeout(1)
        probe.connect(str(path))
        return True
    except OSError:
        return False
    finally:
        probe.close()


class Client:
    """One connection to mpv's socket."""

    def __init__(self, path: Path, on_change: Callable[[str], None] | None = None) -> None:
        self.state: dict[str, Any] = {}
        self.on_change = on_change
        self._ids = itertools.count(1)
        self._waiting: dict[int, tuple[threading.Event, list[Any]]] = {}
        self._lock = threading.Lock()
        self._socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            self._socket.connect(str(path))
        except OSError as error:
            raise MpvError(str(error)) from error
        self.closed = False
        self._reader = threading.Thread(target=self._read, name="plugin-player", daemon=True)
        self._reader.start()
        for number, name in enumerate(OBSERVED, 1):
            self.command("observe_property", number, name)

    def command(self, *words: Any, timeout: float = 5.0) -> Any:
        """mpv's answer to the command *words*; :class:`MpvError` for its error, or none in time."""
        if self.closed:
            raise MpvError("mpv is not running")
        ident = next(self._ids)
        done, answer = threading.Event(), []
        with self._lock:
            self._waiting[ident] = (done, answer)
        line = json.dumps({"command": list(words), "request_id": ident}) + "\n"
        try:
            self._socket.sendall(line.encode())
        except OSError as error:
            self.closed = True
            raise MpvError(str(error)) from error
        if not done.wait(timeout):
            with self._lock:
                self._waiting.pop(ident, None)
            raise MpvError("mpv did not answer")
        reply = answer[0]
        if reply.get("error") not in (None, "success"):
            raise MpvError(str(reply.get("error")))
        return reply.get("data")

    def _read(self) -> None:
        buffer = b""
        while True:
            try:
                data = self._socket.recv(65536)
            except OSError:
                data = b""
            if not data:
                break
            buffer += data
            while b"\n" in buffer:
                line, buffer = buffer.split(b"\n", 1)
                try:
                    message = json.loads(line)
                except ValueError:
                    continue
                self._handle(message)
        self.closed = True
        with self._lock:
            waiting, self._waiting = self._waiting, {}
        for done, answer in waiting.values():
            answer.append({"error": "mpv quit"})
            done.set()
        if self.on_change is not None:
            self.on_change("closed")

    def _handle(self, message: dict[str, Any]) -> None:
        if "request_id" in message and "event" not in message:
            with self._lock:
                found = self._waiting.pop(message["request_id"], None)
            if found is not None:
                found[1].append(message)
                found[0].set()
            return
        if message.get("event") == "property-change":
            name = message.get("name", "")
            self.state[name] = message.get("data")
            if self.on_change is not None:
                self.on_change(name)

    def close(self) -> None:
        self.closed = True
        try:
            self._socket.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        self._socket.close()


def time_text(seconds: Any) -> str:
    try:
        whole = max(0, int(float(seconds)))
    except (TypeError, ValueError):
        return "--:--"
    hours, rest = divmod(whole, 3600)
    return f"{hours}:{rest // 60:02d}:{rest % 60:02d}" if hours else f"{rest // 60}:{rest % 60:02d}"
