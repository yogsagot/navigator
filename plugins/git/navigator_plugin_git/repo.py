"""The git command, and what it says, read into data: no widgets here.

Every call is ``git -C ROOT ...`` with ``LC_ALL=C`` (git's words in one
language, for the parsers) and ``GIT_OPTIONAL_LOCKS=0`` (a read never takes
``index.lock`` from under the user's own command), as the panels' status runs it
(:mod:`navigator_plugin_git.status`).  Output that names files is asked for
NUL-separated (``-z``), so a name with a blank or a newline in it comes through
whole.  **Every call blocks**: run them on a thread (``Background``,
``run_with_progress``, ``asyncio.to_thread``), never on the loop.

A refusal is :class:`GitError`, carrying git's own words for the user.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

__all__ = ["Branch", "Change", "Commit", "CommitFile", "GitError", "Repository", "Status", "available"]

#: Seconds a read may take; a write (commit, merge, checkout) gets :data:`WRITE_TIMEOUT`.
TIMEOUT = 30.0
WRITE_TIMEOUT = 300.0
#: Git's empty tree, the parent a root commit is compared with.
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
#: The fields ``log`` asks for, each ended by a NUL; a record ends with a NUL more.
LOG_FORMAT = "%H%x00%P%x00%an%x00%ae%x00%at%x00%D%x00%s%x00"


class GitError(Exception):
    """git refused: its message, as it wrote it (``stderr``, else ``stdout``)."""


def available() -> str | None:
    """Where ``git`` is, or None when it is not installed."""
    return shutil.which("git")


def _environment() -> dict[str, str]:
    return dict(os.environ, LC_ALL="C", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")


# -- what git says -------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Commit:
    """One commit as the log lists it."""

    sha: str
    parents: tuple[str, ...]
    author: str
    email: str
    #: Seconds since the epoch.
    time: int
    #: The refs at it: ``HEAD -> main``, ``origin/main``, ``tag: v1.0``.
    refs: tuple[str, ...]
    subject: str

    @property
    def short(self) -> str:
        """The hash's first eight characters."""
        return self.sha[:8]


@dataclass(frozen=True)
class Branch:
    """A local or remote branch, or a tag."""

    #: ``main``, ``origin/main``, ``v1.0``.
    name: str
    #: ``local``, ``remote`` or ``tag``.
    kind: str
    sha: str
    #: The checked-out one.
    current: bool = False
    #: A local branch's upstream (``origin/main``), and how far it is ahead and behind.
    upstream: str = ""
    track: str = ""

    @property
    def ref(self) -> str:
        """What git calls it whatever its kind: ``refs/heads/main``, ``refs/remotes/origin/main``, ``refs/tags/v1``."""
        return {"local": "refs/heads/", "remote": "refs/remotes/", "tag": "refs/tags/"}[self.kind] + self.name


@dataclass(frozen=True)
class CommitFile:
    """One file a commit changed."""

    #: ``M``, ``A``, ``D``, ``R``, ``C``, ``T``.
    status: str
    path: str
    #: A rename's or copy's old path.
    old_path: str = ""


@dataclass(frozen=True)
class Change:
    """One file in the work tree's state, as the Commit window lists it."""

    path: str
    #: ``staged``, ``changes`` (not staged), ``untracked``, ``conflict``.
    group: str
    #: The panel's letter: ``M``, ``A``, ``D``, ``R``, ``?``, ``U``.
    status: str
    old_path: str = ""


@dataclass(frozen=True)
class Status:
    """The work tree's state: the branch, how far it is from its upstream, and every change."""

    branch: str = ""
    detached: bool = False
    upstream: str = ""
    ahead: int = 0
    behind: int = 0
    changes: tuple[Change, ...] = ()

    def of(self, group: str) -> list[Change]:
        """The changes in *group*."""
        return [change for change in self.changes if change.group == group]


def parse_log(output: bytes) -> list[Commit]:
    """``git log -z --format=LOG_FORMAT`` (each field ended by a NUL, each
    record by one more) as commits."""
    fields = output.decode("utf-8", "replace").split("\0")
    commits = []
    index = 0
    while index + 7 <= len(fields):
        sha, parents, author, email, when, refs, subject = fields[index:index + 7]
        index += 7
        # -z ends each record with a NUL of its own: an empty field before the next.
        while index < len(fields) and fields[index] == "":
            index += 1
        sha = sha.strip()
        if not sha:
            continue
        commits.append(Commit(sha, tuple(parents.split()), author, email, int(when or 0),
                              tuple(ref.strip() for ref in refs.split(",") if ref.strip()), subject))
    return commits


