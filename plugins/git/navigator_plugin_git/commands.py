"""The git plugin's commands.

The three that open something are run from outside any widget
(``host.register_command``): Utilities > Git and their keys.  The rest are
handled by the windows themselves (their markup's ``commands:``).  A
command's ``title`` is what the command palette and the key bar show, and
what Options > Key bindings lists.
"""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command


class ShowGitLog(Command):
    """Utilities > Git > Log: the history of the repository the active panel is in."""

    title = "Git log"


class ShowGitCommit(Command):
    """Utilities > Git > Commit: the work tree's changes, to stage and commit."""

    title = "Git commit"


class ShowGitBranches(Command):
    """Utilities > Git > Branches: check out, create, merge, rename, delete."""

    title = "Git branches"


@dataclass(frozen=True, slots=True)
class ShowFileHistory(Command):
    """A panel's right-click *Git: history of this file*: the Log of *path* alone."""

    path: str = ""


class GitShowAll(Command):
    """The Log: every branch, rather than the one chosen."""

    title = "All branches"


class GitShowDiff(Command):
    """The changed file under the cursor, side by side with its other version."""

    title = "Show diff"


class GitStage(Command):
    """The Commit window: the file under the cursor staged, or unstaged when it is."""

    title = "Stage"


class GitStageAll(Command):
    """The Commit window: every change not staged yet staged."""

    title = "Stage all"


class GitUnstageAll(Command):
    """The Commit window: everything staged unstaged."""

    title = "Unstage all"


class GitRollback(Command):
    """The Commit window: the file under the cursor (or the tagged ones) as HEAD has it."""

    title = "Rollback"


class GitCommitNow(Command):
    """The Commit window: commit what is staged with the message typed."""

    title = "Commit"


class GitEditMessage(Command):
    """The Commit window: the whole message in the editor."""

    title = "Edit message"


class GitEditFile(Command):
    """The Commit window: the file under the cursor in the editor."""

    title = "Edit"


@dataclass(frozen=True, slots=True)
class GitSuggestMessage(Command):
    """The Commit window's *Git* menu: a message source of another plugin's (``api.add_message_source``)
    writing the message."""

    key: str = ""
