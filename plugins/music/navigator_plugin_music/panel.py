"""Songs in a panel: the annotator (only for a panel showing a music column or sorted by album), the
columns' texts and the order."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navigator_plugin_music import audio

KEY = "plugin_music"


def annotate(location: Any, entries: list[Any]) -> None:
    if location is not None and not location.is_local:
        return
    base = Path(location.local) if location is not None else None
    for entry in entries:
        if entry.is_dir or not audio.is_audio(entry.name):
            continue
        directory = getattr(entry, "directory", None) or base
        if not isinstance(directory, (str, Path)):
            continue
        found = audio.facts(Path(directory) / entry.name)
        if found != audio.Facts():
            entry.extra = entry.extra or {}
            entry.extra[KEY] = found


def facts_of(entry: Any) -> audio.Facts | None:
    extra = getattr(entry, "extra", None)
    return extra.get(KEY) if extra else None


def text(name: str) -> Any:
    def column(entry: Any) -> str:
        found = facts_of(entry)
        if found is None:
            return ""
        if name == "track":
            track, total = found.track
            return (f"{track}/{total}" if total else str(track)) if track else ""
        if name == "length":
            return audio.length_text(found.length)
        return found.get(name)
    return column


def album_key(entry: Any) -> Any:
    found = facts_of(entry)
    if found is None:
        return None
    artist = found.get("albumartist") or found.get("artist")
    return (artist.casefold(), found.get("album").casefold(), found.disc, found.track[0])
