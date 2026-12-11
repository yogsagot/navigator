"""What OK means in the Network box: the network as edited, and its passwords."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_irc.networks import KINDS, SASL, Edited, Network, Server

#: The SASL choice's captions, in :data:`~navigator_plugin_irc.networks.SASL`'s order.
SASL_CAPTIONS = ("none", "PLAIN", "EXTERNAL")


def _words(text: str, separator: str = ",") -> list[str]:
    return [part.strip() for part in text.split(separator) if part.strip()]


class NetworkDialog(Dialog):
    """*network* (a new one when None) to edit, with its *passwords*; *keyring* whether they can be kept."""

    def __init__(self, network: Network | None = None, *, passwords: dict[str, str] | None = None,
                 keyring: bool = True, taken: tuple[str, ...] = (), **kwargs: Any) -> None:
        super().__init__(**kwargs)
        network = network or Network("")
        self.original = network
        self.taken = taken
        self.network_name.value = network.name
        self.servers.value = ", ".join(str(server) for server in network.servers)
        self.nick.value = network.nick
        self.alternates.value = ", ".join(network.alternates)
        self.user.value = network.user
        self.realname.value = network.realname
        self.sasl.choices = list(SASL_CAPTIONS)
        self.sasl.value = SASL_CAPTIONS[SASL.index(network.sasl) if network.sasl in SASL else 0]
        self.account.value = network.account
        self.certificate.value = network.certificate
        passwords = passwords or {}
        for kind in KINDS:
            line = getattr(self, f"{kind}_password")
            line.entry.password = True
            line.value = passwords.get(kind, "")
        self.autojoin.value = ", ".join(network.autojoin)
        self.connect_commands.value = "; ".join(network.commands)
        self.switches.value = (1 if network.nickserv else 0) | (2 if network.auto_connect else 0)
        self.keyring_note.text = (tr("Passwords are kept in the desktop's keyring") if keyring else
                                  tr("No keyring: passwords are asked for each time"))

    def problem(self) -> str:
        """Why OK can not be taken, or ``""``."""
        name = self.network_name.value.strip()
        if not name:
            return tr("The name is empty")
        if name in self.taken:
            return tr("There is a network by that name already")
        if not _words(self.servers.value):
            return tr("No server is set")
        return ""

    def valid(self) -> bool:
        problem = self.problem()
        if not problem:
            return True
        if self.application is not None:
            self.spawn(Dialog(title=tr("Error"), prompt=problem, buttons="ok").execute(self.application))
        return False

    def accept(self) -> Edited:
        switches = int(self.switches.value)
        sasl = SASL[SASL_CAPTIONS.index(self.sasl.value)] if self.sasl.value in SASL_CAPTIONS else ""
        network = Network(
            self.network_name.value.strip(), [Server.parse(text) for text in _words(self.servers.value)],
            nick=self.nick.value.strip(), alternates=_words(self.alternates.value), user=self.user.value.strip(),
            realname=self.realname.value.strip(), sasl=sasl, account=self.account.value.strip(),
            certificate=self.certificate.value.strip(), nickserv=bool(switches & 1),
            autojoin=_words(self.autojoin.value), commands=_words(self.connect_commands.value, ";"),
            auto_connect=bool(switches & 2))
        passwords = {kind: getattr(self, f"{kind}_password").value for kind in KINDS}
        return Edited(network, passwords)
