"""Reading a binary at offsets without trusting it: every read is checked
against the file's size, and a short one is :class:`Truncated`, so a header
that points past the end is reported instead of read as zeros."""

from __future__ import annotations

import struct
from typing import BinaryIO

#: How many of anything one table yields at most: symbols, sections, imports.
MAX_ENTRIES = 200_000


class Truncated(ValueError):
    """A read reached past the end of the file, or a table said it was larger than it can be."""


class Reader:
    """A file read at offsets, in one byte order."""

    def __init__(self, stream: BinaryIO, size: int, *, base: int = 0, little: bool = True) -> None:
        self.stream = stream
        self.size = size
        #: Where this reader's offset 0 is in the file: a slice of a fat Mach-O.
        self.base = base
        self.order = "<" if little else ">"

    def with_order(self, little: bool) -> Reader:
        return Reader(self.stream, self.size, base=self.base, little=little)

    def slice(self, base: int, size: int) -> Reader:
        """The part of the file from *base*, *size* long, as a reader of its own."""
        if base < 0 or size < 0 or base + size > self.size:
            raise Truncated(f"a part at {base:#x}, {size} bytes long, is past the end")
        reader = Reader(self.stream, base + size, base=self.base + base, little=self.order == "<")
        reader.size = size
        return reader

    def read(self, offset: int, count: int) -> bytes:
        if offset < 0 or count < 0 or offset + count > self.size:
            raise Truncated(f"{count} bytes at {offset:#x} are past the end ({self.size} bytes)")
        self.stream.seek(self.base + offset)
        data = self.stream.read(count)
        if len(data) != count:
            raise Truncated(f"{count} bytes at {offset:#x} could not be read")
        return data

    def unpack(self, form: str, offset: int) -> tuple:
        form = self.order + form
        return struct.unpack(form, self.read(offset, struct.calcsize(form)))

    def cstring(self, offset: int, limit: int = 4096) -> str:
        """The NUL-ended string at *offset*, at most *limit* bytes, as text."""
        if offset < 0 or offset >= self.size:
            raise Truncated(f"a string at {offset:#x} is past the end")
        data = self.read(offset, min(limit, self.size - offset))
        end = data.find(b"\0")
        return (data if end < 0 else data[:end]).decode("utf-8", errors="replace")


def counted(count: int, size: int, available: int) -> int:
    """*count* entries of *size* bytes, held to what fits in *available* bytes and :data:`MAX_ENTRIES`."""
    if count < 0 or size <= 0:
        return 0
    return min(count, max(available, 0) // size, MAX_ENTRIES)


def hexa(value: int) -> str:
    return f"{value:#x}"
