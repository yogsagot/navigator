"""What a picture's EXIF says, read with Pillow: when it was taken, by which
camera, its size and how it is turned.  Read lazily (``Image.open`` reads
the header, not the pixels) and kept, by path, size and time, so a panel
read again does not open each picture again."""

from __future__ import annotations

import datetime
import os
import threading
import time
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

#: The names a picture whose EXIF this reads has.
MASKS = (".jpg", ".jpeg", ".jpe", ".tif", ".tiff", ".webp", ".png", ".heic", ".heif", ".avif", ".dng")

#: How many pictures' facts are kept.
CACHE_SIZE = 20_000

_EXIF_IFD = 0x8769
_DATE_TAKEN = 0x9003
_OFFSET_TAKEN = 0x9011
_DATE_DIGITIZED = 0x9004
_DATE = 0x0132
_MAKE = 0x010F
_MODEL = 0x0110
_ORIENTATION = 0x0112


def available() -> str | None:
    """Why pictures cannot be read here (no Pillow), or None."""
    try:
        import PIL.Image  # noqa: F401
    except ImportError:
        return "Pillow is not installed (pip install Pillow, or navigator-fm[images])"
    return None


def is_picture(name: str) -> bool:
    return name.lower().endswith(MASKS)


@dataclass(frozen=True)
class Facts:
    """A picture's facts: *taken* in seconds (None when it does not say), the
    camera, the size as it is seen (turned by its orientation), the orientation."""

    taken: float | None = None
    camera: str = ""
    width: int = 0
    height: int = 0
    orientation: int = 1


def parse_taken(text: str, offset: str = "") -> float | None:
    """EXIF's ``2026:12:08 10:15:00`` (and ``+02:00``) as seconds; local time without an offset."""
    text = (text or "").strip().rstrip("\x00")
    try:
        moment = datetime.datetime.strptime(text[:19], "%Y:%m:%d %H:%M:%S")
    except ValueError:
        return None
    offset = (offset or "").strip().rstrip("\x00")
    if offset:
        try:
            return datetime.datetime.fromisoformat(moment.isoformat() + offset).timestamp()
        except ValueError:
            pass
    try:
        return time.mktime(moment.timetuple())
    except (OverflowError, ValueError):
        return None


def read(path: Path | str) -> Facts:
    """*path*'s facts, read now; empty facts for a file Pillow cannot read."""
    try:
        from PIL import Image
    except ImportError:
        return Facts()
    try:
        with Image.open(path) as image:
            width, height = image.size
            exif = image.getexif()
            extra = exif.get_ifd(_EXIF_IFD) if exif else {}
    except Exception:
        # Pillow raises many kinds for a file it cannot read; none is the panel's problem.
        return Facts()
    orientation = int(exif.get(_ORIENTATION, 1) or 1) if exif else 1
    if orientation in (5, 6, 7, 8):
        width, height = height, width
    taken = None
    for tag in (_DATE_TAKEN, _DATE_DIGITIZED):
        value = extra.get(tag)
        if value:
            taken = parse_taken(str(value), str(extra.get(_OFFSET_TAKEN, "")))
            if taken is not None:
                break
    if taken is None and exif and exif.get(_DATE):
        taken = parse_taken(str(exif.get(_DATE)))
    make = str(exif.get(_MAKE, "") or "").strip().rstrip("\x00") if exif else ""
    model = str(exif.get(_MODEL, "") or "").strip().rstrip("\x00") if exif else ""
    camera = model if make and model.lower().startswith(make.split()[0].lower()) else f"{make} {model}".strip()
    return Facts(taken, camera, width, height, orientation)


_cache: OrderedDict[tuple[str, int, int], Facts] = OrderedDict()
_lock = threading.Lock()


def facts(path: Path | str) -> Facts:
    """*path*'s facts, from the cache when the file has not changed since."""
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
