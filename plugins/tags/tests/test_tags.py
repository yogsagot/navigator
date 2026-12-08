"""The format, the panel's annotations and the arithmetic of changing a selection's tags."""

from __future__ import annotations

import os
from pathlib import Path, PurePosixPath

import pytest

from navigator.lib.drives.listing import DirEntry
from navigator.lib.drives.location import Location, Site

from navigator_plugin_tags import actions, panel, xdgtags


def test_the_format_is_dolphins():
    assert xdgtags.decode(b"red,work, later ,,red") == ["red", "work", "later"]
    assert xdgtags.encode(["red", "work"]) == b"red,work"
    assert xdgtags.parse("  a , b,a ") == ["a", "b"]
    with pytest.raises(ValueError):
        xdgtags.encode(["a,b"])


def test_read_and_quiet_failures(files):
    assert xdgtags.read(files / "a.txt") == ["red"]
    assert xdgtags.read(files / "b.txt") == []
    assert xdgtags.read(files / "missing") == []
    os.symlink("a.txt", files / "link")
    assert xdgtags.read(files / "link") == []  # a link's own, not its target's


def test_the_annotator_the_column_the_order_and_the_mark(files):
    os.setxattr(files / "c.txt", "user.xdg.tags", b"blue,red")
    entries = [DirEntry(name, False, 1) for name in ("..", "a.txt", "b.txt", "c.txt")]
    panel.annotate(Location.of(files), entries)
    by_name = {entry.name: entry for entry in entries}
    assert panel.tags_of(by_name["a.txt"]) == ["red"] and panel.tags_of(by_name["b.txt"]) == []
    assert panel.column_text(by_name["c.txt"]) == "blue, red"
    assert panel.sort_key(by_name["c.txt"]) < panel.sort_key(by_name["a.txt"])
    assert panel.sort_key(by_name["b.txt"]) is None
    assert panel.mark(None, by_name["a.txt"]) == ("•", "plugin_tags_mark")
    assert panel.mark(None, by_name["b.txt"]) is None


def test_the_annotator_leaves_other_drives_alone(files):
    entries = [DirEntry("a.txt", False, 1)]
    panel.annotate(Location(Site("sftp", "", "host"), PurePosixPath("/")), entries)
    assert entries[0].extra is None


def test_a_find_listing_is_annotated_by_each_entrys_directory(files):
    entry = DirEntry("a.txt", False, 1, directory=files)
    panel.annotate(None, [entry])
    assert panel.tags_of(entry) == ["red"]


def test_changing_a_selection_keeps_each_files_other_tags():
    current = {Path("a"): ["red", "work"], Path("b"): ["red", "home"]}
    assert actions.common_tags(current) == ["red"]
    # The box showed "red"; the user typed "green".
    assert actions.changed(current, ["green"]) == {Path("a"): ["work", "green"], Path("b"): ["home", "green"]}
    requests = actions.requests({Path("a"): ["x"], Path("b"): ["x"], Path("c"): []})
    assert [sorted(map(str, r.sources)) for r in requests] == [["a", "b"], ["c"]]
    assert requests[0].xattr_set == {"user.xdg.tags": b"x"} and requests[1].xattr_remove == {"user.xdg.tags"}


def test_find_walks_down_and_matches_any_case(files):
    from navigator.lib.system.job import Job

    os.setxattr(files / "deep" / "deeper" / "e.txt", "user.xdg.tags", b"Red")
    os.setxattr(files / "deep", "user.xdg.tags", b"red")
    found = actions.find(files, "RED", Job())
    assert sorted(entry.name for entry in found) == ["a.txt", "deep", "e.txt"]
    assert all(entry.directory is not None for entry in found)
