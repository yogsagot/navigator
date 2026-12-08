"""What F3 shows, before anything paints it: DOS Navigator's ``TFileViewer`` model.

``FVIEWER.PAS`` kept a 32K window onto the file and walked it with
``Seek``, ``MakeLines``, ``CountUp`` and ``CountDown``; this module is those
four and ``SearchFileStr``, with no widget in it, so every rule about where a
line starts can be tested without a screen.

**Positions are byte offsets**, as they were in DN: a view's top is the offset
of the first line it shows, never a line number, so opening a gigabyte costs
nothing and the scroll bar's value is simply how far into the file the view is.
A line number would need the whole file counted first.

**The file is read with ``os.pread``, not mapped.**  ``mmap`` would give
``rfind`` and ``re`` the whole file for free, and a log truncated while it is
mapped then kills Navigator with ``SIGBUS`` on the next repaint.  A cache of
fixed chunks costs a copy and cannot crash.

**Text is UTF-8 and an undecodable byte is CP437.**  That is to say, a byte
that is not part of a valid sequence is drawn as the glyph DOS Navigator would
have drawn for it -- and so is a control character, which DN drew from the
same font -- so a binary looks the way it did in 1995 and a UTF-8 file looks
the way it does in a terminal.
"""

from __future__ import annotations

import contextlib
import concurrent.futures
import errno
import os
import re
import stat
import threading
import unicodedata
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navkit.i18n import tr
from navkit.screen import char_width

from navigator.lib import codepages as _codepages

#: How much the cache reads at once, and how many such chunks it keeps.
CHUNK = 64 * 1024
CACHED_CHUNKS = 32

#: The longest line the viewer will look for the end of.  DN's ``Lines[].Len``
#: was a byte, so an unwrapped line was cut into 255-byte pieces; this is the
#: same cut made for a modern screen, and what stops a minified megabyte on
#: one line from being scanned whole for every row painted.
LINE_LIMIT = 64 * 1024

#: How far back a line start is looked for before giving up and cutting.
#: Past this a line longer than ``LINE_LIMIT`` is still cut into pieces, but
#: the pieces going up need not line up with the ones coming down.
BACK_LIMIT = 16 * LINE_LIMIT

#: How many columns of a long line are decoded to lay it out right to left:
#: what a reordered row paints at its left can come from its far end, past
#: what the screen-sized decoding stops at.  Enough for any line a person
#: reads, short of a megabyte with no newline.
WHOLE_LINE = 16384

#: How much a search reads between two looks at whether it should stop.
SEARCH_WINDOW = 1024 * 1024

#: What a regular file reporting size 0 -- ``/proc``, ``/sys`` -- is read up to.
UNSIZED_LIMIT = 16 * 1024 * 1024

#: Tabs stop every eight columns, as ``MoveStr``'s ``and dx,7`` had them.
TAB = 8

#: What DN's filter puts in place of a byte it hides.
FILTERED = "·"

#: What *Hidden characters* draws for a blank, a tab (its first column; the
#: rest stay blank) and each kind of line ending, as ``(unicode, ascii)`` --
#: in the cell's own colours made faint.  A departure: DN had no such option.
#: ``⏎`` rather than ``↵``, which JetBrainsMono Nerd Font lacks.
HIDDEN_MARKS: dict[str, tuple[str, str]] = {
    " ": ("·", "."),
    "\t": ("→", ">"),
    "\n": ("↓", "$"),
    "\r\n": ("⏎", "$"),
    "\r": ("←", "<"),
}


#: The three filters F6 cycles, by the tag the info line gives each.  DN's
#: third was ``{32-255}``, every byte of a one-byte code page but the
#: controls; in UTF-8 that is every printable character, and says so.
FILTER_TAGS = ("", "{ASCII}", "{Printable}")

#: The glyphs code page 437 puts at 0x00 to 0x1F, which Python's ``cp437``
#: codec decodes as control characters instead.  0x00 is a blank on a VGA.
_CP437_LOW = (
    " ☺☻♥♦♣♠•◘○◙♂♀♪♫☼"
    "►◄↕‼¶§▬↨↑↓→←∟↔▲▼"
)

_EOL = re.compile(rb"[\r\n]")


def cp437(byte: int) -> str:
    """The glyph a VGA in code page 437 shows for *byte*."""
    if byte < 0x20:
        return _CP437_LOW[byte]
    if byte == 0x7F:
        return "⌂"
    return bytes((byte,)).decode("cp437")


#: File > Encoding (Shift+F6): what DN's ``*.XLT`` translation tables were
#: for -- a file in another code page read in the one on the screen.  Every
#: one-byte code page of :data:`navigator.lib.codepages.CODEPAGES` (DN's
#: tables translated a dozen of them; the rest are a departure, asked for),
#: as ``(codec, caption)``.  ``utf-8`` is none: the bytes as they come.
ENCODINGS: tuple[tuple[str, str], ...] = (
    ("utf-8", "UTF-8"),
    *((page.key, page.caption) for page in _codepages.ONE_BYTE),
)


def byte_table(codec: str) -> tuple[str, ...] | None:
    """Every byte's glyph in the one-byte code page *codec* -- DN's ``Xlat``
    table -- or None for UTF-8, which is no table at all.  The controls
    stay what a VGA drew for them, and a byte the code page leaves
    undefined is drawn as code page 437 would."""
    if codec == "utf-8":
        return None
    table = []
    for byte in range(256):
        if byte < 0x20 or byte == 0x7F:
            table.append(cp437(byte))
            continue
        char = bytes((byte,)).decode(codec, errors="replace")
        table.append(cp437(byte) if char == "\ufffd" or char_width(char) != 1 else char)
    return tuple(table)


