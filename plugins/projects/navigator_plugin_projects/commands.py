"""File > Projects' commands, and the project window's own.

Not DN's, which had no projects: a departure, asked for.  Navigator's own until 2026-12-10, when they moved here
with the window.
"""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command


class OpenProject(Command):
    """File > Projects > *Open...*: a folder chosen from a tree, opened as a
    project -- its tree and its files in tabs.  Not DN's, which had no projects."""

    title = "Open project"


@dataclass(frozen=True, slots=True)
class OpenRecentProject(Command):
    """File > Projects' recent entries: the project recorded under *key*
    (``projects.key_of``), opened again as it was left."""

    title = "Open recent project"
    key: str = ""


class ProjectList(Command):
    """File > Projects > *List...*: the projects opened before, newest first,
    one of them opened again as it was left."""

    title = "Projects"


class ProjectFocus(Command):
    """Move the keyboard between a project's tree and its text."""

    title = "Project tree"


__all__ = ["OpenProject", "OpenRecentProject", "ProjectFocus", "ProjectList"]
