"""Mail files as read-only archives: an ``.eml`` (one message) or an
``.mbox`` (many), opened with Enter like a zip.

Inside an ``.eml`` are its parts; inside an ``.mbox`` one directory a
message, ``NNN YYYY-MM-DD Subject``, holding the same:

* ``message.txt`` -- From, To, Cc, Date and Subject, then the plain-text body;
* ``message.html`` -- the HTML body, when there is one;
* ``message.eml`` -- the message as it is in the file;
* every attachment under its own name (numbered when two share one), a
  forwarded message as ``NAME.eml``, which Enter (or Ctrl+PgDn) goes into.

The file is read once on opening to list what is in it -- an mbox's
messages found by their ``From `` lines a chunk at a time, each parsed --
and a member's bytes are made again from its message when it is read.  Only
the standard library's ``email`` reads it.
"""

from __future__ import annotations

import email.policy
import email.utils
import io
import mimetypes
import re
import time
from dataclasses import dataclass
from email.message import EmailMessage
from email.parser import BytesParser
from pathlib import Path
from typing import IO, Any

from navigator.lib.drives import members
from navigator.lib.drives.arctool import ToolInfo

CHUNK = 1 << 20
#: The headers ``message.txt`` begins with.
SHOWN_HEADERS = ("From", "To", "Cc", "Date", "Subject")
#: Headers of which at least two in a file's first lines make it a message.
_MAIL_HEADERS = (b"from:", b"to:", b"date:", b"subject:", b"received:", b"return-path:", b"message-id:",
                 b"mime-version:", b"delivered-to:")
_HEADER_LINE = re.compile(rb"^[A-Za-z][A-Za-z0-9-]*:")
_UNSAFE = re.compile(r"[/\x00-\x1f\x7f]+")


def is_mbox(head: bytes) -> bool:
    return head.startswith(b"From ")


def is_eml(head: bytes) -> bool:
    """An RFC 822 header block: its first line a header, and two of the usual ones among the first lines."""
    first = head.split(b"\n", 1)[0]
    if not _HEADER_LINE.match(first):
        return False
    lines = [line.split(b":", 1)[0].lower() + b":" for line in head.split(b"\n")[:40] if b":" in line]
    return len({line for line in lines if line in _MAIL_HEADERS}) >= 2


def sniff(path: Path, head: bytes) -> bool:
    return is_mbox(head) or is_eml(head)


def scan_mbox(path: Path, job: Any = None) -> list[tuple[int, int]]:
    """Each message of an mbox as ``(offset, size)`` of its bytes, the ``From `` line left out."""
    starts: list[int] = []
    with open(path, "rb") as stream:
        offset, carry = 0, b"\n"
        while True:
            members.stopped_check(job)
            chunk = stream.read(CHUNK)
            if not chunk:
                break
            data = carry + chunk
            base = offset - len(carry)
            at = data.find(b"\nFrom ")
            while at >= 0:
                starts.append(base + at + 1)
                at = data.find(b"\nFrom ", at + 1)
            offset += len(chunk)
            carry = data[-5:]
        size = offset
        found = []
        for index, start in enumerate(starts):
            stream.seek(start)
            line = stream.readline(4096)
            body = start + len(line)
            end = starts[index + 1] if index + 1 < len(starts) else size
            found.append((body, max(end - body, 0)))
    return found


def _parse(data: bytes) -> EmailMessage:
    return BytesParser(policy=email.policy.default).parsebytes(data)  # type: ignore[return-value]


def _safe(text: str, limit: int = 80) -> str:
    return _UNSAFE.sub("_", " ".join(str(text).split()))[:limit].strip() or "_"


def _when(message: EmailMessage) -> float:
    try:
        moment = email.utils.parsedate_to_datetime(str(message.get("Date", "")))
        return moment.timestamp() if moment else 0.0
    except (TypeError, ValueError, IndexError, OverflowError):
        return 0.0


def _text_of(part: Any) -> str:
    try:
        return part.get_content()
    except (LookupError, ValueError, AssertionError, KeyError):
        payload = part.get_payload(decode=True) or b""
        return payload.decode("utf-8", "replace") if isinstance(payload, bytes) else str(payload)


def message_text(message: EmailMessage) -> bytes:
    """``message.txt``: the chosen headers, then the plain-text body (else a note)."""
    lines = []
    for name in SHOWN_HEADERS:
        value = message.get(name)
        if value:
            lines.append(f"{name}: {' '.join(str(value).split())}")
    try:
        body = message.get_body(preferencelist=("plain",))
    except (KeyError, LookupError):
        body = None
    text = _text_of(body) if body is not None else ""
    return ("\n".join(lines) + "\n\n" + text).encode("utf-8")


def message_html(message: EmailMessage) -> bytes | None:
    try:
        body = message.get_body(preferencelist=("html",))
    except (KeyError, LookupError):
        return None
    if body is None or body.get_content_type() != "text/html":
        return None
    return _text_of(body).encode("utf-8")


