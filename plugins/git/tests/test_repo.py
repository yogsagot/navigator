"""The git command layer against real temporary repositories."""

from __future__ import annotations

import pytest

from conftest import git, make_repo, needs_git
from navigator_plugin_git.repo import EMPTY_TREE, GitError, Repository

pytestmark = needs_git


def test_a_repository_is_found_from_any_directory_in_it_and_not_outside(repo_dir, tmp_path):
    (repo_dir / "sub").mkdir()
    repo = Repository.find(repo_dir / "sub")
    assert repo is not None and repo.root == repo_dir and repo.git_dir == repo_dir / ".git"
    assert Repository.find(tmp_path) is None


def test_the_log_reads_every_branch_or_one_and_the_files_of_a_commit(repo_dir):
    repo = Repository.find(repo_dir)
    every = repo.log(("--all",))
    assert [commit.subject for commit in every][0] in ("open work", "Merge branch 'topic'")
    assert {"open work", "Merge branch 'topic'", "topic work", "second on main", "root commit"} == \
        {commit.subject for commit in every}
    main = repo.log(("HEAD",))
    assert "open work" not in {commit.subject for commit in main}
    merge = next(commit for commit in main if commit.subject.startswith("Merge"))
    assert len(merge.parents) == 2 and any("HEAD -> main" in ref for ref in merge.refs)
    assert [(f.status, f.path) for f in repo.commit_files(merge)] == [("A", "t.txt")]
    root = main[-1]
    assert root.parents == () and [f.path for f in repo.commit_files(root)] == ["a.txt"]
    assert repo.log(("HEAD",), path="t.txt")[0].subject == "topic work"
    assert EMPTY_TREE


def test_show_reads_a_revision_the_index_and_says_nothing_for_a_missing_path(repo_dir):
    repo = Repository.find(repo_dir)
    (repo_dir / "a.txt").write_text("one\ntwo\nthree\n")
    git(repo_dir, "add", "a.txt")
    assert repo.show("HEAD", "a.txt") == b"one\ntwo\n"
    assert repo.show(":", "a.txt") == b"one\ntwo\nthree\n"
    assert repo.show("HEAD", "nowhere.txt") == b""


def test_staging_unstaging_rollback_and_commit(repo_dir):
    repo = Repository.find(repo_dir)
    (repo_dir / "a.txt").write_text("changed\n")
    (repo_dir / "new file.txt").write_text("new\n")
    status = repo.status()
    assert {(c.group, c.path) for c in status.changes} == {("changes", "a.txt"), ("untracked", "new file.txt")}
    repo.stage(["a.txt", "new file.txt"])
    assert {(c.group, c.path) for c in repo.status().changes} == {("staged", "a.txt"), ("staged", "new file.txt")}
    repo.unstage(["new file.txt"])
    assert ("untracked", "new file.txt") in {(c.group, c.path) for c in repo.status().changes}
    sha = repo.commit("Change a\n\nThe body.")
    assert repo.message(sha) == "Change a\n\nThe body."
    repo.commit("Change a, better", amend=True)
    assert repo.log(limit=1)[0].subject == "Change a, better"
    (repo_dir / "a.txt").write_text("spoilt\n")
    change = next(c for c in repo.status().changes if c.path == "a.txt")
    repo.rollback([change])
    assert (repo_dir / "a.txt").read_text() == "changed\n"


def test_branches_are_created_checked_out_renamed_merged_and_deleted(repo_dir):
    repo = Repository.find(repo_dir)
    assert {(b.name, b.kind, b.current) for b in repo.branches()} >= {
        ("main", "local", True), ("open", "local", False), ("topic", "local", False), ("v1", "tag", False)}
    repo.create_branch("work", "HEAD")
    assert repo.current_branch() == "work"
    repo.rename_branch("work", "job")
    assert repo.current_branch() == "job"
    repo.checkout("main")
    assert repo.merge("refs/heads/open") is True
    assert repo.log(limit=1)[0].subject in ("open work", "Merge branch 'open'")
    repo.delete_branch("job")
    assert "job" not in {b.name for b in repo.branches()}
    assert not repo.check_branch_name("bad..name") and repo.check_branch_name("good/name")
    repo.checkout("refs/tags/v1")
    assert repo.current_branch() == "" and repo.head_name()


def test_an_unmerged_branch_is_refused_then_deleted_by_force(repo_dir):
    repo = Repository.find(repo_dir)
    with pytest.raises(GitError, match="not fully merged"):
        repo.delete_branch("open")
    repo.delete_branch("open", force=True)
    assert "open" not in {b.name for b in repo.branches()}


def test_a_merge_that_conflicts_says_so_and_leaves_the_conflict(repo_dir):
    repo = Repository.find(repo_dir)
    repo.create_branch("left", "HEAD")
    (repo_dir / "a.txt").write_text("left\n")
    repo.stage(["a.txt"])
    repo.commit("left side")
    repo.checkout("main")
    (repo_dir / "a.txt").write_text("right\n")
    repo.stage(["a.txt"])
    repo.commit("right side")
    assert repo.merge("refs/heads/left") is False
    assert [(c.group, c.path) for c in repo.status().changes] == [("conflict", "a.txt")]


def test_a_remote_branch_is_checked_out_as_a_tracking_branch(repo_dir, tmp_path):
    remote = tmp_path / "remote.git"
    git(tmp_path, "clone", "-q", "--bare", str(repo_dir), str(remote))
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "-q", str(remote), str(clone))
    repo = Repository.find(clone)
    remotes = {b.name for b in repo.branches() if b.kind == "remote"}
    assert "origin/topic" in remotes and "origin/HEAD" not in remotes
    assert repo.checkout_remote("origin/topic") == "topic"
    branch = next(b for b in repo.branches() if b.name == "topic")
    assert branch.current and branch.upstream == "origin/topic"


def test_an_empty_repository_has_no_log_rather_than_an_error(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    repo = Repository.find(tmp_path)
    assert repo.log() == [] and repo.head_name() == "main"  # the branch is named before its first commit
    (tmp_path / "x").write_text("x")
    repo.stage(["x"])
    repo.unstage(["x"])
    assert [c.group for c in repo.status().changes] == ["untracked"]


def test_make_repo_is_what_the_window_tests_expect(tmp_path):
    assert (make_repo(tmp_path / "r") / "t.txt").exists()
