"""IRC for Navigator: a client in mIRC's manner.

A plugin (``plugin.toml``'s entry is :class:`IrcPlugin`).  What it is made of,
from the wire up:

- :mod:`.protocol` -- the IRC line (IRCv3 tags, CTCP, casemapping, ``005``);
- :mod:`.formatting` -- mIRC's bold and colour codes as styled runs, URLs as links;
- :mod:`.commands` -- what is typed (``/join``, ``/me``...) as actions;
- :mod:`.networks` -- the networks kept in ``networks.toml``, their passwords in the keyring;
- :mod:`.session` -- one network's connection on the loop: logging in (CAP, SASL, NickServ),
  keeping up (PING, pacing, connecting again), and what is said, as events.

The window and DCC follow; until then the plugin adds nothing to Navigator.
"""

from __future__ import annotations

from navigator.plugin import Plugin


class IrcPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""


__all__ = ["IrcPlugin"]
