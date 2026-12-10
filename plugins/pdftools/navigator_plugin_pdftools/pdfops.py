"""What is done to PDF files, with pypdf (the plugin's dependency; once one of Navigator's own
dependencies): merge, split, extract and rotate pages, encrypt and decrypt.

Each operation works out every file it will write before it writes any, and
hands them to *ask* (``hooks.asker``'s: the ``file.write`` hook, which a
plugin may refuse); then writes each to a temporary file beside it, moved
into place only once whole.  A name already taken gets a number
(``report (2).pdf``), unless the operation replaces its own original.
Everything here blocks: a thread's work.
"""

from __future__ import annotations

import os
import re
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator.lib.system.job import Job, Stopped


class PdfError(ValueError):
    """A PDF that cannot be done what was asked: said in a box."""


class PdfJob(Job):
    """The worker's progress: which file, how many of how many pages or files, and what was written."""

    def __init__(self) -> None:
        super().__init__()
        self.count = 0
        self.total = 0
        self.current = ""
        self.written: list[Path] = []


def aes_available() -> bool:
    """Whether AES-256 encryption can be written and read (pypdf needs ``cryptography`` for it)."""
    try:
        import cryptography  # noqa: F401
    except ImportError:
        return False
    return True


def parse_ranges(text: str, count: int) -> list[int]:
    """``1-3, 5, 8-`` as page indices (from 0) of a *count*-page document, in the order written;
    empty or ``all`` is every page.  ``ValueError`` for what is not a range of pages there."""
    text = text.strip().lower()
    if text in ("", "all", "*"):
        return list(range(count))
    pages: list[int] = []
    for part in re.split(r"[,;\s]+", text):
        if not part:
            continue
        matched = re.fullmatch(r"(\d*)\s*-\s*(\d*)|(\d+)", part)
        if not matched:
            raise ValueError(tr("{text} is not a page or a range of pages").format(text=part))
        if matched.group(3):
            first = last = int(matched.group(3))
        else:
            first = int(matched.group(1) or 1)
            last = int(matched.group(2) or count)
        if not 1 <= first <= last <= count:
            raise ValueError(tr("{text}: the document has pages 1 to {count}").format(text=part, count=count))
        pages.extend(range(first - 1, last))
    return pages


def range_label(text: str) -> str:
    """What a range adds to a file's name: ``p1-3,5``."""
    return "p" + re.sub(r"[^\d,-]+", "", text.replace(" ", "")).strip(",") if text.strip() else "all"


def free_name(path: Path, taken: set[Path]) -> Path:
    """*path*, or ``name (2).pdf``... when it exists or another target has it."""
    candidate, number = path, 1
    while candidate.exists() or candidate in taken:
        number += 1
        candidate = path.with_name(f"{path.stem} ({number}){path.suffix}")
    taken.add(candidate)
    return candidate


def open_pdf(path: Path, password: str | None = None) -> Any:
    """*path* read; one with an empty user password (owner-protected) opened, one that needs a password
    refused unless *password* opens it."""
    from pypdf import PdfReader
    from pypdf.errors import PdfReadError

    try:
        reader = PdfReader(path)
    except (PdfReadError, OSError, ValueError) as error:
        raise PdfError(tr("{name} is not a PDF that can be read: {reason}").format(name=path.name, reason=error)) from error
    if reader.is_encrypted:
        try:
            opened = reader.decrypt(password or "")
        except (NotImplementedError, ImportError) as error:
            raise PdfError(tr("{name} is encrypted with AES: install cryptography to open it").format(
                name=path.name)) from error
        if not opened:
            if password is None:
                raise PdfError(tr("{name} needs a password: decrypt it first").format(name=path.name))
            raise PdfError(tr("Wrong password for {name}").format(name=path.name))
    return reader


def _write(writer: Any, target: Path, job: PdfJob, *, keep: os.stat_result | None = None) -> None:
    handle, temporary = tempfile.mkstemp(prefix=".pdftools-", suffix=".pdf", dir=target.parent)
    try:
        with os.fdopen(handle, "wb") as stream:
            writer.write(stream)
        if keep is not None:
            os.chmod(temporary, keep.st_mode & 0o7777)
        os.replace(temporary, target)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise
    job.written.append(target)


def _step(job: PdfJob, current: str = "") -> None:
    job.wait_while_paused()
    if job.stopped:
        raise Stopped
    if current:
        job.current = current


def _ask(ask: Callable[[list[Path], list[bool]], None] | None, targets: list[Path]) -> None:
    if ask is not None:
        ask(targets, [target.exists() for target in targets])


