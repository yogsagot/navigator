"""Which repository a directory is in, and the letters of its entries.

A directory's own entries get their letter; a sub-directory takes the
strongest letter of what is changed beneath it (:data:`PRIORITY`, as the git plugin's), never
an ignored one.  The letters of each directory read are kept in
:data:`MARKS`, replaced whole when read again, for the panels to paint.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from navigator_plugin_vcs.backends import BACKENDS, JJ, Backend

#: Which letter a directory takes from the entries beneath it, the first found winning (as the git plugin's;
#: ``!`` is not here: an ignored file deep down says nothing of its directory).
PRIORITY = "UMDRA?"

#: The letters and the stylesheet classes that colour them in ``Panel::mark`` (the colours ``$vcs-*``).
CLASSES = {
    "M": "modified", "A": "added", "D": "deleted", "R": "renamed",
    "?": "untracked", "!": "ignored", "U": "conflict",
}


@dataclass(frozen=True)
class Repository:
    backend: Backend
    root: Path


def find_root(directory: Path, *, enabled: set[str], colocated_jj: bool = False) -> Repository | None:
    """The nearest repository holding *directory* whose kind is *enabled*.  A jj repository that is also
    a git one (``jj git init --colocate``) is git's, unless *colocated_jj*."""
    for place in (directory, *directory.parents):
        for backend in BACKENDS:
            if backend.name in enabled and (place / backend.marker).is_dir():
                if backend is JJ and not colocated_jj and (place / ".git").exists():
                    continue
                return Repository(backend, place)
        if (place / ".git").exists():
            return None  # git's: the git plugin's letters
    return None


def _stronger(old: str | None, new: str) -> str:
    if old is None or old not in PRIORITY:
        return new
    if new not in PRIORITY:
        return old
    return new if PRIORITY.index(new) < PRIORITY.index(old) else old


def entries_of(changes: dict[str, str], root: Path, directory: Path) -> dict[str, str]:
    """*changes* (root-relative paths -> letters) as the letters of *directory*'s own entries."""
    try:
        prefix = directory.relative_to(root).as_posix()
    except ValueError:
        return {}
    prefix = "" if prefix == "." else prefix + "/"
    marks: dict[str, str] = {}
    for path, letter in changes.items():
        path = path.rstrip("/")
        if prefix and not path.startswith(prefix):
            continue
        rest = path[len(prefix):]
        if not rest:
            continue
        name, slash, _deeper = rest.partition("/")
        if slash:
            if letter == "!":
                continue
            marks[name] = _stronger(marks.get(name), letter)
        else:
            marks[name] = letter if name not in marks else _stronger(marks[name], letter)
    return marks
