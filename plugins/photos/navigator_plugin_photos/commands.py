"""The photos plugin's commands, run from outside any widget (``host.register_command``):
Utilities > Photos, a panel's right-click menu and the command palette."""

from __future__ import annotations

from navkit.commands import Command


class RenameByDateTaken(Command):
    """*Rename by date taken...*: Alt+A's box, each picture's date taken as its time."""

    title = "Rename pictures by date taken"


class TransformPictures(Command):
    """*Transform pictures...*: turn upright, make smaller, strip metadata, convert."""

    title = "Transform pictures"
