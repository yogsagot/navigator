"""A song's tags, read and written with mutagen: artist, album, title,
track, disc, year, genre, and its length.  Read once per file and kept, by
path, size and time; a file mutagen cannot read has no tags, never an error.
Everything here blocks: a thread's work."""

from __future__ import annotations

import os
import threading
from collections import OrderedDict
from dataclasses import dataclass, field
from pathlib import Path

#: The names a sound file whose tags this reads has.
MASKS = (".mp3", ".flac", ".ogg", ".oga", ".opus", ".m4a", ".m4b", ".mp4", ".aac", ".wma", ".ape", ".wv", ".mpc",
         ".aiff", ".aif", ".dsf")
CACHE_SIZE = 20_000
#: The tags the box edits and the rename knows, by mutagen's "easy" names.
EDITED = ("title", "artist", "album", "albumartist", "date", "tracknumber", "discnumber", "genre")


def available() -> str | None:
    try:
        import mutagen  # noqa: F401
    except ImportError:
        return "mutagen is not installed (pip install mutagen)"
    return None


def is_audio(name: str) -> bool:
    return name.lower().endswith(MASKS)


def _number(text: str) -> tuple[int, int]:
    """``3/12`` as (3, 12); ``3`` as (3, 0); nothing as (0, 0)."""
    first, _, total = (text or "").partition("/")
    try:
        return int(first.strip() or 0), int(total.strip() or 0)
    except ValueError:
        return 0, 0


@dataclass(frozen=True)
class Facts:
    tags: dict[str, str] = field(default_factory=dict, hash=False, compare=True)
    length: float = 0.0

    def get(self, name: str) -> str:
        return self.tags.get(name, "")

    @property
    def track(self) -> tuple[int, int]:
        return _number(self.get("tracknumber"))

    @property
    def disc(self) -> int:
        return _number(self.get("discnumber"))[0]

    @property
    def year(self) -> str:
        return self.get("date")[:4]


def read(path: Path | str) -> Facts:
    try:
        import mutagen

        found = mutagen.File(path, easy=True)
    except Exception:  # mutagen's many kinds, for a file it cannot read
        return Facts()
    if found is None:
        return Facts()
    tags: dict[str, str] = {}
    for key in EDITED:
        try:
            value = found.get(key) if found.tags is not None else None
        except Exception:
            value = None
        if value:
            tags[key] = str(value[0] if isinstance(value, list) else value)
    length = float(getattr(getattr(found, "info", None), "length", 0.0) or 0.0)
    return Facts(tags, length)


_cache: OrderedDict[tuple[str, int, int], Facts] = OrderedDict()
_lock = threading.Lock()


def facts(path: Path | str) -> Facts:
    try:
        info = os.stat(path)
    except OSError:
        return Facts()
    key = (os.fspath(path), info.st_size, info.st_mtime_ns)
    with _lock:
        found = _cache.get(key)
        if found is not None:
            _cache.move_to_end(key)
            return found
    found = read(path)
    with _lock:
        _cache[key] = found
        while len(_cache) > CACHE_SIZE:
            _cache.popitem(last=False)
    return found


def write(path: Path | str, changes: dict[str, str]) -> None:
    """*changes* (easy tag names -> values; "" removes the tag) written into *path*.  Raises ``OSError``
    or ``ValueError`` with mutagen's reason."""
    import mutagen

    try:
        found = mutagen.File(path, easy=True)
    except Exception as error:
        raise ValueError(str(error) or type(error).__name__) from error
    if found is None:
        raise ValueError("not a sound file mutagen can write")
    if found.tags is None:
        found.add_tags()
    for key, value in changes.items():
        if value:
            found[key] = value
        elif key in found:
            del found[key]
    try:
        found.save()
    except Exception as error:
        raise ValueError(str(error) or type(error).__name__) from error


def length_text(seconds: float) -> str:
    if seconds <= 0:
        return ""
    whole = int(round(seconds))
    hours, rest = divmod(whole, 3600)
    return f"{hours}:{rest // 60:02d}:{rest % 60:02d}" if hours else f"{rest // 60}:{rest % 60:02d}"


def fields(facts_: Facts) -> dict[str, str]:
    """What ``[F:name]`` can put in a new name: the tags, the track and disc numbers two digits wide."""
    track, _total = facts_.track
    return {"artist": facts_.get("artist"), "album": facts_.get("album"), "albumartist": facts_.get("albumartist"),
            "title": facts_.get("title"), "track": f"{track:02d}" if track else "", "disc": str(facts_.disc or ""),
            "year": facts_.year, "genre": facts_.get("genre")}


def forget(path: Path | str) -> None:
    """*path*'s facts dropped (written since)."""
    with _lock:
        for key in [key for key in _cache if key[0] == os.fspath(path)]:
            del _cache[key]
