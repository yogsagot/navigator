"""What OK means in the Connect box: the network chosen, or one made of the server typed in."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_irc.networks import Network, Server


class ConnectDialog(Dialog):
    """*networks* to choose from; a server typed in wins over the choice."""

    def __init__(self, networks: list[Network] | None = None, *, nick: str = "", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.networks = list(networks or [])
        names = [network.name for network in self.networks]
        self.network.choices = names or [tr("(none kept)")]
        self.network.value = self.network.choices[0]
        self.nick.value = nick

    def accept(self) -> Any:
        """The :class:`Network` to connect to, or None when nothing was chosen or typed."""
        typed = self.server.value.strip()
        if typed:
            server = Server.parse(typed)
            return Network(server.host, [server], nick=self.nick.value.strip())
        return next((network for network in self.networks if network.name == self.network.value), None)
