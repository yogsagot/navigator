"""rclone for Navigator: any of rclone's seventy-odd remotes in a panel.

A plugin (``plugin.toml``'s entry is :class:`RclonePlugin`) for ``rclone://REMOTE/path`` (:mod:`.drive`: one
``rclone rcd`` a connection, spoken to over its remote-control API).  Utilities > Link > *rclone remote* is
Navigator's generic link manager read through a ``LinkForm``: the remote's name is the whole host line, the
remotes ``rclone config`` set up are listed live, and *Configure...* runs ``rclone config`` in a window.
Navigator's own drive until 2026-12-10.
"""

from __future__ import annotations

import shlex
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The module that speaks ``rclone://``.
DRIVE = "navigator_plugin_rclone.drive"


def live() -> list[tuple[str, Any]]:
    """The link manager's live list: every remote ``rclone config`` has, with its kind."""
    from navigator.lib.drives.profiles import Entry

    from navigator_plugin_rclone import drive

    found = drive.list_remotes()
    width = max((len(each.name) for each in found), default=0)
    return [(f"{each.name.ljust(width)}  {each.kind}".rstrip(), Entry(each.name, "rclone", each.name))
            for each in found]


def configure(shell: Any) -> Any:
    """*Configure...*: ``rclone config``, rclone's own interactive setup, in a command window that stays to
    show how it went.  Returns the window."""
    from navigator_plugin_rclone import drive

    return shell.run_in_window(shlex.join(drive.configure_command()), closes=False, title="rclone config")


def password(who: str, wrong: bool) -> str:
    """The question when a connection needs its password: rclone's is its encrypted configuration's."""
    return (tr("Wrong password for rclone's configuration. Try again:") if wrong
            else tr("Password for rclone's configuration:"))


def form():
    """How the link manager and the connect box read an rclone link: a remote's name, no user or port."""
    from navigator.lib.drives.sessions import LinkForm

    # Letters free in the manager: ~N~ame, ~S~aved, ~D~irectory, Ne~w~, Sav~e~, Dele~t~e, ~C~onnect.
    return LinkForm(
        whole_host=True, hidden=("user", "port"),
        labels={"host": tr("Re~m~ote")}, box_labels={"host": tr("~R~emote")},
        tooltips={"host": tr("A remote's name, as rclone config set it up"),
                  "directory": tr("Empty: the remote's root")},
        title=tr("rclone remote"), edit_title=tr("Edit rclone remote link"),
        live_heading=tr("Configured"), live_empty=tr("rclone has no remotes: Configure... sets one up"),
        missing_host=tr("Type a remote's name, or choose one below"),
        button=(tr("Confi~g~ure..."), tr("Set up, change or remove remotes with rclone config, in a window")),
        pressed=configure, password=password)


def register_schemes(register) -> None:
    """``rclone://`` through *register* -- ``Host.register_scheme``, or ``sessions.register_scheme`` in the
    tests."""
    register("rclone", DRIVE, sign="RCLONE", name="rclone remote", hint="rclone", as_written=True,
             caption=tr("~r~clone remote..."), manager=True, live=live, form=form())


class RclonePlugin(Plugin):
    """What ``plugin.toml``'s entry names: the scheme, with its live link manager and *Configure...*."""

    def register(self) -> None:
        register_schemes(self.host.register_scheme)
