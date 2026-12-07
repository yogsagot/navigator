"""The commit graph and git's output read into data, without running git."""

from __future__ import annotations

from navigator_plugin_git.graph import rows
from navigator_plugin_git.repo import parse_log, parse_name_status, parse_refs, parse_status


def drawn(commits):
    return [row.cells for row in rows(commits)]


def test_a_linear_history_is_one_lane():
    assert drawn([("c", ["b"]), ("b", ["a"]), ("a", [])]) == ["●", "●", "●"]


def test_a_branch_and_its_merge():
    assert drawn([("m", ["a2", "b2"]), ("a2", ["a1"]), ("b2", ["b1"]), ("b1", ["a1"]), ("a1", [])]) == [
        "●─╮", "● │", "│ ●", "│ ●", "●─╯"]


def test_two_branch_tips_meet_at_their_parent():
    assert drawn([("x", ["p"]), ("y", ["p"]), ("p", [])]) == ["●", "│ ●", "●─╯"]


def test_an_octopus_merge_tees_the_lanes_a_longer_line_passes():
    assert drawn([("o", ["a", "b", "c"]), ("a", ["r"]), ("b", ["r"]), ("c", ["r"]), ("r", [])]) == [
        "●─┬─╮", "● │ │", "│ ● │", "│ │ ●", "●─┴─╯"]


def test_a_criss_cross_joins_a_lane_through_another():
    assert drawn([("m2", ["a", "b"]), ("m1", ["b", "a"]), ("a", ["r"]), ("b", ["r"]), ("r", [])])[1] == "├─┼─●"


def test_each_cell_knows_its_lane_and_the_ascii_tier_has_stand_ins():
    row = rows([("m", ["a", "b"]), ("a", []), ("b", [])])[0]
    assert row.lanes == (0, 1, 1) and row.lane == 0
    assert row.ascii() == "*-\\"


def test_log_records_are_read_whole():
    output = (b"c1\x00p1 p2\x00Ann\x00ann@x\x00100\x00HEAD -> main, tag: v1\x00Merge it\x00\x00"
              b"p1\x00\x00Bob\x00bob@x\x0050\x00\x00first\x00\x00")
    commits = parse_log(output)
    assert [commit.sha for commit in commits] == ["c1", "p1"]
    assert commits[0].parents == ("p1", "p2") and commits[0].refs == ("HEAD -> main", "tag: v1")
    assert commits[1].parents == () and commits[1].refs == () and commits[1].time == 50


def test_refs_leave_out_a_remotes_head_and_mark_the_current_branch():
    output = (b"refs/heads/main\x00aaa\x00origin/main\x00[ahead 1]\n"
              b"refs/remotes/origin/HEAD\x00aaa\x00\x00\n"
              b"refs/remotes/origin/main\x00bbb\x00\x00\n"
              b"refs/tags/v1\x00ccc\x00\x00\n")
    branches = parse_refs(output, "main")
    assert [(b.name, b.kind, b.current, b.track) for b in branches] == [
        ("main", "local", True, "ahead 1"), ("origin/main", "remote", False, ""), ("v1", "tag", False, "")]
    assert branches[1].ref == "refs/remotes/origin/main"


def test_name_status_keeps_a_rename_and_odd_names_whole():
    output = b"M\x00a b.txt\x00R100\x00old\x00new\nline\x00A\x00x\x00"
    files = parse_name_status(output)
    assert [(f.status, f.path, f.old_path) for f in files] == [
        ("M", "a b.txt", ""), ("R", "new\nline", "old"), ("A", "x", "")]


def test_status_lists_a_file_changed_twice_under_both_groups():
    output = (b"# branch.oid abc\x00# branch.head main\x00# branch.upstream origin/main\x00# branch.ab +2 -1\x00"
              b"1 MM N... 100644 100644 100644 h1 h2 both.txt\x00"
              b"2 R. N... 100644 100644 100644 h1 h2 R100 new.txt\x00old.txt\x00"
              b"u UU N... 100644 100644 100644 100644 h1 h2 h3 conflict.txt\x00"
              b"? un tracked.txt\x00")
    status = parse_status(output)
    assert (status.branch, status.upstream, status.ahead, status.behind) == ("main", "origin/main", 2, 1)
    assert [(c.group, c.status, c.path, c.old_path) for c in status.changes] == [
        ("staged", "M", "both.txt", ""), ("changes", "M", "both.txt", ""),
        ("staged", "R", "new.txt", "old.txt"), ("conflict", "U", "conflict.txt", ""),
        ("untracked", "?", "un tracked.txt", "")]
