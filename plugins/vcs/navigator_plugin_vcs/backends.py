"""What Mercurial, Subversion and Jujutsu say of a directory, as git's
letters: ``M`` modified, ``A`` added, ``D`` deleted or missing, ``R``
renamed or replaced, ``U`` in conflict, ``?`` not tracked, ``!`` ignored.

Each backend runs its command in the repository's root, for the directory
asked about and what is beneath it, and parses what it prints into paths
relative to the root.  Read-only: ``hg status``, ``svn status`` (the working
copy only, never the server) and ``jj diff --summary`` -- which, as every
``jj`` command does, first records the working copy's changes.
"""

from __future__ import annotations

import os
import re
import subprocess
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

#: How long one command may take before the panel does without it.
TIMEOUT = 5.0


@dataclass(frozen=True)
class Backend:
    """One VCS: the directory that marks its root, and how to ask it."""

    name: str
    marker: str


HG = Backend("hg", ".hg")
SVN = Backend("svn", ".svn")
JJ = Backend("jj", ".jj")
BACKENDS = (JJ, HG, SVN)


def _run(argv: list[str], root: Path, extra_env: dict[str, str] | None = None) -> bytes | None:
    env = dict(os.environ, LC_ALL="C", **(extra_env or {}))
    try:
        done = subprocess.run(argv, cwd=root, stdin=subprocess.DEVNULL, capture_output=True, timeout=TIMEOUT,
                              env=env, check=False)
    except (OSError, subprocess.SubprocessError):
        return None  # not installed, or one that hangs
    return done.stdout if done.returncode == 0 else None


def _relative(root: Path, directory: Path) -> str:
    rel = os.path.relpath(directory, root)
    return "." if rel == "." else rel


# -- Mercurial ------------------------------------------------------------------------------------

_HG = {"M": "M", "A": "A", "R": "D", "!": "D", "?": "?", "I": "!"}


def hg_argv(rel: str, ignored: bool) -> list[str]:
    return ["hg", "status", "--print0", "-mardu" + ("i" if ignored else ""), "--", rel]


def parse_hg(output: bytes) -> dict[str, str]:
    found = {}
    for record in output.decode("utf-8", "surrogateescape").split("\0"):
        if len(record) > 2 and record[1] == " " and record[0] in _HG:
            found[record[2:]] = _HG[record[0]]
    return found


# -- Subversion -----------------------------------------------------------------------------------

_SVN = {"modified": "M", "added": "A", "deleted": "D", "missing": "D", "replaced": "R", "conflicted": "U",
        "obstructed": "U", "unversioned": "?", "ignored": "!"}


def svn_argv(rel: str, ignored: bool) -> list[str]:
    return ["svn", "status", "--xml", "--depth=infinity", *(["--no-ignore"] if ignored else []), rel]


def parse_svn(output: bytes) -> dict[str, str]:
    found = {}
    try:
        root = ET.fromstring(output)
    except ET.ParseError:
        return found
    for entry in root.iter("entry"):
        status = entry.find("wc-status")
        if status is None:
            continue
        item, props = status.get("item", ""), status.get("props", "none")
        letter = _SVN.get(item) or ("M" if props in ("modified", "conflicted") else "")
        if status.get("tree-conflicted") == "true" or props == "conflicted":
            letter = "U"
        path = entry.get("path", "")
        if letter and path:
            found[path[2:] if path.startswith("./") else path] = letter
    return found


# -- Jujutsu --------------------------------------------------------------------------------------

_JJ_RENAME = re.compile(r"^(?P<pre>.*)\{(?P<old>.*) => (?P<new>.*)\}(?P<post>.*)$")


def jj_argv(rel: str, ignored: bool) -> list[str]:
    return ["jj", "--no-pager", "--color=never", "diff", "--summary", "-r", "@", "--", rel]


def parse_jj(output: bytes) -> dict[str, str]:
    found = {}
    for line in output.decode("utf-8", "surrogateescape").splitlines():
        if len(line) < 3 or line[1] != " ":
            continue
        code, path = line[0], line[2:]
        if code in "RC":
            renamed = _JJ_RENAME.match(path)
            if renamed:
                path = (renamed["pre"] + renamed["new"] + renamed["post"]).replace("//", "/")
            code = "R"
        if code in "MADR":
            found[path] = code
    return found


def status(backend: Backend, root: Path, directory: Path, *, ignored: bool = False) -> dict[str, str] | None:
    """Every changed path at or under *directory*, relative to *root*, with its letter; None when the
    command could not say (not installed, failed, too slow)."""
    rel = _relative(root, directory)
    if backend is HG:
        output = _run(hg_argv(rel, ignored), root, {"HGPLAIN": "1"})
        return None if output is None else parse_hg(output)
    if backend is SVN:
        output = _run(svn_argv(rel, ignored), root)
        return None if output is None else parse_svn(output)
    output = _run(jj_argv(rel, ignored), root)
    return None if output is None else parse_jj(output)
