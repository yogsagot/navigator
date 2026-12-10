"""``[plugin_encryption]`` in ``navigator.ini``: Encrypt's last choices, and the age identities Decrypt uses.

Navigator's ``[encryption]`` until encryption became this plugin (2026-12-10); a passphrase is never kept here."""

from __future__ import annotations

from typing import ClassVar, cast

from navigator.settings import SETTINGS, Section, Setting


class EncryptionData(Section):
    """File > Encoding > Encryption's last choices, and the age identities Decrypt uses.
    Not DN's: a departure, asked for -- DOS Navigator encrypted nothing."""

    name = "plugin_encryption"
    title = "Encryption"

    TOOLS: ClassVar[tuple[str, ...]] = ("gpg", "age")
    METHODS: ClassVar[tuple[str, ...]] = ("passphrase", "recipients")

    tool: str = Setting("gpg", choices=TOOLS, doc="The program Encrypt runs")
    method: str = Setting("passphrase", choices=METHODS, doc="Encrypt to a passphrase, or to recipients' keys")
    armor: bool = Setting(False, doc="Encrypted files are ASCII text (gpg: .asc)")
    delete_originals: bool = Setting(False, doc="Encrypt removes each file once its encrypted copy is written")
    recipients: str = Setting("", doc="The last recipients: gpg key IDs, or age keys or files of them, by spaces")
    age_identities: str = Setting(
        "", doc="age identity files Decrypt tries, by spaces; empty: $XDG_CONFIG_HOME/age/keys.txt if it is there")


def settings() -> EncryptionData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_encryption``."""
    return cast(EncryptionData, getattr(SETTINGS, EncryptionData.name))
