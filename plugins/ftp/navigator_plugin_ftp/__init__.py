"""FTP for Navigator: an FTP or FTPS server's files in a panel.

A plugin (``plugin.toml``'s entry is :class:`FtpPlugin`) for ``ftp://`` and
``ftps://`` (:mod:`.drive`, the standard library's ``ftplib``).  Utilities >
Link > *FTP* is Navigator's generic link manager read through a ``LinkForm``:
*Encrypt with TLS* chooses ``ftps`` or plain ``ftp``, unticked to start.
Navigator's own drive until 2026-12-10.
"""

from __future__ import annotations

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The module that speaks both schemes.
DRIVE = "navigator_plugin_ftp.drive"
#: The scheme under TLS (the link entry's) and the plain one.
SECURE, PLAIN = "ftps", "ftp"


def form():
    """How the link manager and the connect box read an FTP link: the TLS box, unticked to start."""
    from navigator.lib.drives.sessions import LinkForm

    return LinkForm(plain=PLAIN, plain_first=True, tls=tr("Encr~y~pt with TLS (FTPS)"),
                    box_tls=tr("~E~ncrypt with TLS (FTPS)"),
                    title=tr("FTP link"), edit_title=tr("Edit FTP link"))


def register_schemes(register) -> None:
    """Both schemes through *register* -- ``Host.register_scheme``, or ``sessions.register_scheme`` in the
    tests: plain FTP first, so the TLS box's other scheme is spoken when the link entry names it."""
    register(PLAIN, DRIVE, sign="FTP", name="FTP")
    register(SECURE, DRIVE, sign="FTPS", name="FTPS (FTP over TLS)", caption=tr("~F~TP..."), manager=True,
             form=form())


class FtpPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the two schemes, with FTP's link manager."""

    def register(self) -> None:
        register_schemes(self.host.register_scheme)
