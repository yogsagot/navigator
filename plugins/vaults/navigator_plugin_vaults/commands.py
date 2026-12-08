"""The vaults plugin's commands, run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from navkit.commands import Command


class OpenVault(Command):
    """*Open vault...*: the vault at the cursor (or the panel's directory) asked its password and opened."""

    title = "Open vault"


class LockVault(Command):
    """*Lock vault*: the vault the panel is in (else one chosen) closed."""

    title = "Lock vault"


class LockAllVaults(Command):
    """*Lock all*: every vault this plugin opened closed."""

    title = "Lock all vaults"
