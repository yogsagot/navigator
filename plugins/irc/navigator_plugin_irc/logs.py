"""Each tab's lines kept on the disk, and read back as the tab's scrollback when it opens again.

A tab's log is ``logs/<network>/<tab>/YYYY-MM-DD.log`` in the plugin's data
directory -- the status's tab is ``status`` -- one plain-text line for each
line shown, as mIRC writes its logs, readable in F3::

    12:00:05 <bob> hello all
    12:00:09 * carol waves
    12:00:12 -NickServ- You are now identified
    12:01:00 *** bob has quit (Ping timeout)
    12:01:02 !!! Cannot send to channel

The formatting codes are left out.  Writing is :class:`LogWriter`'s, one thread
taking lines from a queue (the disk never waits on the loop); reading back
(:func:`tail`) is done on a thread by the window.
"""

from __future__ import annotations

import queue
import re
import threading
from datetime import datetime
from pathlib import Path

from navigator_plugin_irc.formatting import strip
from navigator_plugin_irc.session import Line

__all__ = ["LogWriter", "folder_of", "format_line", "parse_line", "safe_name", "tail"]

_UNSAFE = re.compile(r"[/\\\x00-\x1f:*?\"<>|]")
_LINE = re.compile(r"^(\d\d:\d\d:\d\d) (?:<([^>]*)> (.*)|\* (\S+) (.*)|-([^-\s]*)- (.*)|\*\*\* (.*)|!!! (.*))$")


def safe_name(name: str) -> str:
    """*name* (a network, ``#channel``, a nick) as a directory name: no slash, no leading dot, never empty."""
    cleaned = _UNSAFE.sub("_", name).lstrip(".").strip()
    return cleaned or "_"


def folder_of(root: Path, network: str, buffer: str) -> Path:
    """Where *buffer*'s logs of *network* are, under the logs' *root*."""
    return root / safe_name(network) / (safe_name(buffer) if buffer else "status")


def format_line(line: Line) -> str:
    """*line* as its log line (without the date, which is the file's)."""
    stamp = line.time.astimezone().strftime("%H:%M:%S")
    text = " ".join(strip(line.text).splitlines())
    if line.kind == "message":
        return f"{stamp} <{line.nick}> {text}"
    if line.kind == "action":
        return f"{stamp} * {line.nick} {text}"
    if line.kind == "notice":
        return f"{stamp} -{line.nick}- {text}"
    if line.kind == "error":
        return f"{stamp} !!! {text}"
    return f"{stamp} *** {text}"


def parse_line(text: str, day: str, buffer: str, nick: str = "") -> Line | None:
    """A log line of *day* (``YYYY-MM-DD``) as a :class:`Line` of *buffer* again -- *nick*'s own lines marked
    so -- or None when it is not one.  Events come back as ``info``: their kind is not kept."""
    match = _LINE.match(text.rstrip("\n"))
    if match is None:
        return None
    try:
        when = datetime.fromisoformat(f"{day}T{match.group(1)}").astimezone()
    except ValueError:
        return None
    if match.group(2) is not None:
        speaker = match.group(2)
        return Line(buffer, "message", match.group(3), nick=speaker, time=when, own=bool(nick) and speaker == nick)
    if match.group(4) is not None:
        speaker = match.group(4)
        return Line(buffer, "action", match.group(5), nick=speaker, time=when, own=bool(nick) and speaker == nick)
    if match.group(7) is not None:
        return Line(buffer, "notice", match.group(7), nick=match.group(6), time=when)
    if match.group(8) is not None:
        return Line(buffer, "info", match.group(8), time=when)
    return Line(buffer, "error", match.group(9), time=when)


def tail(root: Path, network: str, buffer: str, count: int, nick: str = "") -> list[Line]:
    """The last *count* lines of *buffer*'s logs, oldest first, across as many days as it takes (newest
    files first).  Touches the disk: call it on a thread."""
    folder = folder_of(root, network, buffer)
    if count <= 0 or not folder.is_dir():
        return []
    found: list[Line] = []
    for path in sorted(folder.glob("????-??-??.log"), reverse=True):
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        day = path.stem
        parsed = [line for line in (parse_line(text, day, buffer, nick) for text in lines) if line is not None]
        found = parsed[-(count - len(found)):] + found
        if len(found) >= count:
            break
    return found[-count:]


class LogWriter:
    """One thread writing log lines in the order they came: :meth:`write` from the loop, never waiting."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self._queue: queue.Queue[tuple[str, str, Line] | None] = queue.Queue()
        self._thread: threading.Thread | None = None
        #: The last failure, said once by whoever reads it; logging goes on with the next line.
        self.error = ""

    def write(self, network: str, buffer: str, line: Line) -> None:
        if self._thread is None:
            self._thread = threading.Thread(target=self._run, name="irc-logs", daemon=True)
            self._thread.start()
        self._queue.put((network, buffer, line))

    def _run(self) -> None:
        while True:
            item = self._queue.get()
            if item is None:
                return
            network, buffer, line = item
            folder = folder_of(self.root, network, buffer)
            path = folder / (line.time.astimezone().strftime("%Y-%m-%d") + ".log")
            try:
                folder.mkdir(parents=True, exist_ok=True)
                with path.open("a", encoding="utf-8") as out:
                    out.write(format_line(line) + "\n")
            except OSError as error:
                self.error = f"{path}: {error.strerror or error}"

    def close(self, timeout: float = 2.0) -> None:
        """Every line queued written, then the thread gone."""
        if self._thread is not None:
            self._queue.put(None)
            self._thread.join(timeout)
            self._thread = None


_WRITER: LogWriter | None = None


def writer() -> LogWriter:
    """The one writer, made at the first line: its root is ``logs`` in the plugin's data directory."""
    global _WRITER
    if _WRITER is None:
        from navigator_plugin_irc.settings import data_folder

        _WRITER = LogWriter(data_folder() / "logs")
    return _WRITER


def close() -> None:
    """The writer's last lines written and its thread gone: the plugin stopping."""
    global _WRITER
    if _WRITER is not None:
        _WRITER.close()
        _WRITER = None
