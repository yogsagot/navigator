"""HTTP directories for Navigator: a web server's file listings as a panel.

A plugin (``plugin.toml``'s entry is :class:`HttpIndexPlugin`) that speaks
``http://`` and ``https://`` as a read-only drive (:mod:`.drive`): the
directory listings Apache, nginx, lighttpd, Caddy and ``python -m
http.server`` make of a directory -- a distribution's mirror, a build
server's artefacts -- read as a panel's files, viewed with F3 and copied out
with F5.  ``nav https://mirror.example.org/pub/`` opens one at the start;
Utilities > Link > *HTTP directory...* and the Alt+F1 box's *Link* ask for
the address.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The module that speaks both schemes (``sessions.SCHEMES``).
DRIVE = "navigator_plugin_httpindex.drive"


async def connect(shell: Any, panel: Any) -> bool:
    """*HTTP directory...*: the address asked for, and the panel taken there."""
    from navigator.lib.drives.location import Location
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog
    from navml.widgets.dialog.dialog import Dialog

    app = shell.application
    text = await EditLineDialog("https://", history="plugin_httpindex_url", title=tr("HTTP directory"),
                                caption=tr("~A~ddress")).execute(app)
    if not text or not text.strip() or text.strip() in ("http://", "https://"):
        return False
    text = text.strip()
    if "://" not in text:
        text = "https://" + text
    target = Location.parse(text)
    if target.site.scheme not in ("http", "https") or not target.site.host:
        await Dialog(title=tr("HTTP directory"), prompt=tr("Not an http:// or https:// address"),
                     buttons="ok").execute(app)
        return False
    return await shell.go_remote(panel, target)


class HttpIndexPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the two schemes, one menu entry."""

    def register(self) -> None:
        self.host.register_scheme("http", DRIVE, sign="HTTP", name=tr("HTTP directory listing"),
                                  caption=tr("~H~TTP directory..."), connect=connect)
        self.host.register_scheme("https", DRIVE, sign="HTTPS", name=tr("HTTPS directory listing"))
