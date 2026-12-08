"""Each tool's output read into letters, roots found, and a directory's entries marked."""

from __future__ import annotations

from pathlib import Path

from navigator_plugin_vcs import backends
from navigator_plugin_vcs.marks import find_root, entries_of

SVN_XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<status><target path=".">
<entry path="src/a.c"><wc-status item="modified" props="none" revision="3"/></entry>
<entry path="src/new.c"><wc-status item="added" props="none" revision="-1"/></entry>
<entry path="gone.txt"><wc-status item="missing" props="none"/></entry>
<entry path="clash.txt"><wc-status item="conflicted" props="none"/></entry>
<entry path="notes.txt"><wc-status item="unversioned" props="none"/></entry>
<entry path="docs"><wc-status item="normal" props="modified"/></entry>
<entry path="build"><wc-status item="ignored" props="none"/></entry>
</target></status>"""


def test_hg_status_print0():
    output = b"M src/a.c\0A src/new.c\0R old.txt\0! gone.txt\0? notes.txt\0I build/x.o\0"
    assert backends.parse_hg(output) == {"src/a.c": "M", "src/new.c": "A", "old.txt": "D", "gone.txt": "D",
                                         "notes.txt": "?", "build/x.o": "!"}


def test_svn_status_xml():
    assert backends.parse_svn(SVN_XML) == {"src/a.c": "M", "src/new.c": "A", "gone.txt": "D", "clash.txt": "U",
                                           "notes.txt": "?", "docs": "M", "build": "!"}
    assert backends.parse_svn(b"not xml") == {}


def test_jj_diff_summary_with_a_rename():
    output = b"M src/a.c\nA src/new.c\nD old.txt\nR src/{b.c => c.c}\nR {x.txt => docs/x.txt}\n"
    assert backends.parse_jj(output) == {"src/a.c": "M", "src/new.c": "A", "old.txt": "D", "src/c.c": "R",
                                         "docs/x.txt": "R"}


def test_a_directorys_entries_take_the_strongest_letter_beneath(tmp_path):
    changes = {"src/a.c": "M", "src/deep/new.c": "A", "src/b.c": "?", "README": "A", "build/x.o": "!",
               "src/deep/x.o": "!", "other/y": "U"}
    assert entries_of(changes, tmp_path, tmp_path) == {"src": "M", "README": "A", "other": "U"}
    assert entries_of(changes, tmp_path, tmp_path / "src") == {"a.c": "M", "deep": "A", "b.c": "?"}
    assert entries_of(changes, tmp_path, tmp_path / "src" / "deep") == {"new.c": "A", "x.o": "!"}


def test_roots_nearest_first_and_git_left_to_git(tmp_path):
    (tmp_path / "hgrepo" / ".hg").mkdir(parents=True)
    (tmp_path / "hgrepo" / "sub").mkdir()
    found = find_root(tmp_path / "hgrepo" / "sub", enabled={"hg", "svn", "jj"})
    assert found.backend is backends.HG and found.root == tmp_path / "hgrepo"
    assert find_root(tmp_path / "hgrepo" / "sub", enabled={"svn"}) is None
    colocated = tmp_path / "both"
    (colocated / ".jj").mkdir(parents=True)
    (colocated / ".git").mkdir()
    assert find_root(colocated, enabled={"jj"}) is None
    assert find_root(colocated, enabled={"jj"}, colocated_jj=True).backend is backends.JJ
    inner_git = tmp_path / "hgrepo" / "vendor"
    (inner_git / ".git").mkdir(parents=True)
    assert find_root(inner_git, enabled={"hg"}) is None  # a git checkout inside: git's


def test_status_runs_in_the_root_for_the_directory(tools, tmp_path):
    prints, calls = tools
    prints("hg", b"M sub/a.txt\0")
    root = tmp_path / "repo"
    (root / "sub").mkdir(parents=True)
    assert backends.status(backends.HG, root, root / "sub") == {"sub/a.txt": "M"}
    call = calls()[-1]
    assert call["tool"] == "hg" and call["cwd"] == str(root) and call["args"][-1] == "sub" and call["hgplain"] == "1"
    assert backends.status(backends.SVN, root, root) is None  # svn printed nothing it was told to: failed
