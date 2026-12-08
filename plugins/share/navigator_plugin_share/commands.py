"""The share plugin's commands."""

from __future__ import annotations

from navkit.commands import Command


class ShareFiles(Command):
    """*Web share...*: the selected files offered on the local network."""

    title = "Share files on the network"


class CopyShareUrl(Command):
    """The share's address to the clipboard."""

    title = "Copy share address"


class StopShare(Command):
    """The share stopped (its window closed)."""

    title = "Stop sharing"
