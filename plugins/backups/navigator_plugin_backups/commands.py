"""The backups plugin's command: run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command


@dataclass(frozen=True, slots=True)
class OpenRepository(Command):
    """A panel's right-click *Open as backup repository*: the panel taken to *path*'s snapshots."""

    kind: str = ""
    path: str = ""
