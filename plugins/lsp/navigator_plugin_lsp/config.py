"""``lsp.ini`` beside ``navigator.ini``: which language server a file is edited with.

Its shape is ``highlight.ini``'s: a section is a mask (``;``-separated
patterns, case aside), the first that takes the file's name wins, and its
keys say what to run --

- ``command``: the server's command line, split as a shell splits words; empty
  or ``none`` means no server for these files;
- ``language``: the protocol's ``languageId`` (else the mask's first extension);
- ``roots``: names (``;``-separated) whose presence in a directory makes it the
  project's root, looked for from the file's directory up; none found, the
  file's directory is the root.

Read on a thread (:func:`spec_for`) and again only once the file has changed;
missing or broken, the template's rules (``lsp.ini`` beside this module).
"""

from __future__ import annotations

import configparser
import fnmatch
import os
import shlex
import threading
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from navigator.lib.config import associations
from navigator.lib.config.associations import path_of, patterns

#: The file beside ``navigator.ini`` saying which server runs for which file
#: (``Host.register_config_file``): the name it had when this was Navigator's.
LSP = "lsp.ini"
#: Its template, shipped beside this module: what a new one is written from.
TEMPLATE = Path(__file__).with_name("lsp.ini")

#: What ``roots`` is when a section does not say: the usual project files.
DEFAULT_ROOTS = (".git", ".hg", ".svn")


@dataclass(frozen=True)
class ServerSpec:
    """One section of ``lsp.ini``: what to run for the files it takes."""

    mask: str
    command: tuple[str, ...]
    language: str
    roots: tuple[str, ...] = DEFAULT_ROOTS

    @property
    def name(self) -> str:
        """The program's name, for what is said about it."""
        return os.path.basename(self.command[0]) if self.command else ""


def _language_of(mask: str) -> str:
    for pattern in patterns(mask):
        stem, dot, extension = pattern.rpartition(".")
        if dot and extension and "*" not in extension and "?" not in extension:
            return extension.lower()
    return "plaintext"


def parse(text: str, source: str = "<string>") -> tuple[ServerSpec, ...]:
    """*text*'s sections, in order; ``ValueError`` when it is not an ``.ini``."""
    parser = configparser.ConfigParser(
        interpolation=None, delimiters=("=",), comment_prefixes=("#", ";"),
        inline_comment_prefixes=None, empty_lines_in_values=False, default_section="\0",
    )
    try:
        parser.read_string(text, source)
    except configparser.Error as error:
        raise ValueError(str(error)) from None
    specs = []
    for section in parser.sections():
        line = parser.get(section, "command", fallback="").strip()
        try:
            words = tuple(shlex.split(line))
        except ValueError:
            words = ()
        if words == ("none",):
            words = ()
        language = parser.get(section, "language", fallback="").strip() or _language_of(section)
        roots = tuple(name.strip() for name in parser.get(section, "roots", fallback="").split(";")
                      if name.strip()) or DEFAULT_ROOTS
        specs.append(ServerSpec(section, words, language, roots))
    return tuple(specs)


@lru_cache(maxsize=1)
def default_specs() -> tuple[ServerSpec, ...]:
    """The language servers the shipped ``lsp.ini`` names, read once."""
    return parse(TEMPLATE.read_text(encoding="utf-8"), LSP)


_lock = threading.Lock()
_cache: dict[str, tuple[tuple[int, int, int], tuple[ServerSpec, ...]]] = {}


def read() -> tuple[ServerSpec, ...]:
    """``lsp.ini``, read again only once it has changed.  Touches the disk:
    run it on a thread."""
    path = path_of(LSP)
    revision = associations.layer_revision
    try:
        info = os.stat(path)
    except OSError:
        return _layered(default_specs())
    stamp = (info.st_mtime_ns, info.st_size, revision)
    with _lock:
        cached = _cache.get(str(path))
        if cached is not None and cached[0] == stamp:
            return cached[1]
    try:
        specs = parse(path.read_text(encoding="utf-8", errors="replace"), str(path))
    except (OSError, ValueError):
        specs = default_specs()
    specs = _layered(specs)
    with _lock:
        _cache[str(path)] = (stamp, specs)
    return specs


def _layered(specs: tuple[ServerSpec, ...]) -> tuple[ServerSpec, ...]:
    """*specs* with the plugins' layers of ``lsp.ini`` after them."""
    for source, text in associations.layer_texts(LSP):
        try:
            specs = specs + parse(text, source)
        except ValueError as error:
            associations._report(error, source)
    return specs


def matching(specs: tuple[ServerSpec, ...], file_name: str) -> ServerSpec | None:
    """The first of *specs* whose mask takes *file_name*, if it has a command."""
    name = file_name.lower()
    for spec in specs:
        if any(fnmatch.fnmatchcase(name, pattern.lower()) for pattern in patterns(spec.mask)):
            return spec if spec.command else None
    return None


def spec_for(path: Path) -> ServerSpec | None:
    """The server for the file at *path*, or None.  Reads ``lsp.ini``: on a thread."""
    return matching(read(), path.name)


def root_for(path: Path, spec: ServerSpec) -> Path:
    """The project *path* is in: the nearest directory, from the file's own up,
    holding one of *spec*'s ``roots``; else the file's directory.  Looks at the
    disk: on a thread."""
    start = path.absolute().parent
    for directory in (start, *start.parents):
        if any((directory / name).exists() for name in spec.roots):
            return directory
    return start
