"""The snapshots plugin's commands, run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from navkit.commands import Command


class PreviousVersions(Command):
    """Disk > Previous versions: the directory as a snapshot kept it."""

    title = "Previous versions"


class CompareWithSnapshot(Command):
    """Disk > Compare with snapshot: the directory beside a snapshot's copy, what differs listed."""

    title = "Compare with snapshot"


class FileVersions(Command):
    """Versions of this file: every snapshot's copy of the file under the cursor, as a listing."""

    title = "Versions of this file"
