"""File > Multi-rename (Alt+A): many files renamed by one pattern, seen before it is done.

A departure: Total Commander's *Multi-Rename Tool*.  DOS Navigator's own
group rename was F6's ``*``/``?`` mask (:func:`navigator.lib.file_ops.filecopy.apply_mask`),
which stays; this is for what a mask cannot say -- a counter, a part of the
name, a date, a regular expression, a change of case.

**A rule** (:class:`Rule`) makes each new name in three steps, after an
optional zeroth:

0. *Clean up names* (:func:`clean`): a name that is not UTF-8 -- its stray
   bytes kept as lone surrogates (``surrogateescape``) -- has each run of
   them read in the chosen code page, convmv's way, a byte that still means
   nothing becoming ``_``; then the name is put in NFC, and every control
   character becomes ``_``.  Names that then differ only by case (or by
   normalisation) in one directory are numbered, all but the first:
   ``readme (2)`` (:func:`plan`).  What it fixes, :func:`faults` and
   :func:`case_clashes` find (Panel > Select bad names).

1. *Name mask* and *Extension mask* build the stem and the extension from
   placeholders in ``[ ]``, anything else being itself:

   - ``[N]`` the old stem; ``[N3]`` its third character; ``[N2-5]`` the second
     to the fifth; ``[N2-]`` from the second on; ``[N2,4]`` four from the
     second.  A negative position counts from the end: ``[N-3-]`` the last
     three.
   - ``[E]`` the old extension, without its dot, in the same ways.
   - ``[P]`` the name of the directory the file is in, in the same ways.
   - ``[C]`` the counter -- *Start*, *Step* and *Digits* of the dialog, or of
     the placeholder itself: ``[C10+5:3]`` counts 010, 015, 020 ...; any of
     the three parts may be left out (``[C:2]``).
   - ``[Y]`` ``[M]`` ``[D]`` ``[h]`` ``[m]`` ``[s]``: the file's modification
     time, the year as four digits, the rest as two.
   - ``[F:name]``: a field the caller gave each file (:attr:`Item.fields`) --
     a song's ``[F:artist]`` from the music plugin -- empty where a file has
     none; a ``/`` in it becomes ``_``.
   - ``[[]`` and ``[]]``: a ``[`` and a ``]``.

   An empty extension leaves the name without a dot.  A directory's name is
   all stem, as is a dot-file's (``.bashrc`` has no extension).

2. *Search for* / *Replace with*, over the whole name: plain text or, with
   *Regular expression*, Python's ``re`` (``\\1`` and ``\\g<name>`` in the
   replacement); every match, or the first only; ignoring case unless *Case
   sensitive* is ticked.

3. *Case*: kept, lower, upper, every word capitalised, or the first letter
   alone upper and the rest lower.

**What is done** (:func:`plan`) is checked before anything is renamed: a
name left empty, holding a ``/``, or ``.``/``..``; two files given one
name; a name already taken by a file that is not itself being renamed away.
A file whose name comes out unchanged is left alone.  Names swapped among
the files (``a`` to ``b`` and ``b`` to ``a``) go through a temporary name
first (:func:`steps`), so a chain or a cycle renames whole.
"""

from __future__ import annotations

import re
import time
import unicodedata
from collections.abc import Hashable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from typing import Any, Callable

from navkit.i18n import tr

from navigator.lib.system.job import Job, Stopped

#: How *Case* may change a name, in the dialog's order.
CASES = ("keep", "lower", "upper", "title", "first")

#: What :func:`faults` and :func:`case_clashes` find wrong with a name.
BAD_UTF8, NFD, CONTROL, CASE = "bad-utf8", "nfd", "control", "case"

#: The code pages *Clean up names* may read stray bytes in (not UTF-8,
#: which they are not); the viewer's Shift+F6 list.
CLEANUP_CODEPAGE = "cp1252"

#: What :func:`plan` may find wrong with a row (the dialog puts each in words).
EMPTY, SLASH, DOTS, TWICE, TAKEN = "empty", "slash", "dots", "twice", "taken"


class RuleError(ValueError):
    """A mask or a regular expression that cannot be read; ``str()`` says why."""


@dataclass(frozen=True)
class Rule:
    """How new names are made (the module docstring has the language)."""

    name_mask: str = "[N]"
    ext_mask: str = "[E]"
    search: str = ""
    replace: str = ""
    regex: bool = False
    case_sensitive: bool = False
    first_only: bool = False
    case: str = "keep"
    counter_start: int = 1
    counter_step: int = 1
    counter_width: int = 1
    cleanup: bool = False
    codepage: str = CLEANUP_CODEPAGE


