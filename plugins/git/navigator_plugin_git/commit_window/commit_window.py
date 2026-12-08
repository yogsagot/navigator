"""The handlers behind ``commit_window.nml``.

The work tree's state is read on a thread (one ``Background`` worker) when
the window opens, on Ctrl+R and after every change it makes; the plugin also
re-reads it when Navigator saves a file or ends an operation
(``GitPlugin``'s hooks).  Staging, rolling back and committing run on a thread
too, git's refusal said in a box in its own words.

**The message** is the *Message* line, or the whole text written in
Navigator's editor (*Message...*): a file ``NAVIGATOR_COMMITMSG`` in the git
directory, read back when it is saved.  The line shows the whole message's
first line.  *Amend* fills an empty message with the last commit's.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n
from navkit.reactive import effect
from navml.background import Background, Outcome
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import ChosenEvent
from navml.widgets.window import Window

from navigator_plugin_git.file_list import Heading
from navigator_plugin_git.repo import GitError, Repository, Status

_READER = Background("nav-git-commit", workers=1)
#: The order the groups are listed in, PyCharm's.
GROUPS = ("conflict", "staged", "changes", "untracked")
#: The file the whole message is written in, in the git directory.
MESSAGE_FILE = "NAVIGATOR_COMMITMSG"


class CommitWindow(Window):
    """The changes in *repo*'s work tree, to stage and commit."""

    def __init__(self, repo: Repository | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.repo = repo
        self.work_tree = Status()
        #: The whole message, when it was written in the editor; the line shows its first line.
        self.full_message = ""
        self._reads = 0
        self._amended = False
        #: The file *Message...* wrote the whole message in, while the editor has it.
        self._message_path: Path | None = None
        if repo is not None:
            self.title = tr("Git commit: {name}").format(name=repo.root.name)

    def mounted(self) -> None:
        super().mounted()
        effect(self, CommitWindow._follow_amend)
        effect(self, CommitWindow._follow_buttons)
        self._add_message_sources()
        self.reload()

    def _add_message_sources(self) -> None:
        """Other plugins' ways to write the message (:mod:`navigator_plugin_git.api`), after *Message...*."""
        from navigator_plugin_git.api import MESSAGE_SOURCES
        from navigator_plugin_git.commands import GitEditMessage, GitSuggestMessage

        for source in reversed(list(MESSAGE_SOURCES.values())):
            if self.git_menu.item_for(GitSuggestMessage(source.key)) is None:
                self.git_menu.add_item(source.caption, GitSuggestMessage(source.key), after=GitEditMessage)

    async def on_git_suggest_message(self, event: Any) -> bool:
        """A message source chosen: what it writes becomes the message."""
        self.spawn(self.suggest_message(event.key))
        return True

    async def suggest_message(self, key: str) -> None:
        """The message source *key* asked for a message, which becomes the message; nothing when its plugin has
        gone or it answers none."""
        from navigator_plugin_git.api import MESSAGE_SOURCES

        source = MESSAGE_SOURCES.get(key)
        if source is None:
            return  # its plugin has gone
        text = await source.suggest(self)
        if text and text.strip() and self.parent is not None:
            self.set_message(text)

    # -- reading ------------------------------------------------------------------------

    def reload(self) -> None:
        """Read the repository's status again on a thread; nothing without a repository."""
        if self.repo is None:
            return
        self._reads += 1
        read, repo = self._reads, self.repo
        _READER.run(self, repo.status, done=lambda outcome: self._read(read, outcome))

    def _read(self, read: int, outcome: Outcome) -> None:
        if read != self._reads:
            return
        try:
            state = outcome.result()
        except GitError as error:
            self.status.text = escape_caption(str(error))
            return
        keep = self.changes.current_file
        self.work_tree = state
        rows: list[Any] = []
        for group in GROUPS:
            members = state.of(group)
            if members:
                rows.append(Heading(group, len(members)))
                rows += members
        self.changes.items = rows
        at = next((index for index, row in enumerate(rows)
                   if keep is not None and not isinstance(row, Heading)
                   and (row.path, row.group) == (keep.path, keep.group)), None)
        if at is None:
            at = next((index for index, row in enumerate(rows) if not isinstance(row, Heading)), 0)
        self.changes.cursor = at
        self._say_state()

    def _say_state(self) -> None:
        state = self.work_tree
        branch = state.branch if not state.detached else tr("detached HEAD")
        staged = len(state.of("staged"))
        waiting = len(state.changes) - staged
        if not state.changes:
            self.status.text = tr("{branch}: nothing to commit").format(branch=escape_caption(branch))
        else:
            self.status.text = escape_caption(tr_n("{branch}: {n} staged", "{branch}: {n} staged", staged,
                                                   branch=branch)
                                              + ", " + tr_n("{n} not staged", "{n} not staged", waiting))

    def _follow_buttons(self) -> None:
        """*Commit* greyed until something is staged (or *Amend* is ticked) and there is a message (an effect)."""
        _ = self.changes.items
        amend = bool(self.amend.value & 1)
        has_message = bool(self.message.value.strip() or self.full_message.strip())
        self.commit_button.disabled = not ((self.work_tree.of("staged") or amend) and has_message)

    def _follow_amend(self) -> None:
        """*Amend* ticked with no message written: the last commit's message, to change (an effect)."""
        amend = bool(self.amend.value & 1)
        if amend == self._amended:
            return
        self._amended = amend
        if amend and not self.message.value.strip() and self.repo is not None:
            repo = self.repo
            _READER.run(self, lambda: repo.message("HEAD"), done=self._amend_message)

    def _amend_message(self, outcome: Outcome) -> None:
        try:
            text = outcome.result()
        except GitError:
            return
        self._set_message(text)

    def set_message(self, text: str) -> None:
        """*text* as the message: its first line on the line, the whole kept for *Message...* and *Commit*."""
        lines = text.strip("\n").split("\n")
        self.full_message = text if len(lines) > 1 else ""
        self.message.value = lines[0] if lines else ""

    #: The name it had before other plugins were given it.
    _set_message = set_message

    def message_text(self) -> str:
        """What is committed: the whole message, its first line as the line has it."""
        line = self.message.value.strip()
        if not self.full_message:
            return line
        rest = self.full_message.split("\n", 1)[1] if "\n" in self.full_message else ""
        return f"{line}\n{rest}" if rest else line

    # -- what the user does -------------------------------------------------------------

    async def _git(self, work: Any) -> bool:
        """*work* (blocking) on a thread; git's refusal in a box.  Whether it went."""
        try:
            await asyncio.to_thread(work)
            return True
        except GitError as error:
            await Dialog(title=tr("Git"), prompt=escape_caption(str(error)), buttons="ok").execute(self.application)
            return False
        finally:
            self.reload()

    async def toggle_stage(self) -> None:
        """Stage the selected file, or every file under the selected heading; unstage it where it is
        staged."""
        row = self.changes.selected
        if row is None or self.repo is None:
            return
        repo = self.repo
        paths = [change.path for change in self.work_tree.of(row.group)] if isinstance(row, Heading) else [row.path]
        # A conflict is staged to mark it resolved; anything staged is unstaged.
        staging = row.group != "staged"
        await self._git(lambda: repo.stage(paths) if staging else repo.unstage(paths))

    async def stage_all(self, staging: bool) -> None:
        """Stage every change not staged yet, or (*staging* false) unstage everything staged."""
        if self.repo is None:
            return
        repo = self.repo
        if staging:
            paths = sorted({change.path for change in self.work_tree.changes if change.group != "staged"})
            await self._git(lambda: repo.stage(paths))
        else:
            paths = sorted({change.path for change in self.work_tree.of("staged")})
            await self._git(lambda: repo.unstage(paths))

    async def show_diff(self) -> None:
        """Open the file under the cursor side by side with its other version: HEAD's against the
        index's when staged, the index's against the work tree's otherwise, nothing against an
        untracked file."""
        from navigator_plugin_git.git_diff import open_diff

        change = self.changes.current_file
        if change is None or self.repo is None:
            if self.application is not None:
                self.application.bell()
            return
        repo, path = self.repo, change.path
        old = change.old_path or path
        if change.group == "staged":
            titles = (f"HEAD:{old}", tr("index:{path}").format(path=path))
            left, right = (lambda: repo.show("HEAD", old)), (lambda: repo.show(":", path))
        elif change.group == "untracked":
            titles = (tr("nothing"), path)
            left, right = (lambda: b""), (lambda: (repo.root / path).read_bytes())
        else:
            titles = (tr("index:{path}").format(path=old), path)
            left = (lambda: repo.show(":", old))
            right = (lambda: (repo.root / path).read_bytes() if (repo.root / path).is_file() else b"")
        try:
            await open_diff(self.application.shell.desktop, titles[0], titles[1], left, right)
        except (GitError, OSError) as error:
            await Dialog(title=tr("Git"), prompt=escape_caption(str(error)), buttons="ok").execute(self.application)

    async def edit_file(self) -> None:
        """Open the file under the cursor in the editor; a bell for a deleted one."""
        from navigator.lib.config.file_history import open_editor

        change = self.changes.current_file
        if change is None or self.repo is None or change.status == "D":
            if self.application is not None:
                self.application.bell()
            return
        await open_editor(self.application.shell.desktop, self.repo.root / change.path)

    async def rollback(self) -> None:
        """The tagged changes -- or the one under the cursor -- as HEAD has them, once asked."""
        if self.repo is None:
            return
        row = self.changes.selected
        if isinstance(row, Heading):
            chosen = [change for change in self.work_tree.of(row.group)]
        elif row is not None:
            chosen = [row]
        else:
            chosen = []
        chosen = [change for change in chosen if change.group in ("staged", "changes")]
        if not chosen:
            if self.application is not None:
                self.application.bell()
            return
        names = ", ".join(change.path for change in chosen[:3]) + (" …" if len(chosen) > 3 else "")
        prompt = tr_n("Undo the changes to {names}? They are lost.",
                      "Undo the changes to {n} files ({names})? They are lost.", len(chosen), names=names)
        if await Dialog(title=tr("Rollback"), prompt=escape_caption(prompt),
                        buttons="yes-no").execute(self.application) is not True:
            return
        repo = self.repo
        await self._git(lambda: repo.rollback(chosen))

    async def edit_message(self) -> None:
        """The whole message in Navigator's editor; read back when the editor saves it."""
        from navigator.lib.config.file_history import open_editor

        if self.repo is None:
            return
        path = self.repo.git_dir / MESSAGE_FILE
        await asyncio.to_thread(path.write_text, self.message_text() + "\n", "utf-8")
        self._message_path = path
        await open_editor(self.application.shell.desktop, path)

    def heard_saved(self, path: Path) -> None:
        """A file was saved (``file.saved``): the message file read back; anything else, a re-read."""
        if self._message_path is not None and Path(path) == self._message_path:
            try:
                self._set_message(self._message_path.read_text("utf-8"))
            except OSError:
                pass
            return
        self.reload()

    async def commit(self) -> None:
        """Commit what is staged with the message (amending when the box is checked), clear the
        message and read the status again; a git error is shown in a box."""
        if self.repo is None or self.commit_button.disabled:
            if self.application is not None:
                self.application.bell()
            return
        message, amend, repo = self.message_text(), bool(self.amend.value & 1), self.repo
        try:
            sha = await asyncio.to_thread(repo.commit, message, amend=amend)
        except GitError as error:
            await Dialog(title=tr("Git"), prompt=escape_caption(str(error)), buttons="ok").execute(self.application)
            return
        self.message.value = ""
        self.full_message = ""
        self.amend.value = 0
        self._amended = False
        self.application.shell.toast(tr("Committed {sha}").format(sha=sha[:8]), title=tr("Git"))
        self.reload()

    async def on_chosen(self, event: ChosenEvent) -> bool:
        """Enter on a file: its diff; on a heading, nothing more."""
        if not isinstance(event.node, Heading):
            self.spawn(self.show_diff())
        return True

    async def on_sort_chosen(self, event: Any) -> bool:
        """Swallow a click on a column title: the list has no other order."""
        return True

    # -- kept on a saved desktop --------------------------------------------------------

    def saved_state(self) -> dict[str, Any]:
        """What a saved desktop keeps of the window: the repository's root."""
        return {"root": str(self.repo.root) if self.repo else ""}


__all__ = ["CommitWindow", "GROUPS", "MESSAGE_FILE"]
