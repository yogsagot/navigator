"""Reading the letters off the loop: a panel's scan asks for its directory
(cheaply: the root is found and the request queued), one thread of the
plugin's own runs the command, coalescing requests for the same directory,
and the panels are painted again once a directory's letters are new."""

from __future__ import annotations

import os
import threading
import time
from collections.abc import Callable
from pathlib import Path

from navigator_plugin_vcs import backends
from navigator_plugin_vcs.marks import Repository, entries_of

#: How long requests are gathered before one is read: a burst of scans reads once.
DEBOUNCE = 0.15

#: Each directory read -> its entries' letters.  Replaced whole, never changed in place.
MARKS: dict[str, dict[str, str]] = {}


class Refresher:
    """The plugin's one reading thread."""

    def __init__(self, repaint: Callable[[], None], ignored: Callable[[], bool]) -> None:
        self._repaint = repaint
        self._ignored = ignored
        self._wanted: dict[str, Repository] = {}
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._stopped = False
        self._thread = threading.Thread(target=self._run, name="plugin-vcs", daemon=True)
        self._thread.start()

    def want(self, directory: Path, repository: Repository) -> None:
        with self._lock:
            self._wanted[os.fspath(directory)] = repository
        self._wake.set()

    def stop(self) -> None:
        self._stopped = True
        self._wake.set()

    def _run(self) -> None:
        global MARKS
        while not self._stopped:
            self._wake.wait()
            if self._stopped:
                return
            time.sleep(DEBOUNCE)
            self._wake.clear()
            with self._lock:
                wanted, self._wanted = self._wanted, {}
            changed = False
            for directory, repository in wanted.items():
                changes = backends.status(repository.backend, repository.root, Path(directory),
                                          ignored=self._ignored())
                marks = {} if changes is None else entries_of(changes, repository.root, Path(directory))
                if MARKS.get(directory) != marks:
                    MARKS = {**MARKS, directory: marks}
                    changed = True
            if changed:
                self._repaint()


def forget() -> None:
    global MARKS
    MARKS = {}