@dataclass(frozen=True)
class Item:
    """A file to rename: its name, what it is, and where it is.

    *place* is the directory it is in (a :class:`~navigator.lib.drives.Location`
    in Navigator; anything hashable that ``/`` joins to a name will do).
    """

    name: str
    place: Any
    is_dir: bool = False
    mtime: float = 0.0
    parent_name: str = ""
    #: What ``[F:name]`` puts in, by name: what a caller knows of the file
    #: that a name and a time do not say (a song's tags).  Not part of the
    #: item's identity.
    fields: Mapping[str, str] = field(default_factory=dict, compare=False, hash=False)


@dataclass
class Row:
    """One file's part of a plan: its new name, and what is wrong with it if anything."""

    item: Item
    new: str
    problem: str | None = None

    @property
    def changed(self) -> bool:
        """Whether the new name differs from the old."""
        return self.new != self.item.name


def split(name: str, is_dir: bool = False) -> tuple[str, str]:
    """*name* as stem and extension (no dot): a directory's, and a
    dot-file's with no other dot, are all stem."""
    if is_dir:
        return name, ""
    dot = name.rfind(".")
    if dot <= 0:
        return name, ""
    return name[:dot], name[dot + 1:]


# -- cleaning up -----------------------------------------------------------------------------

_ESCAPED = re.compile("[\udc80-\udcff]+")


def _control(char: str) -> bool:
    return unicodedata.category(char) == "Cc"


def faults(name: str) -> set[str]:
    """What is wrong with *name* on its own: :data:`BAD_UTF8`, :data:`NFD`, :data:`CONTROL`."""
    found = set()
    if _ESCAPED.search(name):
        found.add(BAD_UTF8)
    readable = _ESCAPED.sub("", name)
    if unicodedata.normalize("NFC", readable) != readable:
        found.add(NFD)
    if any(_control(char) for char in name):
        found.add(CONTROL)
    return found


def fold(name: str) -> str:
    """*name* as a case-insensitive, normalisation-blind filesystem would see it."""
    return unicodedata.normalize("NFC", name).casefold()


def case_clashes(names: Iterable[str]) -> set[str]:
    """Those of *names* (one directory's) another differs from only by case or normalisation."""
    groups: dict[str, list[str]] = {}
    for name in names:
        groups.setdefault(fold(name), []).append(name)
    return {name for group in groups.values() if len(group) > 1 for name in group}


def clean(name: str, codepage: str = CLEANUP_CODEPAGE) -> str:
    """*name* cleaned up (the module docstring's step 0)."""
    def decode(match: re.Match[str]) -> str:
        raw = match.group(0).encode("utf-8", "surrogateescape")
        try:
            text = raw.decode(codepage, "replace")
        except LookupError:
            text = "\ufffd" * len(raw)
        return text.replace("\ufffd", "_")

    name = unicodedata.normalize("NFC", _ESCAPED.sub(decode, name))
    return "".join("_" if _control(char) else char for char in name)


def numbered(name: str, number: int, is_dir: bool = False) -> str:
    """*name* with `` (number)`` before its extension."""
    stem, ext = split(name, is_dir)
    return f"{stem} ({number}).{ext}" if ext else f"{stem} ({number})"


# -- the masks ------------------------------------------------------------------------------

_RANGE = re.compile(r"^(-?\d+)?(?:(-)(-?\d+)?|,(\d+))?$")
_COUNTER = re.compile(r"^(\d+)?(?:\+(-?\d+))?(?::(\d+))?$")
_TIME = {"Y": "%Y", "M": "%m", "D": "%d", "h": "%H", "m": "%M", "s": "%S"}
_FIELD = re.compile(r"^:([A-Za-z_][A-Za-z0-9_]*)$")


def _part(text: str, spec: str, token: str) -> str:
    """*text*, or the characters of it *spec* (what follows ``N``/``E``/``P``) names."""
    if not spec:
        return text
    found = _RANGE.match(spec)
    if found is None or found.group(1) is None:
        raise RuleError(tr("[{token}] is not a placeholder").format(token=token))
    start = int(found.group(1))
    index = start - 1 if start > 0 else len(text) + start
    index = max(0, index)
    if found.group(4) is not None:
        return text[index:index + int(found.group(4))]
    if found.group(2) is None:
        return text[index:index + 1]
    if found.group(3) is None:
        return text[index:]
    end = int(found.group(3))
    stop = end if end > 0 else len(text) + end + 1
    return text[index:max(index, stop)]