def save_as(source: Path, target: Path, codec: str = "utf-8", *, as_root: bool = False,
            append: bool = False, limit: int | None = None) -> None:
    """The viewer's *Save as*: *source* written to *target* -- as it is, or
    read in the one-byte *codec* and written in UTF-8, as DN wrote it
    through its ``Xlat`` table.  Through a temporary file beside *target*,
    so a failure leaves nothing half written.  A thread runs it.

    *append* adds to the end of *target* instead (DN's *Append*,
    ``S.Seek(S.GetSize)``), straight into it: there is nothing to rename
    over what is to be kept.  *limit* copies at most that many bytes of
    *source*, the size it had when the save began -- DN's ``Sz`` -- so a
    file appended to itself does not read its own growing tail forever.

    *as_root* writes a target on the disk through the root helper, as the
    editor writes a file there (a departure; :mod:`navigator.lib.system.elevate`)."""
    import tempfile

    from navigator.lib.drives import Location

    if as_root:
        from navigator.lib.drives.root import ROOT_DRIVE

        local = Path(target.local if isinstance(target, Location) else target)
        try:
            if append:
                with ROOT_DRIVE.open_write(Location.of(local), append=True) as out:
                    for block in _blocks(source, codec, limit):
                        out.write(block)
            else:
                ROOT_DRIVE.write_file(local, _blocks(source, codec, limit))
        finally:
            ROOT_DRIVE.release()
        return

    if isinstance(target, Location) and not target.is_local:
        _save_elsewhere(source, target, codec, append=append, limit=limit)
        return
    target = Path(target.local if isinstance(target, Location) else target)
    if append:
        with open(target, "ab") as out:
            for block in _blocks(source, codec, limit):
                out.write(block)
        return
    handle, temp = tempfile.mkstemp(dir=target.parent, prefix=f".{target.name}.")
    try:
        with os.fdopen(handle, "wb") as out:
            for block in _blocks(source, codec, limit):
                out.write(block)
        os.replace(temp, target)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(temp)
        raise


def _blocks(source: Any, codec: str, limit: int | None = None,
            edits: dict[int, int] | None = None) -> Any:
    """*source*'s bytes as *Save as* writes them: at most *limit* of them,
    *edits* laid over them (:func:`overlay`), and recoded from *codec* to
    UTF-8 unless *codec* is UTF-8 -- through one decoder across the blocks,
    so a boundary splits nothing."""
    import codecs

    decoder = None if codec == "utf-8" else codecs.getincrementaldecoder(codec)(errors="replace")
    left = limit
    at = 0
    with _opened(source) as data:
        while left is None or left > 0:
            block = data.read(1 << 16 if left is None else min(1 << 16, left))
            if not block:
                break
            if left is not None:
                left -= len(block)
            if edits:
                block = overlay(block, at, edits)
            at += len(block)
            yield block if decoder is None else decoder.decode(block).encode("utf-8")
    if decoder is not None and (tail := decoder.decode(b"", final=True)):
        yield tail.encode("utf-8")


def _opened(source: Any) -> Any:
    """What *Save as* reads: a file on the disk, or a ``ChunkedSource``'s
    whole file from its drive."""
    stream = getattr(source, "stream", None)
    return stream() if stream is not None else open(source, "rb")


def _save_elsewhere(source: Path, target: Any, codec: str, edits: dict[int, int] | None = None, *,
                   append: bool = False, limit: int | None = None) -> None:
    """:func:`save_as` to another drive: written beside the target under a
    name of its own and renamed over it, as an upload is -- or, with
    *append*, onto its end.  *edits*, bytes typed in hex, are laid over what
    is read (:func:`store_edits`)."""
    import secrets

    from navigator.lib.drives import drive_of

    drive = drive_of(target)
    beside = target.parent / f".{target.name}.nav-{secrets.token_hex(3)}"
    replace = not append and drive.can("rename")
    written = beside if replace else target
    try:
        with drive.open_write(written, append=append) as out:
            for block in _blocks(source, codec, limit, edits):
                out.write(block)
        if replace:
            drive.replace(beside, target)
        drive.finish()
    except BaseException:
        if replace:
            with contextlib.suppress(OSError):
                drive.unlink(beside)
        raise


def overlay(data: bytes, base: int, edits: dict[int, int] | None) -> bytes:
    """*data*, read at *base*, with the bytes of *edits* that fall in it."""
    if not edits:
        return data
    end = base + len(data)
    hits = [(offset - base, byte) for offset, byte in edits.items() if base <= offset < end]
    if not hits:
        return data
    patched = bytearray(data)
    for at, byte in hits:
        patched[at] = byte
    return bytes(patched)


def _overlaid(read: Any, edits: dict[int, int] | None) -> Any:
    """*read* with *edits* laid over what it answers."""
    if not edits:
        return read
    return lambda offset, count: overlay(read(max(0, offset), count), max(0, offset), edits)


def edit_runs(edits: dict[int, int]) -> list[tuple[int, bytes]]:
    """*edits* as ``(offset, bytes)`` runs of neighbouring bytes, in order:
    one write each."""
    runs: list[tuple[int, bytearray]] = []
    for offset in sorted(edits):
        if runs and runs[-1][0] + len(runs[-1][1]) == offset:
            runs[-1][1].append(edits[offset])
        else:
            runs.append((offset, bytearray((edits[offset],))))
    return [(offset, bytes(data)) for offset, data in runs]


class FileChanged(OSError):
    """The file is not the size it was when the viewer opened it: the bytes
    typed would land somewhere else, so nothing is written."""

    def __init__(self, path: Any) -> None:
        super().__init__(errno.ESTALE, "The file has changed since it was opened", str(path))


