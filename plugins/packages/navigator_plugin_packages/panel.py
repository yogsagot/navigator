"""The *Package* column: each file's owning package.

The package database (:mod:`.index`) takes a few seconds to read the first
time -- dpkg's lists hold hundreds of thousands of paths -- so a panel's scan
never waits for it: the annotator notes each entry's real directory, starts
the reading on a thread of its own when the database is not read (or changed
since), and the column looks the owner up when it is painted.  When the
reading is done the panels are painted again.  rpm, which is asked per
directory, is asked on the scan thread and its answers kept with the entries.
"""

from __future__ import annotations

import os
import threading
from collections.abc import Callable
from typing import Any

from navigator_plugin_packages import index

KEY = "plugin_packages"

_reading = threading.Lock()
_busy = False


def _read_in_background(database: index.Index, done: Callable[[], None]) -> None:
    global _busy
    with _reading:
        if _busy:
            return
        _busy = True

    def work() -> None:
        global _busy
        try:
            database.fresh()
        finally:
            with _reading:
                _busy = False
            done()

    threading.Thread(target=work, name="plugin-packages-index", daemon=True).start()


def make_annotator(repaint: Callable[[], None]) -> Callable[[Any, list[Any]], None]:
    def annotate(location: Any, entries: list[Any]) -> None:
        database = index.system_index()
        if database is None or (location is not None and not location.is_local):
            return
        if isinstance(database, index.RpmIndex):
            by_directory: dict[str, list[Any]] = {}
            for entry in entries:
                directory = getattr(entry, "directory", None) or (location.local if location is not None else None)
                if entry.name != ".." and directory is not None:
                    by_directory.setdefault(os.fspath(directory), []).append(entry)
            for directory, group in by_directory.items():
                owners = database.owners(directory, [entry.name for entry in group])  # type: ignore[arg-type]
                for entry in group:
                    if entry.name in owners:
                        entry.extra = entry.extra or {}
                        entry.extra[KEY] = ("", owners[entry.name])
            return
        if not database.current:
            _read_in_background(database, repaint)
        real: dict[str, str] = {}
        for entry in entries:
            if entry.name == "..":
                continue
            directory = getattr(entry, "directory", None) or (location.local if location is not None else None)
            if directory is None:
                continue
            key = os.fspath(directory)
            if key not in real:
                real[key] = os.path.realpath(key)
            entry.extra = entry.extra or {}
            entry.extra[KEY] = (real[key], "")
    return annotate


def owner_of(entry: Any) -> str:
    extra = getattr(entry, "extra", None)
    found = extra.get(KEY) if extra else None
    if not found:
        return ""
    directory, known = found
    if known:
        return known
    database = index.system_index()
    return database.owner(directory, entry.name) if database is not None and database.read else ""


def sort_key(entry: Any) -> Any:
    owner = owner_of(entry)
    return owner.casefold() if owner else None
