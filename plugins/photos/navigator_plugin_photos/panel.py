"""Pictures in a panel: the date taken, camera and size read as the
directory is (the annotator -- registered to run only for a panel showing
one of these columns or sorted by date taken), its columns and its order."""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

from navigator_plugin_photos import exif

KEY = "plugin_photos"


def annotate(location: Any, entries: list[Any]) -> None:
    if location is not None and not location.is_local:
        return
    base = Path(location.local) if location is not None else None
    for entry in entries:
        if entry.is_dir or not exif.is_picture(entry.name):
            continue
        directory = getattr(entry, "directory", None) or base
        if not isinstance(directory, (str, Path)):
            continue
        found = exif.facts(Path(directory) / entry.name)
        if found != exif.Facts():
            entry.extra = entry.extra or {}
            entry.extra[KEY] = found


def facts_of(entry: Any) -> exif.Facts | None:
    extra = getattr(entry, "extra", None)
    return extra.get(KEY) if extra else None


def taken_text(entry: Any) -> str:
    found = facts_of(entry)
    if found is None or found.taken is None:
        return ""
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(found.taken))


def camera_text(entry: Any) -> str:
    found = facts_of(entry)
    return found.camera if found is not None else ""


def size_text(entry: Any) -> str:
    found = facts_of(entry)
    return f"{found.width}×{found.height}" if found is not None and found.width else ""


def taken_key(entry: Any) -> Any:
    found = facts_of(entry)
    return found.taken if found is not None else None
