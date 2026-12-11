"""The Language Server Protocol's wire and its places: framing, positions, URIs.

**Framing** is JSON-RPC 2.0 behind HTTP-like headers -- ``Content-Length: N``,
a blank line, then N bytes of UTF-8 JSON (:func:`encode`, :class:`Reader`).

**Positions** are a line and a *character*, and what a character counts is
negotiated (``general.positionEncodings``): UTF-16 code units unless the
server agrees to something else.  The editor's lines are Python strings,
indexed by code point, so :func:`to_character`/:func:`from_character` convert
one line's index each way.  ``utf-32`` is code points, nothing to convert;
``utf-8`` is bytes.  A byte the file had that was not UTF-8 (a
``surrogateescape`` character, ``U+DC80``..``U+DCFF``) is sent as ``U+FFFD``,
one unit in every encoding, so every place stays where it was.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib.parse import quote, unquote, urlparse

#: The encodings offered, best first: code points are what the editor counts.
ENCODINGS = ("utf-32", "utf-16", "utf-8")


def encode(message: dict[str, Any]) -> bytes:
    """*message* framed for the server's standard input."""
    body = json.dumps(message, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return b"Content-Length: %d\r\n\r\n" % len(body) + body


class Reader:
    """Messages out of the bytes a server writes, however they are cut.

    :meth:`feed` takes what arrived and answers every message it completes;
    a message's body that is not JSON is skipped, its length having said
    where the next begins.
    """

    def __init__(self) -> None:
        self._buffer = bytearray()
        self._length: int | None = None

    def feed(self, data: bytes) -> list[dict[str, Any]]:
        """Take *data* and answer the messages it completes, in order."""
        self._buffer += data
        messages = []
        while True:
            if self._length is None:
                end = self._buffer.find(b"\r\n\r\n")
                if end < 0:
                    return messages
                length = None
                for line in bytes(self._buffer[:end]).split(b"\r\n"):
                    name, _, value = line.partition(b":")
                    if name.strip().lower() == b"content-length":
                        try:
                            length = int(value.strip())
                        except ValueError:
                            length = None
                del self._buffer[:end + 4]
                if length is None or length < 0:
                    continue  # a header block with no length: nothing to read by it
                self._length = length
            if len(self._buffer) < self._length:
                return messages
            body = bytes(self._buffer[:self._length])
            del self._buffer[:self._length]
            self._length = None
            try:
                message = json.loads(body.decode("utf-8", "replace"))
            except ValueError:
                continue
            if isinstance(message, dict):
                messages.append(message)


# -- text and positions -----------------------------------------------------------


def clean(text: str) -> str:
    """*text* as it is sent: a byte that was not UTF-8 as ``U+FFFD``."""
    if text.isascii():
        return text
    return "".join("�" if "\udc80" <= char <= "\udcff" else char for char in text)


def _units(char: str, encoding: str) -> int:
    code = ord(char)
    if "\udc80" <= char <= "\udcff":
        code = 0xFFFD
    if encoding == "utf-16":
        return 2 if code > 0xFFFF else 1
    if encoding == "utf-8":
        return 1 if code < 0x80 else 2 if code < 0x800 else 3 if code < 0x10000 else 4
    return 1


def to_character(line: str, index: int, encoding: str) -> int:
    """Index *index* of *line* as the protocol's character offset."""
    index = max(0, min(index, len(line)))
    if encoding == "utf-32" or line.isascii():
        return index
    return sum(_units(char, encoding) for char in line[:index])


def from_character(line: str, character: int, encoding: str) -> int:
    """The protocol's *character* on *line* as an index into it, held
    within the line; an offset inside a character gives that character."""
    if character <= 0:
        return 0
    if encoding == "utf-32" or line.isascii():
        return min(character, len(line))
    count = 0
    for index, char in enumerate(line):
        count += _units(char, encoding)
        if count > character:
            return index
        if count == character:
            return index + 1
    return len(line)


# -- files ------------------------------------------------------------------------


def uri_of(path: Path | str) -> str:
    """*path*, made absolute, as a ``file://`` URI."""
    return "file://" + quote(str(Path(path).absolute()), safe="/~!$&'()*+,;=:@")


def path_of(uri: str) -> Path | None:
    """The local file a ``file://`` *uri* names, else None."""
    parsed = urlparse(uri)
    if parsed.scheme != "file":
        return None
    return Path(unquote(parsed.path))
