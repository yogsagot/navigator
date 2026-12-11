"""What the Networks box does: a list edited in memory, given back on OK with the passwords changed."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navkit.reactive import effect
from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_irc.networks import Changes, Edited, Network


class NetworksDialog(Dialog):
    """*networks* with their *passwords* (``{network: {kind: value}}``), read beforehand on a thread."""

    def __init__(self, networks: list[Network] | None = None, *,
                 passwords: dict[str, dict[str, str]] | None = None, keyring: bool = True, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.networks = list(networks or [])
        self.passwords = {name: dict(kinds) for name, kinds in (passwords or {}).items()}
        self.keyring = keyring
        self.removed: list[str] = []
        self._list()

    def mounted(self) -> None:
        super().mounted()
        effect(self, NetworksDialog._follow_cursor)

    def _list(self, cursor: int | None = None) -> None:
        self.names.items = [network.name for network in self.networks]
        if cursor is not None:
            self.names.cursor = cursor

    def current(self) -> Network | None:
        index = self.names.cursor
        return self.networks[index] if 0 <= index < len(self.networks) else None

    def _follow_cursor(self) -> None:
        _ = self.names.cursor, self.names.items
        network = self.current()
        if network is None:
            self.summary.text = tr("None kept yet: Add... sets one up")
            return
        server = str(network.servers[0]) if network.servers else tr("no server")
        joins = ", ".join(network.autojoin) or tr("no channel")
        self.summary.text = f"{server} -- {network.nick or tr('the default nick')} -- {joins}"

    async def _edit(self, network: Network | None) -> None:
        from navigator_plugin_irc.network_dialog import NetworkDialog

        app = self.application
        if app is None:
            return
        old = network.name if network is not None else ""
        taken = tuple(each.name for each in self.networks if each.name != old)
        box = NetworkDialog(network, passwords=self.passwords.get(old, {}), keyring=self.keyring, taken=taken)
        box.title = tr("Network") if network is not None else tr("New network")
        edited = await box.execute(app)
        if not isinstance(edited, Edited):
            return
        new = edited.network
        if network is None:
            self.networks.append(new)
            index = len(self.networks) - 1
        else:
            index = self.networks.index(network)
            self.networks[index] = new
            if old != new.name:
                self.passwords.pop(old, None)
                self.removed.append(old)
        self.passwords[new.name] = edited.passwords
        if new.name in self.removed:
            self.removed.remove(new.name)
        self._list(index)

    async def add_network(self) -> None:
        await self._edit(None)

    async def edit_network(self) -> None:
        network = self.current()
        if network is not None:
            await self._edit(network)

    def remove_network(self) -> None:
        network = self.current()
        if network is None:
            return
        index = self.networks.index(network)
        del self.networks[index]
        self.passwords.pop(network.name, None)
        self.removed.append(network.name)
        self._list(max(0, index - 1))

    async def choose_in(self) -> None:
        await self.edit_network()

    def accept(self) -> Changes:
        return Changes(list(self.networks), self.passwords, list(self.removed))