def parse_refs(output: bytes, current: str) -> list[Branch]:
    """``git for-each-ref --format=%(refname)%00%(objectname)%00%(upstream:short)%00%(upstream:track)``,
    a line each.  ``refs/remotes/*/HEAD`` is left out: it names a branch listed already."""
    found = []
    for line in output.decode("utf-8", "replace").splitlines():
        parts = line.split("\0")
        if len(parts) < 4:
            continue
        ref, sha, upstream, track = parts[:4]
        for prefix, kind in (("refs/heads/", "local"), ("refs/remotes/", "remote"), ("refs/tags/", "tag")):
            if ref.startswith(prefix):
                name = ref[len(prefix):]
                if kind == "remote" and name.endswith("/HEAD"):
                    break
                found.append(Branch(name, kind, sha, kind == "local" and name == current, upstream,
                                    track.strip("[]")))
                break
    return found


def parse_name_status(output: bytes) -> list[CommitFile]:
    """``git diff-tree -r -z --name-status`` (and ``diff --name-status -z``):
    a status, then one path -- two for a rename or a copy, old first."""
    parts = output.decode("utf-8", "surrogateescape").split("\0")
    files = []
    index = 0
    while index < len(parts):
        status = parts[index]
        if not status:
            index += 1
            continue
        letter = status[0]
        if letter in "RC" and index + 2 < len(parts):
            files.append(CommitFile(letter, parts[index + 2], parts[index + 1]))
            index += 3
        elif index + 1 < len(parts):
            files.append(CommitFile(letter, parts[index + 1]))
            index += 2
        else:
            break
    return files


def _letter(code: str) -> str:
    return {"C": "R", "T": "M", ".": ""}.get(code, code)


def parse_status(output: bytes) -> Status:
    """``git status --porcelain=v2 -z --branch --untracked-files=all``.

    A file changed both in the index and in the work tree is listed twice, staged
    and changed, as PyCharm lists it; a conflicted one once, under ``conflict``."""
    branch = upstream = ""
    detached = False
    ahead = behind = 0
    changes: list[Change] = []
    records = output.decode("utf-8", "surrogateescape").split("\0")
    index = 0
    while index < len(records):
        record = records[index]
        index += 1
        if not record:
            continue
        if record.startswith("# branch.head "):
            branch = record.split(" ", 2)[2]
            detached = branch == "(detached)"
        elif record.startswith("# branch.upstream "):
            upstream = record.split(" ", 2)[2]
        elif record.startswith("# branch.ab "):
            _, _, plus, minus = record.split(" ")
            ahead, behind = int(plus.lstrip("+")), int(minus.lstrip("-"))
        elif record.startswith("1 "):
            fields = record.split(" ", 8)
            xy, path = fields[1], fields[8]
            changes += _both(xy, path)
        elif record.startswith("2 "):
            fields = record.split(" ", 9)
            xy, path = fields[1], fields[9]
            old = records[index] if index < len(records) else ""
            index += 1
            changes += _both(xy, path, old)
        elif record.startswith("u "):
            changes.append(Change(record.split(" ", 10)[10], "conflict", "U"))
        elif record.startswith("? "):
            changes.append(Change(record[2:], "untracked", "?"))
    return Status(branch, detached, upstream, ahead, behind, tuple(changes))


def _both(xy: str, path: str, old: str = "") -> list[Change]:
    found = []
    if _letter(xy[0]):
        found.append(Change(path, "staged", _letter(xy[0]), old))
    if _letter(xy[1]):
        found.append(Change(path, "changes", _letter(xy[1]), old if not _letter(xy[0]) else ""))
    return found


# -- the repository ------------------------------------------------------------------------------------


