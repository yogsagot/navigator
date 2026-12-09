"""The handlers behind ``log_window.nml``.

Everything git says is read on a thread (one ``Background`` worker), and only
the newest read is shown: the branches and the log when the window opens, on
Ctrl+R and when a branch is chosen; a commit's message and files whenever the
cursor rests on another commit.  The filter narrows what was read, without
reading again; the graph is left out while it does, a filtered list's lanes
meaning nothing.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navkit.reactive import effect
from navml.background import Background, Outcome
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import ChosenEvent, TreeNode
from navml.widgets.window import Window

from navigator_plugin_git import graph
from navigator_plugin_git.branch_tree.branch_tree import ALL, build
from navigator_plugin_git.commit_list import LogRow
from navigator_plugin_git.commit_list.commit_list import short_date
from navigator_plugin_git.repo import Branch, Commit, CommitFile, GitError, Repository

_READER = Background("nav-git-log", workers=1)


def matches(commit: Commit, text: str) -> bool:
    """Whether every word of *text* is found, ignoring case, in *commit*'s subject, author, email or
    hash."""
    words = text.lower().split()
    haystack = f"{commit.subject} {commit.author} {commit.email} {commit.sha}".lower()
    return all(word in haystack for word in words)


class LogWindow(Window):
    """The history of *repo*, from *ref* (``--all``, ``HEAD``, a branch's full
    ref), of *path* alone when given (a file's history)."""

    @staticmethod
    def caption_width(text: str) -> int:
        """How many cells *text* takes drawn as a caption, its ``~`` marks gone (the filter's label)."""
        from navkit.bidi import display_width
        from navkit.text import caption_runs

        return sum(display_width(run) for run, _ in caption_runs(text))

    def __init__(self, repo: Repository | None = None, ref: str = "", path: str = "", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        from navigator_plugin_git.settings import settings

        self.repo = repo
        self.ref = ref or (ALL if settings().all_branches else "HEAD")
        self.path = path
        self.read_commits: list[Commit] = []
        self._rows: list[LogRow] = []
        self._reads = 0
        self._details_for = ""
        self._filtered = ""
        #: The branches last shown, and the head they were shown with: the tree is
        #: built again only when they change, so a re-read keeps its cursor.
        self._head = ""
        self._branches: list[Branch] = []
        self._name()

    def _name(self) -> None:
        root = self.repo.root.name if self.repo is not None else ""
        shown = self.ref if self.ref not in (ALL, "HEAD") else ""
        shown = shown.removeprefix("refs/heads/").removeprefix("refs/remotes/").removeprefix("refs/tags/")
        what = " ".join(part for part in (root, shown, self.path) if part)
        self.title = tr("Git log: {what}").format(what=what) if what else tr("Git log")

    def mounted(self) -> None:
        super().mounted()
        from navigator_plugin_git.settings import settings

        self.commits.filter_line = self.filter
        self.filter.rows = self.commits
        self.commits.show_graph = settings().show_graph
        effect(self, LogWindow._follow_cursor)
        effect(self, LogWindow._follow_filter)
        self.reload()

    # -- reading ------------------------------------------------------------------------

    def reload(self) -> None:
        """The branches and the log read again, the cursor kept on its commit."""
        if self.repo is None:
            return
        from navigator_plugin_git.settings import settings

        self._reads += 1
        read, repo, ref, path = self._reads, self.repo, self.ref, self.path
        limit = max(10, settings().log_limit)

        def work() -> tuple[list[Branch], str, list[Commit]]:
            refs = ("--all",) if ref == ALL else (ref,)
            return repo.branches(), repo.head_name(), repo.log(refs, limit, path=path)

        _READER.run(self, work, done=lambda outcome: self._read(read, outcome))

    def _read(self, read: int, outcome: Outcome) -> None:
        if read != self._reads:
            return
        try:
            branches, head, commits = outcome.result()
        except GitError as error:
            self.commits.items = []
            self.details.text = escape_caption(str(error))
            return
        keep = self.commits.selected.commit.sha if self.commits.selected is not None else ""
        if self.branches.root is None or self._head != head or self._branches != branches:
            self._head, self._branches = head, branches
            self.branches.root = build(branches, head or "HEAD")
        self.read_commits = commits
        lanes = graph.rows((commit.sha, commit.parents) for commit in commits)
        self._rows = [LogRow(commit, row) for commit, row in zip(commits, lanes)]
        self._show(keep)

    def _show(self, keep: str = "") -> None:
        text = self.filter.value.strip()
        if text:
            rows = [LogRow(row.commit) for row in self._rows if matches(row.commit, text)]
        else:
            rows = self._rows
        self.commits.items = rows
        at = next((index for index, row in enumerate(rows) if row.commit.sha == keep), 0)
        self.commits.cursor = at
        if not rows:
            self.details.text = tr("No commits") if not text else tr("No commit matches the filter")
            self.files.items = []
            self._details_for = ""

    def _follow_filter(self) -> None:
        """Every keystroke in the filter: the list narrowed again (an effect)."""
        text = self.filter.value
        if text != self._filtered:
            self._filtered = text
            keep = self.commits.selected.commit.sha if self.commits.selected is not None else ""
            self._show(keep)

    def _follow_cursor(self) -> None:
        """The cursor on another commit: its message and files read (an effect)."""
        _ = self.commits.cursor
        _ = self.commits.items
        row = self.commits.selected
        if row is None or self.repo is None or row.commit.sha == self._details_for:
            return
        commit = row.commit
        self._details_for = commit.sha
        repo = self.repo

        def work() -> tuple[str, list[CommitFile]]:
            return repo.message(commit.sha), repo.commit_files(commit)

        _READER.run(self, work, done=lambda outcome: self._detailed(commit, outcome))

    def _detailed(self, commit: Commit, outcome: Outcome) -> None:
        if commit.sha != self._details_for:
            return
        try:
            message, files = outcome.result()
        except GitError as error:
            self.details.text = escape_caption(str(error))
            self.files.items = []
            return
        head = f"{commit.short}  {commit.author} <{commit.email}>  {short_date(commit.time)}"
        self.details.text = escape_caption(f"{head}\n{message}")
        self.files.items = files
        self.files.cursor = 0

    # -- what the user does -------------------------------------------------------------

    def show_ref(self, ref: str) -> None:
        """The history from *ref* (``--all``, ``HEAD``, a full ref name)."""
        self.ref = ref
        self._name()
        self.reload()
        self.commits.focus()

    async def on_chosen(self, event: ChosenEvent) -> bool:
        """Enter: on a branch, its history; on a commit, its files; on a file, its diff."""
        chosen = event.node
        if isinstance(chosen, TreeNode):
            data = chosen.data
            if isinstance(data, Branch):
                self.show_ref(data.ref)
            elif data in (ALL, "HEAD"):
                self.show_ref(data)
            return True
        if isinstance(chosen, LogRow):
            if self.files.items:
                self.files.focus()
            return True
        if isinstance(chosen, CommitFile):
            self.spawn(self.show_diff())
            return True
        return False

    async def on_sort_chosen(self, event: Any) -> bool:
        """Swallow a click on a column title: the log's order is the graph's."""
        return True  # the log's order is the graph's: a title is not a sort

    async def show_diff(self) -> None:
        """The file under the cursor in the details beside its version before the commit."""
        from navigator_plugin_git.git_diff import open_diff

        row = self.commits.selected
        changed = self.files.selected
        if row is None or changed is None or self.repo is None:
            if self.application is not None:
                self.application.bell()
            return
        commit, repo = row.commit, self.repo
        parent = commit.parents[0] if commit.parents else ""
        old_path = changed.old_path or changed.path
        try:
            await open_diff(self.application.shell.desktop,
                            f"{parent[:8] or tr('nothing')}:{old_path}", f"{commit.short}:{changed.path}",
                            lambda: repo.show(parent, old_path) if parent and changed.status != "A" else b"",
                            lambda: repo.show(commit.sha, changed.path) if changed.status != "D" else b"")
        except GitError as error:
            await Dialog(title=tr("Git"), prompt=escape_caption(str(error)), buttons="ok").execute(self.application)

    def _step(self, by: int) -> None:
        """Tab and Shift+Tab: the branches, the commits, the files in turn."""
        order = [self.branches, self.commits, self.files]
        focused = next((index for index, widget in enumerate(order) if widget.focused), 1)
        order[(focused + by) % len(order)].focus()

    # -- kept on a saved desktop --------------------------------------------------------

    def saved_state(self) -> dict[str, Any]:
        """What a saved desktop keeps of the window: the repository's root, the ref and the path
        shown."""
        return {"root": str(self.repo.root) if self.repo else "", "ref": self.ref, "path": self.path}

    @classmethod
    def from_state(cls, repo: Repository, state: dict[str, Any]) -> LogWindow:
        """The window a saved desktop kept, for *repo* (found from ``state["root"]`` on a thread)."""
        return cls(repo, state.get("ref", ""), state.get("path", ""))


__all__ = ["LogWindow", "matches"]