def compile_mask(mask: str) -> list[str | tuple[str, str]]:
    """*mask* as literal text and ``(letter, spec)`` placeholders, in order.
    Raises :class:`RuleError` for a ``[`` never closed or a letter not known."""
    parts: list[str | tuple[str, str]] = []
    literal = ""
    index = 0
    while index < len(mask):
        char = mask[index]
        if char == "]" and not mask.startswith("]]", index):
            literal += char
            index += 1
            continue
        if char != "[":
            literal += char
            index += 1
            continue
        if mask.startswith("[[]", index):
            literal += "["
            index += 3
            continue
        if mask.startswith("[]]", index):
            literal += "]"
            index += 3
            continue
        close = mask.find("]", index + 1)
        if close < 0:
            raise RuleError(tr("A [ is never closed"))
        token = mask[index + 1:close]
        letter, spec = token[:1], token[1:]
        if letter == "F" and _FIELD.match(spec) is None:
            raise RuleError(tr("[{token}] is not a placeholder").format(token=token))
        if letter not in "NEPCF" and not (letter in _TIME and not spec):
            raise RuleError(tr("[{token}] is not a placeholder").format(token=token))
        if letter == "C" and _COUNTER.match(spec) is None:
            raise RuleError(tr("[{token}] is not a placeholder").format(token=token))
        if letter in "NEP" and spec and _RANGE.match(spec) is None:
            raise RuleError(tr("[{token}] is not a placeholder").format(token=token))
        if literal:
            parts.append(literal)
            literal = ""
        parts.append((letter, spec))
        index = close + 1
    if literal:
        parts.append(literal)
    return parts


def _fill(parts: Sequence[str | tuple[str, str]], item: Item, number: int, rule: Rule) -> str:
    stem, ext = split(item.name, item.is_dir)
    out = []
    for part in parts:
        if isinstance(part, str):
            out.append(part)
            continue
        letter, spec = part
        token = letter + spec
        if letter == "N":
            out.append(_part(stem, spec, token))
        elif letter == "E":
            out.append(_part(ext, spec, token))
        elif letter == "P":
            out.append(_part(item.parent_name, spec, token))
        elif letter == "F":
            value = str(item.fields.get(spec[1:], "") or "")
            out.append(value.replace("/", "_").replace("\0", "_"))
        elif letter == "C":
            found = _COUNTER.match(spec)
            start = int(found.group(1)) if found.group(1) is not None else rule.counter_start
            step = int(found.group(2)) if found.group(2) is not None else rule.counter_step
            width = int(found.group(3)) if found.group(3) is not None else rule.counter_width
            value = start + number * step
            out.append(("-" if value < 0 else "") + str(abs(value)).zfill(width))
        else:
            out.append(time.strftime(_TIME[letter], time.localtime(item.mtime)))
    return "".join(out)


def _searcher(rule: Rule) -> Callable[[str], str] | None:
    if not rule.search:
        return None
    flags = 0 if rule.case_sensitive else re.IGNORECASE
    count = 1 if rule.first_only else 0
    if rule.regex:
        try:
            pattern = re.compile(rule.search, flags)
        except re.error as error:
            raise RuleError(tr("Not a regular expression: {reason}").format(reason=error)) from None

        def change(name: str) -> str:
            try:
                return pattern.sub(rule.replace, name, count=count)
            except (re.error, IndexError) as error:
                raise RuleError(tr("Cannot replace with {text}: {reason}").format(
                    text=rule.replace, reason=error)) from None
        return change
    pattern = re.compile(re.escape(rule.search), flags)
    return lambda name: pattern.sub(lambda _match: rule.replace, name, count=count)


def _cased(name: str, case: str) -> str:
    if case == "lower":
        return name.lower()
    if case == "upper":
        return name.upper()
    if case == "title":
        return re.sub(r"[^\W_]+", lambda match: match.group(0)[:1].upper() + match.group(0)[1:].lower(), name)
    if case == "first":
        return name[:1].upper() + name[1:].lower()
    return name


def new_names(rule: Rule, items: Sequence[Item]) -> list[str]:
    """Each of *items*' new name under *rule*, in order (the counter's order).
    Raises :class:`RuleError` if the rule cannot be read."""
    name_parts = compile_mask(rule.name_mask)
    ext_parts = compile_mask(rule.ext_mask)
    change = _searcher(rule)
    names = []
    for number, item in enumerate(items):
        if rule.cleanup:
            item = replace(item, name=clean(item.name, rule.codepage))
        stem = _fill(name_parts, item, number, rule)
        ext = _fill(ext_parts, item, number, rule)
        name = f"{stem}.{ext}" if ext else stem
        if change is not None:
            name = change(name)
        names.append(_cased(name, rule.case))
    return names


