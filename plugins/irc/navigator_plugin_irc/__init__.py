"""IRC for Navigator: a client in mIRC's manner.

A plugin (``plugin.toml``'s entry is :class:`IrcPlugin`).  What it is made of,
from the wire up:

- :mod:`.protocol` -- the IRC line (IRCv3 tags, CTCP, casemapping, ``005``);
- :mod:`.formatting` -- mIRC's bold and colour codes as styled runs, URLs as links;
- :mod:`.commands` -- what is typed (``/join``, ``/me``...) as actions.

The connection, the window and DCC follow; until then the plugin adds nothing
to Navigator.
"""

from __future__ import annotations

from navigator.plugin import Plugin


class IrcPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""


__all__ = ["IrcPlugin"]
