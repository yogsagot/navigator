"""The music plugin's commands, run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from navkit.commands import Command


class EditTags(Command):
    """*Edit tags...*: the selected songs' tags in a box."""

    title = "Edit music tags"


class RenameByTags(Command):
    """*Rename by tags...*: Alt+A's box with the songs' tags as ``[F:name]`` fields."""

    title = "Rename songs by tags"