def plan(rule: Rule, items: Sequence[Item], taken: dict[Hashable, set[str]] | None = None) -> list[Row]:
    """*items* under *rule*, each row's problem found (the module docstring
    lists them).  *taken* is the names already in each place, as far as
    they are known; a place left out is taken to hold only *items*."""
    rows = [Row(item, new) for item, new in zip(items, new_names(rule, items))]
    taken = taken or {}
    if rule.cleanup:
        _number_clashes(rows, taken)
    leaving: dict[Hashable, set[str]] = {}
    for row in rows:
        if row.changed:
            leaving.setdefault(row.item.place, set()).add(row.item.name)
    seen: dict[tuple[Hashable, str], Row] = {}
    for row in rows:
        if not row.changed:
            continue
        place, new = row.item.place, row.new
        if not new:
            row.problem = EMPTY
        elif "/" in new or "\0" in new:
            row.problem = SLASH
        elif new in (".", ".."):
            row.problem = DOTS
        elif (place, new) in seen:
            row.problem = TWICE
            seen[(place, new)].problem = seen[(place, new)].problem or TWICE
        elif new in taken.get(place, ()) and new not in leaving.get(place, ()):
            row.problem = TAKEN
        seen.setdefault((place, new), row)
    # A name kept by an unchanged row is taken, though it is one of *items*.
    kept = {(row.item.place, row.item.name) for row in rows if not row.changed}
    for row in rows:
        if row.changed and row.problem is None and (row.item.place, row.new) in kept:
            row.problem = TAKEN
    return rows


def _number_clashes(rows: Sequence[Row], taken: dict[Hashable, set[str]]) -> None:
    """Rows whose new names differ only by case (or normalisation) from
    another's, or from a name in their place that is not being renamed,
    numbered: that name wins, then a row keeping its name, then the first
    in order."""
    places: dict[Hashable, list[Row]] = {}
    for row in rows:
        places.setdefault(row.item.place, []).append(row)
    for place, group in places.items():
        mine = {row.item.name for row in group}
        used = {fold(name) for name in taken.get(place, ()) if name not in mine}
        ordered = [row for row in group if not row.changed] + [row for row in group if row.changed]
        for row in ordered:
            key = fold(row.new)
            if key in used and row.new:
                number = 2
                while fold(numbered(row.new, number, row.item.is_dir)) in used:
                    number += 1
                row.new = numbered(row.new, number, row.item.is_dir)
                key = fold(row.new)
            used.add(key)


# -- doing it ---------------------------------------------------------------------------------


@dataclass(frozen=True)
class Step:
    """One rename, *old* to *new* in *place*; *final* is the name it is
    after, when *new* is a temporary one."""

    place: Any
    old: str
    new: str
    final: str


def steps(pairs: Iterable[tuple[Any, str, str]]) -> list[Step]:
    """*pairs* ``(place, old, new)`` as renames in an order that never lands on
    a name still to be renamed away: one whose new name is another's old one
    goes through a temporary name, out of the way, first."""
    pairs = list(pairs)
    sources = {(place, old) for place, old, _ in pairs}
    first: list[Step] = []
    middle: list[Step] = []
    last: list[Step] = []
    for number, (place, old, new) in enumerate(pairs):
        if (place, new) in sources:
            temporary = f".navrename-{number}-{old}"
            first.append(Step(place, old, temporary, new))
            last.append(Step(place, temporary, new, new))
        else:
            middle.append(Step(place, old, new, new))
    return first + middle + last


class RenameJob(Job):
    """A batch under way: how far it is, and what has been renamed (for Undo)."""

    def __init__(self, asker: Callable[[Any], Any] | None = None) -> None:
        super().__init__(asker)
        self.done: list[tuple[Any, str, str]] = []
        self.count = 0
        self.total = 0
        self.current = ""
        #: *As root* was answered: every rename after is the root helper's.
        self.elevated = False