# -- the operations -------------------------------------------------------------------------------


def merge(paths: list[Path], target: Path, job: PdfJob, ask: Any = None) -> list[Path]:
    """*paths*' pages, in that order, into one new file *target* (numbered when taken)."""
    from pypdf import PdfWriter

    target = free_name(target, set())
    readers = [open_pdf(path) for path in paths]
    _ask(ask, [target])
    writer = PdfWriter()
    job.total = len(readers)
    for path, reader in zip(paths, readers):
        _step(job, path.name)
        writer.append(reader)
        job.count += 1
    _write(writer, target, job)
    return job.written


def split(path: Path, job: PdfJob, ask: Any = None) -> list[Path]:
    """Every page of *path* a file of its own beside it: ``name-001.pdf``..."""
    from pypdf import PdfWriter

    reader = open_pdf(path)
    count = len(reader.pages)
    width = max(3, len(str(count)))
    taken: set[Path] = set()
    targets = [free_name(path.with_name(f"{path.stem}-{number:0{width}d}.pdf"), taken) for number in range(1, count + 1)]
    _ask(ask, targets)
    job.total = count
    for page, target in zip(reader.pages, targets):
        _step(job, target.name)
        writer = PdfWriter()
        writer.add_page(page)
        _write(writer, target, job)
        job.count += 1
    return job.written


def extract(path: Path, ranges: str, job: PdfJob, ask: Any = None) -> list[Path]:
    """The pages *ranges* names, in that order, into ``name-p1-3.pdf`` beside it."""
    from pypdf import PdfWriter

    reader = open_pdf(path)
    pages = parse_ranges(ranges, len(reader.pages))
    target = free_name(path.with_name(f"{path.stem}-{range_label(ranges)}.pdf"), set())
    _ask(ask, [target])
    writer = PdfWriter()
    job.total = len(pages)
    for index in pages:
        _step(job, path.name)
        writer.add_page(reader.pages[index])
        job.count += 1
    _write(writer, target, job)
    return job.written


def rotate(path: Path, ranges: str, degrees: int, job: PdfJob, ask: Any = None, *, replace: bool = False) -> list[Path]:
    """The pages *ranges* names turned *degrees* clockwise (90, 180, 270); written over *path* when
    *replace*, else as ``name-rotated.pdf`` beside it."""
    from pypdf import PdfWriter

    if degrees % 90:
        raise PdfError(tr("Pages turn by 90, 180 or 270 degrees"))
    reader = open_pdf(path)
    turned = set(parse_ranges(ranges, len(reader.pages)))
    target = path if replace else free_name(path.with_name(f"{path.stem}-rotated.pdf"), set())
    _ask(ask, [target])
    keep = path.stat() if replace else None
    writer = PdfWriter(clone_from=reader)
    job.total = len(writer.pages)
    for index, page in enumerate(writer.pages):
        _step(job, path.name)
        if index in turned:
            page.rotate(degrees)
        job.count += 1
    _write(writer, target, job, keep=keep)
    return job.written


def encrypt(path: Path, password: str, job: PdfJob, ask: Any = None) -> list[Path]:
    """*path* locked with *password* -- AES-256 where ``cryptography`` is there, else RC4-128 --
    into ``name-encrypted.pdf`` beside it."""
    from pypdf import PdfWriter

    if not password:
        raise PdfError(tr("Give a password"))
    reader = open_pdf(path)
    target = free_name(path.with_name(f"{path.stem}-encrypted.pdf"), set())
    _ask(ask, [target])
    _step(job, path.name)
    writer = PdfWriter(clone_from=reader)
    writer.encrypt(user_password=password, owner_password=None,
                   algorithm="AES-256" if aes_available() else "RC4-128")
    _write(writer, target, job)
    return job.written


def decrypt(path: Path, password: str, job: PdfJob, ask: Any = None) -> list[Path]:
    """*path* opened with *password* and written without one, as ``name-decrypted.pdf`` beside it."""
    from pypdf import PdfWriter

    reader = open_pdf(path, password)
    target = free_name(path.with_name(f"{path.stem}-decrypted.pdf"), set())
    _ask(ask, [target])
    _step(job, path.name)
    writer = PdfWriter(clone_from=reader)
    _write(writer, target, job)
    return job.written


def page_count(path: Path) -> int:
    return len(open_pdf(path).pages)


def is_encrypted(path: Path) -> bool:
    from pypdf import PdfReader

    try:
        return bool(PdfReader(path).is_encrypted)
    except Exception:
        return False
