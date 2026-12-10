"""File > Encoding > Encryption's two commands.  Their names are what Navigator's were before encryption
became this plugin, so a ``keybindings.ini`` that bound them still reads."""

from __future__ import annotations

from navkit.commands import Command


class EncryptFiles(Command):
    """File > Encoding > Encryption > Encrypt: the tagged files -- a tagged directory's to
    the bottom -- encrypted by gpg or age, each beside itself (:mod:`.encrypt`).

    **A departure**, asked for: DOS Navigator encrypted nothing, so there is
    no ``cm*`` to name it after.  Not bound: the key is the user's to give.
    """

    title = "Encrypt"


class DecryptFiles(Command):
    """File > Encoding > Encryption > Decrypt: the tagged encrypted files -- or the one at
    the cursor -- decrypted beside themselves, the passphrase asked only when
    one is wanted.

    **A departure**, asked for, as :class:`EncryptFiles` is.  Not bound.
    """

    title = "Decrypt"


__all__ = ["DecryptFiles", "EncryptFiles"]