@dataclass
class Repository:
    """One work tree: *root* its top directory, *git_dir* its ``.git``."""

    root: Path
    git_dir: Path
    #: Commands run, for the tests: ``[(args, ...)]``.
    trace: list[tuple[str, ...]] = field(default_factory=list, repr=False)

    @classmethod
    def find(cls, path: Path) -> Repository | None:
        """The work tree *path* is in, or None (not one, git missing or failing)."""
        if available() is None:
            return None
        try:
            done = subprocess.run(["git", "-C", str(path), "rev-parse", "--show-toplevel", "--absolute-git-dir"],
                                  stdin=subprocess.DEVNULL, capture_output=True, timeout=TIMEOUT,
                                  env=_environment(), check=False)
        except (OSError, subprocess.SubprocessError):
            return None
        lines = done.stdout.decode("utf-8", "surrogateescape").splitlines()
        if done.returncode != 0 or len(lines) < 2:
            return None
        return cls(Path(lines[0]), Path(lines[1]))

    def run(self, *args: str, timeout: float = TIMEOUT, input: bytes | None = None) -> bytes:
        """``git -C ROOT ARGS``'s output; :class:`GitError` when it fails."""
        self.trace.append(args)
        try:
            done = subprocess.run(["git", "-C", str(self.root), *args], input=input,
                                  stdin=None if input is not None else subprocess.DEVNULL,
                                  capture_output=True, timeout=timeout, env=_environment(), check=False)
        except subprocess.TimeoutExpired as error:
            raise GitError(f"git {args[0]} took longer than {int(timeout)} seconds") from error
        except OSError as error:
            raise GitError(f"git: {error.strerror or error}") from error
        if done.returncode != 0:
            said = (done.stderr or done.stdout).decode("utf-8", "replace").strip()
            raise GitError(said or f"git {args[0]} failed ({done.returncode})")
        return done.stdout

    # -- reading --------------------------------------------------------------------------------------

    def staged_diff(self, limit: int = 256 * 1024) -> tuple[str, bool]:
        """What is staged, as ``git diff --cached`` shows it (no colour, no
        external diff program), and whether it was cut at *limit* bytes."""
        data = self.run("diff", "--cached", "--no-color", "--no-ext-diff", "--stat", "--patch")
        cut = len(data) > limit
        return data[:limit].decode("utf-8", "replace"), cut

    def current_branch(self) -> str:
        """The branch checked out, or "" with HEAD detached."""
        try:
            return self.run("symbolic-ref", "--quiet", "--short", "HEAD").decode().strip()
        except GitError:
            return ""

    def head_name(self) -> str:
        """What HEAD is, for a title: the branch, a short sha when detached, "" before the first commit."""
        name = self.current_branch()
        if name:
            return name
        try:
            return self.run("rev-parse", "--short", "HEAD").decode().strip()
        except GitError:
            return ""

    def branches(self) -> list[Branch]:
        """Every local branch, remote branch and tag, the current one marked."""
        output = self.run("for-each-ref", "--format=%(refname)%00%(objectname)%00%(upstream:short)%00%(upstream:track)",
                          "refs/heads", "refs/remotes", "refs/tags")
        return parse_refs(output, self.current_branch())

    def log(self, refs: tuple[str, ...] = ("HEAD",), limit: int = 1000, *, skip: int = 0, path: str = "",
            grep: str = "", author: str = "") -> list[Commit]:
        """Commits reachable from *refs* (``("--all",)`` for every branch), newest
        first, parents before children kept in graph order (``--topo-order``)."""
        args = ["log", "-z", f"--format={LOG_FORMAT}", "--topo-order", f"--max-count={limit}", f"--skip={skip}"]
        if grep:
            args += [f"--grep={grep}", "--regexp-ignore-case", "--fixed-strings"]
        if author:
            args.append(f"--author={author}")
        args += list(refs)
        if path:
            args += ["--", path]
        try:
            return parse_log(self.run(*args))
        except GitError as error:
            # A repository with no commit yet has no HEAD to read from.
            if "does not have any commits" in str(error) or "unknown revision" in str(error):
                return []
            raise

    def message(self, sha: str) -> str:
        """A commit's whole message, as written."""
        return self.run("log", "-1", "--format=%B", sha).decode("utf-8", "replace").rstrip("\n")

    def commit_files(self, commit: Commit) -> list[CommitFile]:
        """What *commit* changed against its first parent (the empty tree for a root commit)."""
        parent = commit.parents[0] if commit.parents else EMPTY_TREE
        return parse_name_status(self.run("diff-tree", "-r", "-z", "--name-status", "-M", parent, commit.sha))

    def show(self, revision: str, path: str) -> bytes:
        """*path* as it is in *revision* (``HEAD``, a sha, ``:`` for the index) --
        empty when it is not there."""
        spec = f":{path}" if revision == ":" else f"{revision}:{path}"
        try:
            return self.run("show", spec)
        except GitError:
            return b""

    def status(self) -> Status:
        """The work tree's :class:`Status`, untracked files listed one by one."""
        return parse_status(self.run("status", "--porcelain=v2", "-z", "--branch", "--untracked-files=all"))

    # -- changing -------------------------------------------------------------------------------------

    def stage(self, paths: list[str]) -> None:
        """``git add --all`` *paths*: stage them, deletions included; nothing for none."""
        if paths:
            self.run("add", "--all", "--", *paths)

    def unstage(self, paths: list[str]) -> None:
        """Take *paths* out of the index back to HEAD's version, or out of it altogether before the
        first commit."""
        if not paths:
            return
        if self.log(limit=1):
            self.run("restore", "--staged", "--", *paths)
        else:
            self.run("rm", "--cached", "--quiet", "-r", "--", *paths)  # nothing committed yet: no HEAD to restore from

    def rollback(self, changes: list[Change]) -> None:
        """The changes taken back: a tracked file as HEAD has it, staged or not; an
        untracked file is left alone (PyCharm's Rollback does not delete files)."""
        tracked = [change.path for change in changes if change.group in ("staged", "changes")]
        if tracked:
            self.run("restore", "--staged", "--worktree", "--source=HEAD", "--", *tracked, timeout=WRITE_TIMEOUT)

    def commit(self, message: str, *, amend: bool = False) -> str:
        """A commit of what is staged with *message*; its sha."""
        args = ["commit", "--file=-", "--cleanup=strip"]
        if amend:
            args.append("--amend")
        self.run(*args, input=message.encode("utf-8"), timeout=WRITE_TIMEOUT)
        return self.run("rev-parse", "HEAD").decode().strip()

    def checkout(self, ref: str) -> None:
        """A local branch checked out; a tag, remote branch or sha detached."""
        if _is_revision(ref):
            self.run("switch", "--detach", ref, timeout=WRITE_TIMEOUT)
        else:
            self.run("switch", "--no-guess", ref, timeout=WRITE_TIMEOUT)

    def checkout_remote(self, remote_branch: str, local_name: str = "") -> str:
        """A local branch tracking *remote_branch* (``origin/feature``), checked out; its name."""
        name = local_name or remote_branch.split("/", 1)[1]
        self.run("switch", "--create", name, "--track", remote_branch, timeout=WRITE_TIMEOUT)
        return name

    def create_branch(self, name: str, start: str = "HEAD", *, checkout: bool = True) -> None:
        """Create branch *name* at *start*, switching to it when *checkout*."""
        if checkout:
            self.run("switch", "--create", name, start, timeout=WRITE_TIMEOUT)
        else:
            self.run("branch", name, start)

    def rename_branch(self, old: str, new: str) -> None:
        """Rename branch *old* to *new*."""
        self.run("branch", "--move", old, new)

    def delete_branch(self, name: str, *, force: bool = False) -> None:
        """*name* deleted; git refuses one not merged unless *force*."""
        self.run("branch", "--delete", *(["--force"] if force else []), name)

    def merge(self, ref: str) -> bool:
        """*ref* merged into the branch checked out: True when it is done, False
        when it stopped on conflicts (the work tree then has them to resolve)."""
        try:
            self.run("merge", "--no-edit", ref, timeout=WRITE_TIMEOUT)
            return True
        except GitError as error:
            if "CONFLICT" in str(error) or "Automatic merge failed" in str(error):
                return False
            raise

    def check_branch_name(self, name: str) -> bool:
        """Whether git accepts *name* as a branch name."""
        try:
            self.run("check-ref-format", "--branch", name)
            return True
        except GitError:
            return False


def _is_revision(ref: str) -> bool:
    """A tag, a remote branch or a sha: checked out detached, as PyCharm's *Checkout Tag or Revision*."""
    return ref.startswith(("refs/tags/", "refs/remotes/")) or (len(ref) >= 7 and all(c in "0123456789abcdef" for c in ref))