def attachments(message: EmailMessage) -> list[tuple[str, Any]]:
    """Each attachment: the name it is listed under (unique, safe) and its part."""
    found: list[tuple[str, Any]] = []
    taken = {"message.txt", "message.html", "message.eml"}
    try:
        parts = list(message.iter_attachments())
    except (KeyError, LookupError, TypeError):
        parts = []
    for number, part in enumerate(parts, 1):
        kind = part.get_content_type()
        name = part.get_filename()
        if kind == "message/rfc822":
            inner = part.get_payload()
            inner = inner[0] if isinstance(inner, list) and inner else inner
            subject = inner.get("Subject", "") if hasattr(inner, "get") else ""
            name = f"{_safe(subject or name or 'forwarded', 60)}.eml"
        elif not name:
            name = f"attachment-{number}{mimetypes.guess_extension(kind) or '.bin'}"
        name = _safe(Path(str(name)).name)
        stem, dot, ext = name.rpartition(".")
        stem, ext = (stem, f".{ext}") if dot and stem else (name, "")
        unique, count = name, 1
        while unique in taken:
            count += 1
            unique = f"{stem} ({count}){ext}"
        taken.add(unique)
        found.append((unique, part))
    return found


def part_bytes(part: Any) -> bytes:
    """An attachment's bytes: decoded, or a forwarded message as it was."""
    if part.get_content_type() == "message/rfc822":
        inner = part.get_payload()
        inner = inner[0] if isinstance(inner, list) and inner else inner
        return inner.as_bytes(policy=email.policy.default) if hasattr(inner, "as_bytes") else b""
    payload = part.get_payload(decode=True)
    if payload is None:
        payload = _text_of(part).encode("utf-8")
    return payload


@dataclass(frozen=True)
class Ref:
    """Where a member's bytes come from: the message's number and what of it."""

    message: int
    what: str  # "txt", "html", "eml", or "part:N"


class MailArchive(members.ListedArchive):
    """An ``.eml`` or ``.mbox``, listed once, its members made again when read."""

    def __init__(self, path: Path, spans: list[tuple[int, int]], single: bool, job: Any = None) -> None:
        self.path = path
        self.spans = spans
        self.single = single
        found: list[ToolInfo] = []
        width = len(str(len(spans)))
        for index, (offset, size) in enumerate(spans):
            members.stopped_check(job)
            data = self._bytes(index)
            message = _parse(data)
            moment = _when(message)
            if single:
                folder = ""
            else:
                date = time.strftime("%Y-%m-%d", time.localtime(moment)) if moment else "0000-00-00"
                folder = f"{index + 1:0{width}d} {date} {_safe(str(message.get('Subject', '')) or '(no subject)', 60)}"
                found.append(ToolInfo(folder, True, mtime=moment, mode=0o40555))
            prefix = f"{folder}/" if folder else ""
            text = message_text(message)
            found.append(ToolInfo(prefix + "message.txt", False, len(text), mtime=moment, mode=0o444,
                                  ref=Ref(index, "txt")))
            html = message_html(message)
            if html is not None:
                found.append(ToolInfo(prefix + "message.html", False, len(html), mtime=moment, mode=0o444,
                                      ref=Ref(index, "html")))
            found.append(ToolInfo(prefix + "message.eml", False, size, mtime=moment, mode=0o444,
                                  ref=Ref(index, "eml")))
            for number, (name, part) in enumerate(attachments(message)):
                found.append(ToolInfo(prefix + name, False, len(part_bytes(part)), mtime=moment, mode=0o444,
                                      ref=Ref(index, f"part:{number}")))
        super().__init__(found)

    def _bytes(self, index: int) -> bytes:
        offset, size = self.spans[index]
        with members.window(self.path, offset, size) as reader:
            return reader.read()

    def open(self, info: ToolInfo) -> IO[bytes]:
        ref: Ref = info.ref
        data = self._bytes(ref.message)
        if ref.what == "eml":
            return io.BytesIO(data)
        message = _parse(data)
        if ref.what == "txt":
            return io.BytesIO(message_text(message))
        if ref.what == "html":
            return io.BytesIO(message_html(message) or b"")
        number = int(ref.what.split(":", 1)[1])
        return io.BytesIO(part_bytes(attachments(message)[number][1]))

    def details(self) -> list[tuple[str, str]]:
        return [("Kind", "mbox" if not self.single else "eml"), ("Files", str(len(self.spans)))]


def open_mail(path: Path, job: Any = None) -> MailArchive:
    """The archive of *path*: an mbox's messages, or one message."""
    with open(path, "rb") as stream:
        head = stream.read(512)
    if is_mbox(head):
        return MailArchive(path, scan_mbox(path, job), single=False, job=job)
    return MailArchive(path, [(0, Path(path).stat().st_size)], single=True, job=job)