def run(pairs: Sequence[tuple[Any, str, str]], job: RenameJob,
        drive_for: Callable[[Any], Any]) -> list[tuple[Any, str, str]]:
    """Rename *pairs* ``(place, old, new)`` on a thread, as :func:`steps`
    orders them, on the drive *drive_for* gives each place.  A name already
    taken is refused, as DOS's rename refused it.  A failure asks
    (:class:`navigator.lib.file_ops.filecopy.Failure`) whether to skip it or
    stop; a file left under its temporary name by one is put back.  Returns,
    and keeps in ``job.done``, what was renamed.

    A rename on the disk refused permission may be answered *As root*
    (:data:`~navigator.lib.file_ops.filecopy.AS_ROOT`; a departure): it is
    tried again, and every rename after it is, through the root helper.
    """
    try:
        return _run(pairs, job, drive_for)
    finally:
        if job.elevated:
            from navigator.lib.system.elevate import ELEVATION

            ELEVATION.release()


def _run(pairs: Sequence[tuple[Any, str, str]], job: RenameJob,
         drive_for: Callable[[Any], Any]) -> list[tuple[Any, str, str]]:
    from navigator.lib.file_ops.filecopy import AS_ROOT, Failure
    from navigator.lib.system.elevate import refused

    def drive_of_place(place: Any) -> Any:
        if job.elevated and getattr(place, "is_local", False):
            from navigator.lib.drives.root import ROOT_DRIVE

            return ROOT_DRIVE
        return drive_for(place)

    planned = steps(pairs)
    job.total = len(pairs)
    origin = {(step.place, step.new): step.old for step in planned if step.new != step.final}
    failed: set[tuple[Any, str]] = set()
    for step in planned:
        job.wait_while_paused()
        if job.stopped:
            raise Stopped
        source_key = (step.place, step.old)
        if source_key in failed:
            continue
        job.current = step.old if step.new == step.final else step.final
        try:
            while True:
                drive = drive_of_place(step.place)
                try:
                    target = step.place / step.new
                    if drive.lexists(target) and not drive.same_file(step.place / step.old, target):
                        raise FileExistsError(0, tr("a file of that name is already there"))
                    drive.rename(step.place / step.old, target)
                    break
                except OSError as error:
                    old = origin.get(source_key, step.old)
                    # Offered only for a file still under its own name: one
                    # stranded under a temporary one is put back below first.
                    if (step.old != old or job.elevated or not refused(error)
                            or not getattr(step.place, "is_local", False)):
                        raise
                    answer = job.ask(Failure(
                        step.place / old, lambda: tr("Could not rename {old}\nto {new}: {reason}"),
                        {"old": old, "new": step.final, "reason": error.strerror or str(error)}, elevate=True))
                    if answer == AS_ROOT:
                        job.elevated = True
                        continue
                    if not answer:
                        raise Stopped from None
                    failed.add((step.place, step.new))
                    drive = None
                    break
            if drive is None:
                continue
        except OSError as error:
            old = origin.get(source_key, step.old)
            reason = error.strerror or str(error)
            if step.old != old:
                # Stranded under its temporary name: put back, unless another
                # file has its old name by now -- never over one.
                try:
                    if drive.lexists(step.place / old):
                        raise FileExistsError(0, "taken")
                    drive.rename(step.place / step.old, step.place / old)
                except OSError:
                    reason = tr("{reason}; it is left as {name}").format(reason=reason, name=step.old)
            failed.add((step.place, step.new))
            answer = job.ask(Failure(step.place / old, lambda: tr("Could not rename {old}\nto {new}: {reason}"),
                                     {"old": old, "new": step.final, "reason": reason}))
            if not answer:
                raise Stopped from None
            continue
        if step.new == step.final:
            old = origin.get(source_key, step.old)
            job.done.append((step.place, old, step.new))
            job.count = len(job.done)
    for place in {place for place, _, _ in pairs}:
        _finish(drive_for(place), place, job)
    return job.done


def _finish(drive: Any, place: Any, job: RenameJob) -> None:
    """*drive*'s changes written (an archive anew): a failure is asked about
    -- Skip or Cancel -- where it used to be passed over, which left an
    archive's renames shown but never written; an archive on the disk whose
    rewrite was refused permission is offered *As root* too
    (``ArchiveDrive.go_root``; a departure)."""
    from navigator.lib.file_ops.filecopy import AS_ROOT, Failure, error_message
    from navigator.lib.system.elevate import refused

    while True:
        try:
            drive.finish()
            return
        except OSError as error:
            outer = getattr(drive, "outer", None)
            go_root = getattr(drive, "go_root", None)
            offer = (go_root is not None and outer is not None and outer.is_local
                     and not getattr(drive, "as_root", False) and refused(error))
            answer = job.ask(Failure(outer if outer is not None else place, error_message(error), elevate=offer))
            if answer == AS_ROOT:
                go_root(job)
                continue
            if not answer:
                raise Stopped from None
            return


