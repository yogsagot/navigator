"""Encryption for Navigator: files encrypted and decrypted with GnuPG or age, each beside itself.

A plugin (``plugin.toml``'s entry is :class:`EncryptionPlugin`): File > Encoding > *Encryption*
-- *Encrypt...* and *Decrypt* -- over the tagged files, a tagged directory's to the bottom, on
whatever drive they are, streamed through ``gpg`` or ``age`` on a thread (:mod:`.encrypt`); the
box (:mod:`.encrypt_dialog`), the run (:mod:`.operations`, through the file manager's own
progress box, questions, *As root* and plugin hooks), and Options > Settings > *Encryption*
for the age identity files.  Navigator's own until 2026-12-10: its submenu keeps its place,
after *Checksums*, and its commands their names.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_encryption.commands import DecryptFiles, EncryptFiles
from navigator_plugin_encryption.settings import EncryptionData


def _panel(app: Any) -> tuple[Any, Any]:
    """The active file manager and its active panel, or Nones."""
    manager = getattr(app.shell, "active_manager", None)
    return manager, getattr(manager, "active_panel", None)


def refusal(app: Any, command: Any) -> str:
    """Why Encrypt or Decrypt is greyed: no program, nothing tagged, nothing encrypted to decrypt."""
    from navigator_plugin_encryption import encrypt

    manager, panel = _panel(app)
    if manager is None or panel is None:
        return tr("No file manager is open")
    if not encrypt.available():
        return tr("Neither gpg nor age is installed")
    chosen = manager.selection(panel)
    if not chosen:
        return tr("No files are tagged, and the cursor is on none")
    if isinstance(command, DecryptFiles) and not any(entry.is_dir or encrypt.suffix_tool(entry.name)
                                                     for entry in chosen):
        return tr("No encrypted file is tagged or at the cursor")
    return ""


async def encrypt_files(app: Any, command: EncryptFiles) -> None:
    from navigator_plugin_encryption import operations

    manager, panel = _panel(app)
    if manager is not None and panel is not None:
        manager.spawn(operations.encrypt_files(manager, panel))


async def decrypt_files(app: Any, command: DecryptFiles) -> None:
    from navigator_plugin_encryption import operations

    manager, panel = _panel(app)
    if manager is not None and panel is not None:
        manager.spawn(operations.decrypt_files(manager, panel))


class EncryptionPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the two commands, the settings section and page, the submenu."""

    sections = (EncryptionData,)

    def register(self) -> None:
        from navigator_plugin_encryption.settings_page import EncryptionSettingsPage

        host = self.host
        host.register_command(EncryptFiles, encrypt_files, refusal=refusal)
        host.register_command(DecryptFiles, decrypt_files, refusal=refusal)
        host.register_settings_page("settings", EncryptionSettingsPage, EncryptionData.name)

    async def start(self, app: Any) -> None:
        host = self.host
        topic = f"{host.help_prefix}/README.md"
        # Where it was when it was Navigator's: File > Encoding, after Checksums.
        menu = host.add_menu_submenu(app.shell.menu.file_encoding, tr("Encr~y~ption"),
                                     after=app.shell.menu.file_checksums)
        for caption, command, tip in (
                (tr("~E~ncrypt..."), EncryptFiles, tr("Encrypt the tagged files with gpg or age, each beside itself")),
                (tr("~D~ecrypt"), DecryptFiles, tr("Decrypt the tagged gpg or age files, each beside itself"))):
            item = host.add_menu_item(menu, caption, command)
            item.help_topic, item.tooltip = topic, tip
