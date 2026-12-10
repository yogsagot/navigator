"""SMB for Navigator: a Windows or Samba share's files in a panel.

A plugin (``plugin.toml``'s entry is :class:`SmbPlugin`) for ``smb://host/share/path`` (:mod:`.drive`, through
smbprotocol's ``smbclient``; the shares of a server listed by :mod:`.dcerpc`).  Utilities > Link > *SMB* is
Navigator's generic link manager read through a ``LinkForm``: the directory's first name is the share.
Navigator's own drive until 2026-12-10, then an extra (``navigator-fm[smb]``).
"""

from __future__ import annotations

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The module that speaks ``smb://``.
DRIVE = "navigator_plugin_smb.drive"


def form():
    """How the link manager and the connect box read an SMB link: the share is the directory's first name."""
    from navigator.lib.drives.sessions import LinkForm

    return LinkForm(rooted=True, labels={"directory": tr("Sh~a~re/dir")}, box_labels={"directory": tr("~S~hare/dir")},
                    title=tr("SMB link (Windows share)"), edit_title=tr("Edit SMB link (Windows share)"))


def register_schemes(register) -> None:
    """``smb://`` through *register* -- ``Host.register_scheme``, or ``sessions.register_scheme`` in the tests."""
    register("smb", DRIVE, sign="SMB", name="SMB (Windows share)", hint="smbprotocol",
             caption=tr("S~M~B (Windows share)..."), manager=True, form=form())


class SmbPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the scheme, with SMB's link manager."""

    def register(self) -> None:
        register_schemes(self.host.register_scheme)
