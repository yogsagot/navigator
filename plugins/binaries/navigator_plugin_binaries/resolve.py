"""Where the libraries a binary loads would be found, on this machine.

* ELF, as ``ld.so`` looks: ``DT_RPATH`` (when there is no ``DT_RUNPATH``),
  ``LD_LIBRARY_PATH``, ``DT_RUNPATH``, ``/etc/ld.so.cache``, then the default
  directories -- ``$ORIGIN`` the binary's own directory -- taking only a
  file that is ELF of the same class and machine.
* Mach-O: ``@rpath`` through the run paths, ``@loader_path`` and
  ``@executable_path`` the binary's directory, other paths as written.
* PE: the binary's own directory (Windows' search order goes on into a
  system this is not).

Reads only headers, on the thread the tree is made on.
"""

from __future__ import annotations

import os
from pathlib import Path

from navigator_plugin_binaries import ldcache

DEFAULT_DIRECTORIES = ("/lib", "/usr/lib", "/lib64", "/usr/lib64", "/usr/local/lib")

#: The most libraries the whole closure is followed through.
MAX_LIBRARIES = 500


def _elf_kind(path: Path) -> tuple[int, int, int] | None:
    """An ELF file's class, byte order and machine; None for anything else."""
    try:
        with open(path, "rb") as stream:
            head = stream.read(20)
    except OSError:
        return None
    if len(head) < 20 or head[:4] != b"\x7fELF":
        return None
    order = "little" if head[5] != 2 else "big"
    return head[4], head[5], int.from_bytes(head[18:20], order)


def _multiarch() -> list[str]:
    found = []
    for base in ("/lib", "/usr/lib"):
        try:
            found.extend(str(entry) for entry in Path(base).iterdir()
                         if entry.is_dir() and entry.name.count("-") >= 2 and entry.name.endswith(("-gnu", "-gnueabihf",
                                                                                                    "-musl", "-gnuabi64")))
        except OSError:
            pass
    return found


def _expanded(directory: str, origin: Path) -> str:
    lib = "lib64" if os.path.isdir("/lib64") else "lib"
    return (directory.replace("${ORIGIN}", str(origin)).replace("$ORIGIN", str(origin))
            .replace("${LIB}", lib).replace("$LIB", lib))


def elf_library(name: str, kind: tuple[int, int, int], origin: Path, rpath: list[str], runpath: list[str]) -> str:
    """Where *name* would load from for an ELF binary of *kind* in *origin*; "" when nowhere."""
    if "/" in name:
        return name if _elf_kind(Path(name)) == kind else ""
    directories: list[str] = []
    if rpath and not runpath:
        directories.extend(_expanded(each, origin) for each in rpath)
    directories.extend(each for each in os.environ.get("LD_LIBRARY_PATH", "").split(":") if each)
    directories.extend(_expanded(each, origin) for each in runpath)
    for directory in directories:
        candidate = Path(directory) / name
        if _elf_kind(candidate) == kind:
            return str(candidate)
    for candidate in ldcache.known().get(name, ()):
        if _elf_kind(Path(candidate)) == kind:
            return candidate
    for directory in (*_multiarch(), *DEFAULT_DIRECTORIES):
        candidate = Path(directory) / name
        if _elf_kind(candidate) == kind:
            return str(candidate)
    return ""


def elf_closure(needed: list[str], kind: tuple[int, int, int], origin: Path, rpath: list[str],
                runpath: list[str], read_needed) -> list[tuple[str, str]]:
    """Every library loaded, breadth first, each once: ``(name, path or "")``.
    *read_needed(path)* gives a library's own (needed, rpath, runpath)."""
    seen: dict[str, str] = {}
    queue = [(name, origin, rpath, runpath) for name in needed]
    while queue and len(seen) < MAX_LIBRARIES:
        name, where, its_rpath, its_runpath = queue.pop(0)
        if name in seen:
            continue
        path = elf_library(name, kind, where, its_rpath, its_runpath)
        seen[name] = path
        if path:
            try:
                more, more_rpath, more_runpath = read_needed(path)
            except (OSError, ValueError):
                continue
            # A library's RPATH also serves what it loads, with the binary's.
            queue.extend((each, Path(path).parent, more_rpath + its_rpath, more_runpath) for each in more)
    return list(seen.items())


def macho_library(name: str, origin: Path, rpaths: list[str]) -> str:
    def fill(text: str) -> str:
        return text.replace("@loader_path", str(origin)).replace("@executable_path", str(origin))

    if name.startswith("@rpath/"):
        for rpath in rpaths:
            candidate = Path(fill(rpath)) / name[len("@rpath/"):]
            if candidate.exists():
                return str(candidate)
        return ""
    candidate = Path(fill(name))
    return str(candidate) if candidate.exists() else ""


def pe_library(name: str, origin: Path) -> str:
    try:
        for entry in origin.iterdir():
            if entry.name.lower() == name.lower():
                return str(entry)
    except OSError:
        pass
    return ""
