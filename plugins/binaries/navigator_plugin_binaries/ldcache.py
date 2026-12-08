"""``/etc/ld.so.cache``: the dynamic linker's list of libraries it knows, by
soname -- glibc's ``glibc-ld.so.cache1.1`` format, alone or after the old
one.  Only the names and paths are read; which of several candidates fits a
binary is decided by reading the candidate's own header (:mod:`.resolve`)."""

from __future__ import annotations

import struct
from pathlib import Path

CACHE = Path("/etc/ld.so.cache")
MAGIC = b"glibc-ld.so.cache1.1"
#: The header after the magic: entry count, string-table length, flags and padding, extension offset, unused.
_HEADER = struct.Struct("<II4xI12x")
_ENTRY = struct.Struct("<iIIIQ")


def entries(data: bytes) -> dict[str, list[str]]:
    """Each soname in a cache file's bytes and the paths given for it, in the cache's order."""
    start = data.find(MAGIC)
    if start < 0:
        return {}
    at = start + len(MAGIC)
    if at + _HEADER.size > len(data):
        return {}
    count, _strings, _extension = _HEADER.unpack_from(data, at)
    at += _HEADER.size
    found: dict[str, list[str]] = {}
    for index in range(min(count, (len(data) - at) // _ENTRY.size)):
        _flags, key, value, _os, _hwcap = _ENTRY.unpack_from(data, at + index * _ENTRY.size)
        name, path = _string(data, start + key), _string(data, start + value)
        if name and path:
            found.setdefault(name, []).append(path)
    return found


def _string(data: bytes, at: int) -> str:
    if not 0 <= at < len(data):
        return ""
    end = data.find(b"\0", at)
    return data[at:end if end >= 0 else len(data)].decode("utf-8", errors="replace")


_loaded: dict[str, list[str]] | None = None


def known(path: Path = CACHE) -> dict[str, list[str]]:
    """The system's cache read once (an empty one where there is none)."""
    global _loaded
    if _loaded is None or path != CACHE:
        try:
            found = entries(path.read_bytes())
        except OSError:
            found = {}
        if path != CACHE:
            return found
        _loaded = found
    return _loaded