def store_edits(source: ViewSource, edits: dict[int, int], *, as_root: bool = False) -> None:
    """Shift+F2, ``TFileViewer.WriteModify``: the bytes typed in hex written
    into the file.  A thread runs it.

    A file on the disk is written in place, each run of neighbouring bytes
    one ``pwrite`` -- DN's ``Seek(FilePos); Write(Buf^, BufSize)`` -- so a
    gigabyte costs what was typed, and its inode, owner and links stay.  So
    is one read through a drive that can (``patch_file``: the root helper's,
    *As root*).  Any other drive has no writing in place, so the whole file
    is written beside it with the bytes laid over and renamed over it, as
    *Save as* writes there.  *as_root* writes a file on the disk through the
    root helper (a departure; :mod:`navigator.lib.system.elevate`).

    Raises :class:`FileChanged` if the file is no longer the size it was.
    """
    runs = edit_runs(edits)
    if not runs:
        return
    if isinstance(source, ChunkedSource):
        from navigator.lib.drives import drive_of

        drive = source.drive or drive_of(source.origin)
        if hasattr(drive, "patch_file"):
            drive.patch_file(source.origin, runs, size=source.size)
            return
        if drive.stat(source.origin).st_size != source.size:
            raise FileChanged(source.origin)
        _save_elsewhere(source, source.origin, "utf-8", edits)
        return
    if as_root:
        from navigator.lib.drives.root import ROOT_DRIVE

        try:
            ROOT_DRIVE.patch_file(source.path, runs, size=source.size)
        finally:
            ROOT_DRIVE.release()
        return
    fd = os.open(source.path, os.O_RDWR)
    try:
        if os.fstat(fd).st_size != source.size:
            raise FileChanged(source.path)
        write_runs(fd, runs)
        os.fsync(fd)
    finally:
        os.close(fd)


def write_runs(fd: int, runs: list[tuple[int, bytes]]) -> None:
    """Each ``(offset, bytes)`` run written at its offset, short writes retried."""
    for offset, data in runs:
        while data:
            written = os.pwrite(fd, data, offset)
            offset += written
            data = data[written:]


@dataclass(frozen=True, slots=True)
class Line:
    """One screen row of text: its cells, the bytes it covers, and what follows.

    ``cells`` is one entry per *column*: a character and the offset of the
    byte it came from.  A wide character is followed by ``("", offset)``, the
    column it covers, and a tab by as many blanks as it expands to -- so
    scrolling sideways is a slice, and a search hit is found by offset.
    """

    cells: tuple[tuple[str, int], ...]
    start: int
    next: int


