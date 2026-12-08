"""What a binary is, as the tree the window shows: :func:`sniff` says
whether a file is one this reads, :func:`describe` reads it (on a thread)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator_plugin_binaries import elf as elf_format
from navigator_plugin_binaries import macho, pe, resolve, strings
from navigator_plugin_binaries.reader import Reader, Truncated

#: What the window list calls each kind.
KIND_NAMES = {"elf": "ELF", "pe": "PE", "macho": "Mach-O"}


def kind_of(reader: Reader) -> str:
    """``elf``, ``pe`` or ``macho`` (thin or universal); "" for anything else."""
    try:
        head = reader.read(0, min(reader.size, 8))
    except Truncated:
        return ""
    if head.startswith(elf_format.MAGIC):
        return "elf"
    if head.startswith(b"MZ"):
        return "pe" if pe.is_pe(reader) else ""
    magic = macho.magic_of(head)
    if magic in macho.THIN or (magic in macho.FAT and macho.is_fat(reader)):
        return "macho"
    return ""


def sniff(path: Path | str) -> str:
    """:func:`kind_of` a file on the disk; "" when it cannot be read."""
    try:
        with open(path, "rb") as stream:
            return kind_of(Reader(stream, os.fstat(stream.fileno()).st_size))
    except OSError:
        return ""


def _libraries(found: list[tuple[str, str]]) -> list[str]:
    return [f"{name} => {path}" if path else f"{name} => {tr('not found')}" for name, path in found]


def _elf_needed(path: str) -> tuple[list[str], list[str], list[str]]:
    """A library's own needs, for the closure."""
    with open(path, "rb") as stream:
        _tree, read = elf_format.read(Reader(stream, os.fstat(stream.fileno()).st_size))
    return read.needed, read.rpath, read.runpath


def describe(path: Path | str, *, shortest: int = 6, most: int = 50_000, job: Any = None) -> tuple[str, dict[str, Any]]:
    """The kind of the binary at *path* and its tree.  Raises ``OSError``
    when it cannot be read and ``ValueError`` when it is not a binary this
    knows; a part that will not read is listed under *Problems* instead."""
    path = Path(path)
    origin = path.resolve().parent
    with open(path, "rb") as stream:
        size = os.fstat(stream.fileno()).st_size
        if job is not None:
            job.total = size
        reader = Reader(stream, size)
        kind = kind_of(reader)
        if not kind:
            raise ValueError(tr("Not an ELF, PE or Mach-O file"))
        tree: dict[str, Any] = {tr("File"): {tr("Path"): str(path), tr("Size"): size, tr("Format"): KIND_NAMES[kind]}}
        problems: list[str] = []
        if kind == "elf":
            parts, read = elf_format.read(reader)
            problems += read.problems
            tree.update(parts)
            if read.needed and read.machine:
                elf_kind = (read.ident[4], read.ident[5], read.machine)
                direct = [(name, resolve.elf_library(name, elf_kind, origin, read.rpath, read.runpath))
                          for name in read.needed]
                tree[tr("Needed libraries")] = _libraries(direct)
                closure = resolve.elf_closure(read.needed, elf_kind, origin, read.rpath, read.runpath, _elf_needed)
                if len(closure) > len(direct):
                    tree[tr("All libraries loaded")] = _libraries(closure)
            if read.rpath or read.runpath:
                tree[tr("Run paths")] = read.runpath or read.rpath
        elif kind == "pe":
            parts, read = pe.read(reader)
            problems += read.problems
            tree.update(parts)
            if read.imports:
                tree[tr("Needed libraries")] = _libraries([(name, resolve.pe_library(name, origin))
                                                          for name in read.imports])
        else:
            if macho.is_fat(reader):
                slices = macho.read_fat(reader)
                architectures: dict[str, Any] = {}
                for name, part, read, trouble in slices:
                    problems += [f"{name}: {each}" for each in trouble]
                    if read is not None and read.libraries:
                        part[tr("Needed libraries")] = _libraries(
                            [(each, resolve.macho_library(each, origin, read.rpaths)) for each in read.libraries])
                    architectures[name] = part
                tree[tr("Architectures")] = architectures
            else:
                parts, read = macho.read_thin(reader)
                problems += read.problems
                tree.update(parts)
                if read.libraries:
                    tree[tr("Needed libraries")] = _libraries(
                        [(each, resolve.macho_library(each, origin, read.rpaths)) for each in read.libraries])
        if most > 0:
            found = strings.scan(stream, size, shortest=shortest, most=most, job=job)
            if found:
                tree[tr("Strings")] = found
        if problems:
            tree[tr("Problems")] = problems
    return KIND_NAMES[kind], tree
