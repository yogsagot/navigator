"""The tags plugin's commands, run from outside any widget (``host.register_command``):
Utilities > Tags, a panel's right-click menu and the command palette."""

from __future__ import annotations

from navkit.commands import Command


class TagFiles(Command):
    """*Tag...*: change the tags of the selected files."""

    title = "Tag files"


class FindByTag(Command):
    """*Find by tag...*: the files under the panel's directory holding a tag, as a listing."""

    title = "Find by tag"