class ViewSource:
    """A file, read in cached chunks, and walked in lines."""

    def __init__(self, path: Path | str):
        self.path = Path(path)
        #: The code page the bytes are read in (:func:`byte_table`); None is UTF-8.
        self.table: tuple[str, ...] | None = None
        self._fd: int | None = None
        self._chunks: OrderedDict[int, bytes] = OrderedDict()
        self._data: bytes | None = None
        self._eol_cache: tuple[int, int, int] | None = None
        self._start_edits()
        info = os.stat(self.path)
        if not stat.S_ISREG(info.st_mode):
            # A fifo would block the loop on the first read, a device might
            # never end: DN refused anything that was not a file as well.
            raise OSError(21 if stat.S_ISDIR(info.st_mode) else 22,
                          tr("Not a regular file"), str(self.path))
        self._open()
        self.size = info.st_size
        if self.size == 0:
            # /proc and /sys report nothing and produce plenty.
            self._data = self._read_all()
            self.size = len(self._data)

    # -- reading ---------------------------------------------------------------

    def _open(self) -> int:
        if self._fd is None:
            self._fd = os.open(self.path, os.O_RDONLY)
        return self._fd

    def close(self) -> None:
        """Let the file go.  A later read opens it again."""
        if self._fd is not None:
            os.close(self._fd)
            self._fd = None
        self._chunks.clear()

    def _read_all(self) -> bytes:
        parts, total = [], 0
        fd = self._open()
        while total < UNSIZED_LIMIT:
            part = os.read(fd, min(CHUNK, UNSIZED_LIMIT - total))
            if not part:
                break
            parts.append(part)
            total += len(part)
        return b"".join(parts)

    def _chunk(self, index: int) -> bytes:
        chunk = self._chunks.get(index)
        if chunk is not None:
            self._chunks.move_to_end(index)
            return chunk
        chunk = self._patched(index, os.pread(self._open(), CHUNK, index * CHUNK))
        self._chunks[index] = chunk
        if len(self._chunks) > CACHED_CHUNKS:
            self._chunks.popitem(last=False)
        return chunk

    # -- following a file that grows ------------------------------------------
    #
    # View > *Follow end* (Ctrl+T), ``tail -f``: a departure, DN's viewer took
    # the size once.  The size is looked at again and what it changed undone:
    # the last chunk was cached short and would stay short, and a file cut
    # shorter (a log rotated, truncated) has nothing cached that still holds.

    def refresh(self, new_size: int | None = None) -> str:
        """The size looked at again -- ``fstat`` on the open descriptor, one
        call, or *new_size* as a thread found it -- and ``"grew"``,
        ``"shrank"`` or ``"same"``.  A file read whole (``/proc``) stays as
        it is, unless it was an empty file that has since been written to,
        which is read as any other from then on."""
        if new_size is None:
            if self._data is not None and self._data:
                return "same"
            new_size = os.fstat(self._open()).st_size
        if self._data is not None:
            if not new_size:
                return "same"
            self._data = None
        return self._resized(new_size)

    def _resized(self, new_size: int) -> str:
        old = self.size
        if new_size == old:
            return "same"
        if new_size > old:
            if old:
                self._chunks.pop((old - 1) // CHUNK, None)
        else:
            self._chunks.clear()
        self._eol_cache = None
        self.size = new_size
        return "grew" if new_size > old else "shrank"

    @property
    def can_follow(self) -> bool:
        """Whether there is a size to look at again: not a ``/proc`` file
        read whole, which has none."""
        return self._data is None or not self._data

    def peek(self, offset: int) -> int | None:
        """The byte at *offset* if it is already in memory, else None -- never
        a read: what a tooltip asks from the loop, where a disk may not be
        waited on.  What is on screen was just read, so it is there."""
        if not 0 <= offset < self.size:
            return None
        if self._data is not None:
            return self._data[offset] if offset < len(self._data) else None
        chunk = self._chunks.get(offset // CHUNK)
        index = offset % CHUNK
        return chunk[index] if chunk is not None and index < len(chunk) else None

    def read(self, offset: int, count: int) -> bytes:
        """Up to *count* bytes at *offset*, never past the size taken at open.

        Short if the file shrank since: a truncated log shows what is left
        rather than failing, which is the other half of not mapping it.
        """
        offset = max(0, offset)
        count = min(count, self.size - offset)
        if count <= 0:
            return b""
        if self._data is not None:
            return self._data[offset:offset + count]
        first, last = offset // CHUNK, (offset + count - 1) // CHUNK
        if first == last:
            base = first * CHUNK
            return self._chunk(first)[offset - base:offset - base + count]
        data = b"".join(self._chunk(i) for i in range(first, last + 1))
        start = offset - first * CHUNK
        return data[start:start + count]

    # -- hex editing -----------------------------------------------------------
    #
    # DN's ``HexEdit``: bytes typed over in hex mode, kept until Shift+F2's
    # ``WriteModify`` stores them.  DN changed its 1K buffer and asked on every
    # ``Seek`` out of it; here there is no such buffer, so the bytes typed are
    # an overlay -- ``edits``, laid over every chunk as it is read and over
    # one already cached as it is typed -- and the question waits for Store or
    # close (a departure).  Everything that reads through the cache (rows,
    # lines, ``peek``) shows them; a thread reading on its own is handed a copy.

    def _start_edits(self) -> None:
        #: Offset -> the byte typed there, for every byte that now differs
        #: from the file's.
        self.edits: dict[int, int] = {}
        #: Offset -> the file's own byte, for every byte ever typed over.
        self.originals: dict[int, int] = {}
        #: ``(offset, byte before)`` per byte typed: what Ctrl+Z undoes (a
        #: departure: DN had no undo).
        self._undo: list[tuple[int, int]] = []

    @property
    def editable(self) -> bool:
        """Whether bytes may be typed over: a file of a known size.  A
        ``/proc`` file read whole has none to write back to."""
        return self._data is None and self.size > 0

    @property
    def edited(self) -> bool:
        """Whether any byte differs from the file's."""
        return bool(self.edits)

    @property
    def can_undo(self) -> bool:
        """Whether there is a byte typed (or reverted) to take back."""
        return bool(self._undo)

    def _patched(self, index: int, chunk: bytes) -> bytes:
        """*chunk* (number *index*) as read, with the bytes typed over in it."""
        if not self.edits:
            return chunk
        base = index * CHUNK
        hits = [(offset - base, byte) for offset, byte in self.edits.items()
                if base <= offset < base + len(chunk)]
        if not hits:
            return chunk
        data = bytearray(chunk)
        for at, byte in hits:
            data[at] = byte
        return bytes(data)

    def _show(self, offset: int, byte: int) -> None:
        """*byte* at *offset* in a cached chunk, if there is one."""
        index, at = divmod(offset, CHUNK)
        chunk = self._chunks.get(index)
        if chunk is not None and at < len(chunk):
            self._chunks[index] = chunk[:at] + bytes((byte,)) + chunk[at + 1:]
        self._eol_cache = None

    def _set(self, offset: int, byte: int) -> None:
        if byte == self.originals[offset]:
            self.edits.pop(offset, None)
        else:
            self.edits[offset] = byte
        self._show(offset, byte)

    def patch(self, offset: int, byte: int) -> bool:
        """*byte* typed at *offset*.  Only a byte already read can be typed
        over -- one on screen is -- so this never reads; False if it is not."""
        if not self.editable:
            return False
        current = self.peek(offset)
        if current is None:
            return False
        # Never typed over before, what shows is the file's own.
        self.originals.setdefault(offset, current)
        self._undo.append((offset, current))
        self._set(offset, byte)
        return True

    def revert(self, offset: int) -> bool:
        """The file's own byte back at *offset*, undoably; False if it was not changed."""
        if offset not in self.edits:
            return False
        current = self.edits[offset]
        self._undo.append((offset, current))
        self._set(offset, self.originals[offset])
        return True

    def undo(self) -> int | None:
        """The last byte typed taken back; its offset, or None with nothing to undo."""
        if not self._undo:
            return None
        offset, byte = self._undo.pop()
        self._set(offset, byte)
        return offset

    def stored(self, written: dict[int, int]) -> None:
        """The bytes *written* are in the file now: the file's own from here,
        and nothing typed before is left to undo.  A byte typed while they
        were being written stays an edit."""
        for offset, byte in written.items():
            self.originals[offset] = byte
            if self.edits.get(offset) == byte:
                del self.edits[offset]
        self.originals = {offset: self.originals[offset] for offset in self.edits}
        self._undo = []

    # -- lines ---------------------------------------------------------------

    def _eol(self, offset: int) -> tuple[int, int]:
        """Where the line holding *offset* ends, and where the next one starts.

        The end is the terminator's offset, or ``LINE_LIMIT`` past the line's
        start, or the end of the file.  Remembered for the last line asked
        about, because a wrapped line asks once per row.
        """
        cached = self._eol_cache
        # At the end itself only when a terminator is there: at a cut, the
        # end of one piece is the start of the next, which has its own end.
        if cached is not None and cached[0] <= offset and (
            offset < cached[1] or (offset == cached[1] and cached[2] > cached[1])
        ):
            return cached[1], cached[2]
        limit = min(self.size, offset + LINE_LIMIT)
        pos = offset
        while pos < limit:
            block = self.read(pos, min(4096, limit - pos))
            if not block:
                break
            match = _EOL.search(block)
            if match is not None:
                eol = pos + match.start()
                follow = self.read(eol, 2)
                nxt = eol + (2 if follow == b"\r\n" else 1)
                self._eol_cache = (offset, eol, nxt)
                return eol, nxt
            pos += len(block)
        self._eol_cache = (offset, limit, limit)
        return limit, limit

    def line(self, offset: int, width: int | None = None, *,
             filter: int = 0, max_cols: int | None = None) -> Line | None:
        """The row that starts at *offset*, or ``None`` past the end.

        With *width* the row is wrapped at that many columns; without, it runs
        to the end of its line, and *max_cols* stops the decoding once that
        many columns are known -- what a screen needs, when the rest would only
        be clipped.
        """
        if offset >= self.size:
            return None
        eol, nxt = self._eol(offset)
        data = self.read(offset, eol - offset)
        cells: list[tuple[str, int]] = []
        stop = decode_cells(data, offset, cells, filter=filter, width=width,
                            max_cols=None if width else max_cols, table=self.table)
        if width and stop < eol:
            # A character wider than the whole row still has to be passed,
            # or the viewer would stand on it forever.
            return Line(tuple(cells), offset, max(stop, offset + 1))
        return Line(tuple(cells), offset, max(nxt, offset + 1))

    def prev_line_start(self, offset: int, width: int | None = None) -> int:
        """Where the row before the one starting at *offset* starts.

        DN's ``ScrollUp``: back past the terminator ending the previous line,
        back again to the one before *that*, and then -- when wrapping -- walk
        forward row by row from the hard line start and keep the last row
        that starts before *offset*.
        """
        if offset <= 0:
            return 0
        offset = min(offset, self.size)
        end = offset
        tail = self.read(end - 2, 2) if end >= 2 else self.read(0, end)
        if tail.endswith(b"\r\n"):
            end -= 2
        elif tail.endswith((b"\n", b"\r")):
            end -= 1
        hard = self._hard_start(end)
        if end > hard:
            # Line up with the pieces a line longer than LINE_LIMIT was cut
            # into coming down.
            hard += (end - 1 - hard) // LINE_LIMIT * LINE_LIMIT
        start = hard
        while True:
            row = self.line(start, width, max_cols=1)
            if row is None or row.next >= offset or row.next <= start:
                return start
            start = row.next

    def _hard_start(self, end: int) -> int:
        """The offset just after the last line break before *end*."""
        lo = max(0, end - BACK_LIMIT)
        pos = end
        while pos > lo:
            begin = max(lo, pos - 4096)
            block = self.read(begin, pos - begin)
            at = max(block.rfind(b"\n"), block.rfind(b"\r"))
            if at >= 0:
                return begin + at + 1
            pos = begin
        return lo

    def line_start(self, offset: int, width: int | None = None) -> int:
        """The start of the row holding the byte at *offset*."""
        offset = max(0, min(offset, self.size))
        if offset == 0:
            return 0
        return self.prev_line_start(offset + 1, width)

    def last_page_top(self, rows: int, width: int | None = None) -> int:
        """The top that puts the last row of the file on the last screen row."""
        top = self.size
        for _ in range(max(1, rows)):
            if top <= 0:
                return 0
            top = self.prev_line_start(top, width)
        return top

    # -- searching -----------------------------------------------------------

    def find(self, pattern: re.Pattern[bytes], start: int, *, backward: bool = False,
             span: int = 64, job: SearchJob | None = None,
             edits: dict[int, int] | None = None) -> tuple[int, int] | None:
        """The first match at or after *start*, or the last one before it.

        *span* is the longest a match can be, which is how far consecutive
        windows overlap so that none is missed across a boundary.  A byte
        before each window is read too, for a whole-word lookbehind to see.

        *job*, when given, is told where the search has got to after every
        window and asked whether to stop -- ``SearchFileStr``'s gauge and
        its ``CancelSearch``.  A stopped search answers ``None``, and the job
        says it was stopped.

        *edits* are the bytes typed in hex and not stored yet, as
        :attr:`edits` was when the search began: a copy, since the loop may
        type more while this thread reads.
        """
        # Its own descriptor and no cache: this runs on a thread while the
        # loop goes on painting through the shared one.
        if self._data is not None:
            data_all = self._data

            def read(offset: int, count: int) -> bytes:
                offset = max(0, offset)
                return data_all[offset:offset + count]
        else:
            fd = os.open(self.path, os.O_RDONLY)

            def read(offset: int, count: int) -> bytes:
                offset = max(0, offset)
                return os.pread(fd, max(0, min(count, self.size - offset)), offset)
        try:
            return self._find(_overlaid(read, edits), pattern, start, backward, span, job or SearchJob())
        finally:
            if self._data is None:
                os.close(fd)

    def _find(self, read, pattern, start, backward, span, job):
        window = SEARCH_WINDOW
        if not backward:
            pos = max(0, start)
            while pos < self.size:
                job.position = pos
                if job.stopped:
                    return None
                lead = 1 if pos > 0 else 0
                data = read(pos - lead, window + span + lead)
                match = pattern.search(data, lead)
                if match is not None and match.start() - lead < window:
                    return pos - lead + match.start(), match.end() - match.start()
                pos += window
            return None
        pos = min(start, self.size)
        while pos > 0:
            job.position = pos
            if job.stopped:
                return None
            lo = max(0, pos - window)
            lead = 1 if lo > 0 else 0
            data = read(lo - lead, pos - lo + span + lead)
            found = None
            for match in pattern.finditer(data, lead):
                if lo - lead + match.start() >= pos:
                    break
                found = match
            if found is not None:
                return lo - lead + found.start(), found.end() - found.start()
            pos = lo
        return None


class NotYet(Exception):
    """A chunk of a :class:`ChunkedSource` that is not here yet: asked for
    already, and the source will say when it lands.  Whatever needed it is
    done again then."""

    def __init__(self, index: int) -> None:
        super().__init__(f"chunk {index} is on its way")
        self.index = index


#: How many chunks a source read across a network keeps: a round trip is
#: dear, memory is not -- 32 MiB at 64 KiB a chunk.
REMOTE_CACHED_CHUNKS = 512

#: How many chunks past the one asked for are asked for with it.
READ_AHEAD = 3

class MemorySource(ViewSource):
    """Bytes held in memory, viewed as a file is: the dBase viewer's memo.

    DN's ``TMemoStream`` under a ``TNFileViewer`` (``DBVIEW.PAS``'s
    ``ViewMemo``): the memo has no file of its own -- the ``.fpt`` holds every
    record's -- so its bytes are read once and shown from here.  Every read,
    the lines and the search already take a source read whole (``_data``, as
    ``/proc``'s files are); there is no descriptor, nothing grows, and
    nothing is typed over."""

    def __init__(self, data: bytes, name: str) -> None:
        self.path = Path(name)
        self.table = None
        self._fd = None
        self._chunks: OrderedDict[int, bytes] = OrderedDict()
        self._data = bytes(data)
        self._eol_cache = None
        self._start_edits()
        self.size = len(self._data)

    def close(self) -> None:
        """Nothing to let go."""

    def refresh(self, new_size: int | None = None) -> str:
        return "same"

    @property
    def editable(self) -> bool:
        return False


#: The threads chunks are fetched on: few, as every one is a round trip
#: on one connection.
_FETCHERS = concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="nav-view-fetch")


class ChunkedSource(ViewSource):
    """A file on another drive, read a chunk at a time as it is looked at.

    What F3 opens on a server, instead of fetching the whole file first. A
    read that needs a chunk not here raises :class:`NotYet` after asking for
    it -- and the few after it -- on a thread; *arrived*, set by the viewer,
    is called (on that thread) when it lands, so the viewer can paint again
    and do over what was interrupted.  Never blocks the loop.

    *reader* is the drive's random-access handle (``Drive.open_random``):
    ``read_at(offset, count)`` and ``close()``, one read at a time.  Search
    runs on a thread of its own and reads through it directly, waiting.
    """

    remote = True

    def __init__(self, origin: Any, size: int, reader: Any) -> None:
        self.origin = origin
        self.path = Path(origin.name)
        self.table = None
        self._fd = None
        self._chunks: OrderedDict[int, bytes] = OrderedDict()
        self._data = None
        self._eol_cache = None
        self._start_edits()
        self.size = size
        self._reader = reader
        #: One read at a time on *reader*: made here, not on first use, as
        #: both fetchers can be first.
        self._reader_lock = threading.Lock()
        self._lock = threading.Lock()
        self._landed: dict[int, bytes] = {}
        self._asked: set[int] = set()
        self._failed: OSError | None = None
        self._closed = False
        #: Called on the fetching thread once a chunk is in.
        self.arrived: Any = None
        #: The drive *Save as* reads the whole file from, when not *origin*'s
        #: own (the root helper's, for a file opened *As root*).
        self.drive: Any = None

    def _chunk(self, index: int) -> bytes:
        chunk = self._chunks.get(index)
        if chunk is not None:
            self._chunks.move_to_end(index)
            return chunk
        with self._lock:
            chunk = self._landed.pop(index, None)
            failed = self._failed
        if chunk is not None:
            chunk = self._patched(index, chunk)
            self._chunks[index] = chunk
            if len(self._chunks) > REMOTE_CACHED_CHUNKS:
                self._chunks.popitem(last=False)
            return chunk
        if failed is not None:
            raise failed
        last = max(0, (self.size - 1) // CHUNK)
        for wanted in range(index, min(last, index + READ_AHEAD) + 1):
            if wanted not in self._chunks:
                self._ask(wanted)
        raise NotYet(index)

    def _ask(self, index: int) -> None:
        with self._lock:
            if index in self._asked or index in self._landed:
                return
            self._asked.add(index)
        _FETCHERS.submit(self._fetch, index)

    def _fetch(self, index: int) -> None:
        if self._closed:
            return
        try:
            data = self.read_blocking(index * CHUNK, CHUNK)
        except OSError as error:
            with self._lock:
                self._failed = error
                self._asked.discard(index)
        else:
            with self._lock:
                self._landed[index] = data
                self._asked.discard(index)
        arrived = self.arrived
        if arrived is not None and not self._closed:
            arrived()

    def read_blocking(self, offset: int, count: int) -> bytes:
        """Bytes straight from the drive, waiting: never on the loop.  For
        a thread -- search, the highlighter -- one read at a time with the
        fetchers'."""
        offset = max(0, offset)
        count = max(0, min(count, self.size - offset))
        if count <= 0:
            return b""
        with self._reader_lock:
            if self._reader is None:
                raise OSError(9, tr("The file is closed"), str(self.origin))
            return self._reader.read_at(offset, count)

    def refresh(self, new_size: int | None = None) -> str:
        """:meth:`ViewSource.refresh`, with the size a thread found by asking
        the drive (:meth:`stat_size`): none is looked at here, on the loop."""
        if new_size is None:
            return "same"
        result = self._resized(new_size)
        if result == "shrank":
            with self._lock:
                self._landed.clear()
        elif result == "grew":
            with self._lock:
                # A chunk that landed short is short no more.
                for index, data in list(self._landed.items()):
                    if len(data) < CHUNK:
                        del self._landed[index]
        return result

    def stat_size(self) -> int:
        """The file's size as its drive says now: waiting, so on a thread."""
        from navigator.lib.drives import drive_of

        return (self.drive or drive_of(self.origin)).stat(self.origin).st_size

    def ready(self, offset: int, count: int) -> bool:
        """Whether ``read(offset, count)`` would answer now; asks for what it lacks."""
        try:
            self.read(offset, count)
        except NotYet:
            return False
        return True

    def find(self, pattern: re.Pattern[bytes], start: int, *, backward: bool = False,
             span: int = 64, job: SearchJob | None = None,
             edits: dict[int, int] | None = None) -> tuple[int, int] | None:
        """:meth:`ViewSource.find`, on its thread, through the drive."""
        return self._find(_overlaid(self.read_blocking, edits), pattern, start, backward, span,
                          job or SearchJob())

    def stream(self) -> Any:
        """The whole file, from its drive: what *Save as* writes out."""
        from navigator.lib.drives import drive_of

        return (self.drive or drive_of(self.origin)).open_read(self.origin)

    def close(self) -> None:
        """For good: the drive's handle let go, nothing more fetched or said."""
        self._closed = True
        with self._reader_lock:
            reader, self._reader = self._reader, None
        if reader is not None:
            try:
                reader.close()
            except OSError:
                pass


class SearchJob:
    """A running search, as the loop and the thread doing it both see it.

    The thread writes ``position`` and reads ``stopped``; the loop does the
    reverse.  An int assignment and an ``Event`` are all that cross, so there
    is nothing to lock -- and nothing reactive, which is the loop's alone.
    """

    def __init__(self) -> None:
        self.position = 0
        self._stop = threading.Event()

    def stop(self) -> None:
        """Ask the thread to stop."""
        self._stop.set()

    @property
    def stopped(self) -> bool:
        """Whether :meth:`stop` was asked."""
        return self._stop.is_set()


def decode_cells(data: bytes, base: int, cells: list[tuple[str, int]], *,
                 filter: int = 0, width: int | None = None,
                 max_cols: int | None = None, table: tuple[str, ...] | None = None) -> int:
    """Append the columns *data* paints to *cells*; return the offset reached.

    *base* is the offset of ``data[0]`` in the file.  Decoding stops early --
    and the offset returned says where -- when the next character would not
    fit in *width* columns, or once *max_cols* columns are known.  With a
    *table* (:func:`byte_table`) each byte is its own character, one column.
    """
    if table is not None:
        return _decode_table(data, base, cells, table, filter, width, max_cols)
    i, n = 0, len(data)
    while i < n:
        col = len(cells)
        if max_cols is not None and col >= max_cols:
            break
        byte = data[i]
        if byte < 0x80:
            if byte == 0x09:
                count = TAB - col % TAB
                if width is not None:
                    count = min(count, max(1, width - col))
                    if col >= width:
                        break
                cells.extend((" ", base + i) for _ in range(count))
            else:
                char = cp437(byte) if byte < 0x20 or byte == 0x7F else chr(byte)
                if filter and (byte < 0x20 or byte == 0x7F):
                    char = FILTERED
                if width is not None and col + 1 > width:
                    break
                cells.append((char, base + i))
            i += 1
            continue
        length = 2 if byte >= 0xC0 else 1
        if byte >= 0xE0:
            length = 3
        if byte >= 0xF0:
            length = 4
        char = None
        if length > 1:
            try:
                char = data[i:i + length].decode("utf-8")
            except UnicodeDecodeError:
                char = None
        if char is None:
            # Not UTF-8: the byte on its own, as DN's font drew it.
            length = 1
            char = FILTERED if filter == 1 else cp437(byte)
            cols = 1
        else:
            cols = char_width(char)
            if filter == 1:
                char, cols = FILTERED, 1
            elif cols == 0:
                if _is_combining(char):
                    # No column of its own: a mark joins the cell of the
                    # letter it is on (niqqud, harakat, an accent), which
                    # navkit paints as one; a format character -- a mark of
                    # direction, a joiner -- shows nothing at all.
                    if cells and cells[-1][0] not in ("", " ") and unicodedata.category(char) != "Cf":
                        cells[-1] = (cells[-1][0] + char, cells[-1][1])
                    i += length
                    continue
                char, cols = FILTERED, 1
        if width is not None and col + cols > width:
            break
        cells.append((char, base + i))
        if cols == 2:
            cells.append(("", base + i))
        i += length
    return base + i


def _decode_table(data: bytes, base: int, cells: list[tuple[str, int]], table: tuple[str, ...],
                  filter: int, width: int | None, max_cols: int | None) -> int:
    """:func:`decode_cells` through a one-byte code page's table."""
    for i, byte in enumerate(data):
        col = len(cells)
        if max_cols is not None and col >= max_cols:
            return base + i
        if byte == 0x09:
            count = TAB - col % TAB
            if width is not None:
                if col >= width:
                    return base + i
                count = min(count, max(1, width - col))
            cells.extend((" ", base + i) for _ in range(count))
            continue
        if width is not None and col + 1 > width:
            return base + i
        hidden = filter and (byte < 0x20 or byte == 0x7F or (filter == 1 and byte >= 0x80))
        cells.append((FILTERED if hidden else table[byte], base + i))
    return base + len(data)


def _is_combining(char: str) -> bool:
    return unicodedata.combining(char) != 0 or unicodedata.category(char) in ("Mn", "Me", "Cf")


# -- hex and dump ------------------------------------------------------------


def hex_row_bytes(width: int) -> int:
    """Bytes per row in hex mode: DN's ``HexPos := (Size.X-12) div 4``."""
    return max(1, (width - 12) // 4)


def dump_row_bytes(width: int) -> int:
    """Bytes per row in dump mode: ``((Size.X-9) div 16)*16``, and 16 at least."""
    return max(16, (width - 9) // 16 * 16)


def hex_char(byte: int, filter: int, table: tuple[str, ...] | None = None) -> str:
    """The character column of a hex row: ``DumpStr``'s rules."""
    if byte == 0:
        return "."
    if filter and (byte < 0x20 or (filter == 1 and byte >= 0x80)):
        return FILTERED
    return table[byte] if table is not None else cp437(byte)


def dump_char(byte: int, filter: int, table: tuple[str, ...] | None = None) -> str:
    """A dump row's character: ``XDumpStr``, which leaves 0 to the font."""
    if filter and (byte < 0x20 or (filter == 1 and byte >= 0x80)):
        return FILTERED
    return table[byte] if table is not None else cp437(byte)


def hex_row(data: bytes, address: int, per_row: int, filter: int,
            table: tuple[str, ...] | None = None) -> str:
    """``AAAAAAAA: 4F 5A ... │ OZ...`` -- ``DumpStr``, padded to a full row."""
    pairs = "".join(f"{b:02X} " for b in data).ljust(per_row * 3)
    chars = "".join(hex_char(b, filter, table) for b in data)
    return f"{address & 0xFFFFFFFF:08X}: {pairs}│ {chars}"


def dump_row(data: bytes, address: int, filter: int, table: tuple[str, ...] | None = None) -> str:
    """``AAAAAAAA text...`` -- ``XDumpStr``."""
    return f"{address & 0xFFFFFFFF:08X} " + "".join(dump_char(b, filter, table) for b in data)


#: Where the hex pairs of a row begin, and where its characters begin.
HEX_PAIRS_AT = 10


def hex_chars_at(per_row: int) -> int:
    """Where a hex row's characters begin, with *per_row* bytes to a row."""
    return HEX_PAIRS_AT + per_row * 3 + 2


DUMP_CHARS_AT = 9


# -- the search pattern --------------------------------------------------------

#: What is not part of a word, for *Whole words*: every byte that is not an
#: ASCII letter, digit or underscore, and not part of a UTF-8 sequence.
#: A word's bytes for *Whole words*: DN's ``BreakChars`` were blanks and
#: punctuation only, so a byte of another alphabet's letter (>= 0x80) is part
#: of a word.  Find's search uses it too (``filefind.text_pattern``).
WORD_BYTES = rb"0-9A-Za-z_\x80-\xff"


def compile_search(text: str, *, case: bool = False, words: bool = False,
                   encoding: str = "utf-8", data: bytes | None = None) -> tuple[re.Pattern[bytes], int]:
    """A bytes pattern finding *text* in *encoding*, and the longest match it can make.

    Each character becomes the alternation of its case variants' encodings, so
    *Case sensitive* off finds ``Ä`` for ``ä`` too -- which ``re.IGNORECASE``
    on bytes would not, knowing only ASCII.  A character *encoding* has no
    byte for can match nothing.

    *data*, the *Hex* line's bytes, is looked for instead, as it is: with
    *Case sensitive* off an ASCII letter matches either case, and every other
    byte only itself, a raw byte having no case.
    """
    parts: list[bytes] = []
    span = 0
    if data is not None:
        for byte in data:
            letter = bytes((byte,))
            if not case and letter.isalpha():
                parts.append(b"[" + letter.lower() + letter.upper() + b"]")
            else:
                parts.append(re.escape(letter))
        body = b"".join(parts) or rb"(?!)"
        if words:
            body = rb"(?<![" + WORD_BYTES + rb"])" + body + rb"(?![" + WORD_BYTES + rb"])"
        return re.compile(body, re.DOTALL), max(1, len(data))
    for char in text:
        variants = {char}
        if not case:
            variants |= {v for v in (char.lower(), char.upper(), char.casefold()) if len(v) == 1}
        encoded = sorted({v.encode(encoding, errors="ignore") for v in variants} - {b""})
        if not encoded:
            return re.compile(rb"(?!)"), 1
        span += max(len(e) for e in encoded)
        if len(encoded) == 1:
            parts.append(re.escape(encoded[0]))
        else:
            parts.append(b"(?:" + b"|".join(re.escape(e) for e in encoded) + b")")
    body = b"".join(parts)
    if words:
        body = rb"(?<![" + WORD_BYTES + rb"])" + body + rb"(?![" + WORD_BYTES + rb"])"
    return re.compile(body, re.DOTALL), max(1, span)


def group_digits(number: int) -> str:
    """``12,345``: DN's ``FStr``."""
    return f"{number:,}"


# -- the last search -----------------------------------------------------------


@dataclass(frozen=True, slots=True)
class ViewSearch:
    """What the *Find* dialog asked for: DN's ``TViewSearch`` record."""

    what: str
    case: bool = False
    words: bool = False
    backward: bool = False
    #: The bytes the *Hex* line made, when they are not ``what`` in the
    #: viewer's encoding (``FF`` in UTF-8): searched as they are in any
    #: viewer.  The structured view and *Filter lines* search text, so ``what``.
    data: bytes | None = None

    def compile(self, encoding: str = "utf-8") -> tuple[re.Pattern[bytes], int]:
        """The bytes pattern and longest match :func:`compile_search` makes of this search in *encoding*."""
        return compile_search(self.what, case=self.case, words=self.words, encoding=encoding, data=self.data)


#: The last search, shared by every viewer as DN's ``SearchString`` was, so
#: Shift+F7 in a new viewer finds what F7 asked for in the last one.
last_search: ViewSearch | None = None
