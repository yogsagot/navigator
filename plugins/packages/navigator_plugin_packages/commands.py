"""The packages plugin's commands, run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from navkit.commands import Command


class PackageOfFile(Command):
    """*Package of this file*: which installed package put the file under the cursor there, and its files."""

    title = "Package of this file"


class GoToFileOnDisk(Command):
    """In ``pkg://``: the panel to the file under the cursor where it is on the disk."""

    title = "Go to file on disk"
