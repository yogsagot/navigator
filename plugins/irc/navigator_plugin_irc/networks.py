"""The networks the user keeps: where to connect, as whom, what to join -- and their passwords, apart.

They are kept in ``networks.toml`` in the plugin's data directory
(``$XDG_DATA_HOME/navigator/plugin-data/irc/``), one ``[[network]]`` table
each with its ``[[network.server]]`` tables.  :func:`load` and :func:`save`
touch the disk, so the window calls them on a thread.

A password is never in that file.  Each network has up to three -- the
server's (``PASS``), SASL's and NickServ's -- kept in the desktop's keyring
under Navigator's service (``credentials.KEYRING_SERVICE``) as account
``plugin_irc:<network>:<kind>``, as the api plugin keeps its secrets.  With no
keyring, :func:`password` finds none and the window asks each session.
"""

from __future__ import annotations

import json
import tomllib
from dataclasses import dataclass, field, fields
from pathlib import Path

__all__ = ["Changes", "Edited", "KINDS", "Network", "PREFIX", "SASL", "Server", "account", "load", "password", "put_password", "save"]

#: What every keyring account the plugin keeps starts with.
PREFIX = "plugin_irc"
#: The passwords a network may have: the server's, SASL's, NickServ's.
KINDS = ("server", "sasl", "nickserv")
#: How a network logs in with SASL: not at all, account and password, or a client certificate.
SASL = ("", "plain", "external")
#: The file, in the plugin's data directory.
FILE = "networks.toml"


@dataclass
class Server:
    host: str
    port: int = 6697
    tls: bool = True
    #: Whether a TLS server's certificate is checked (off for a self-signed one, by the user's choice).
    verify: bool = True

    def __str__(self) -> str:
        return f"{self.host}:{'+' if self.tls else ''}{self.port}"

    @classmethod
    def parse(cls, text: str) -> Server:
        """``host`` (TLS on 6697), ``host:6667`` (plain), ``host:+6697`` or ``host:6697`` (TLS: the ports
        everyone uses for it), as mIRC's ``/server`` takes them."""
        text = text.strip()
        host, sep, port = text.rpartition(":")
        if not sep or not port.lstrip("+").isdigit():
            return cls(text)
        tls = port.startswith("+") or port in ("6697", "7000", "7070", "9999")
        return cls(host, int(port.lstrip("+")), tls)


@dataclass
class Network:
    """One network as the user set it up."""

    name: str
    servers: list[Server] = field(default_factory=list)
    nick: str = ""
    #: Tried in turn when the nick is taken; then the nick with ``_`` added.
    alternates: list[str] = field(default_factory=list)
    user: str = ""
    realname: str = ""
    #: ``""``, ``plain`` or ``external`` (:data:`SASL`); ``plain`` logs in as *account*, else as the nick.
    sasl: str = ""
    account: str = ""
    #: A client certificate (PEM, key included) for TLS -- and for SASL EXTERNAL.
    certificate: str = ""
    #: ``PRIVMSG NickServ :IDENTIFY ...`` once connected, when its password is kept.
    nickserv: bool = False
    #: Channels joined once connected: ``#chan`` or ``#chan key``.
    autojoin: list[str] = field(default_factory=list)
    #: What is typed once connected, before joining: ``/mode me +x``, ``/msg HostServ ON``.
    commands: list[str] = field(default_factory=list)
    #: Connected when Navigator starts.
    auto_connect: bool = False

    def login(self) -> str:
        """The account SASL PLAIN and NickServ log in as."""
        return self.account or self.nick


@dataclass
class Edited:
    """What the Network box gives back: the network, and its passwords by kind (``""`` none)."""

    network: Network
    passwords: dict[str, str] = field(default_factory=dict)


@dataclass
class Changes:
    """What the Networks box gives back: the networks as left, each one's passwords by kind, and the names
    removed (their passwords go too)."""

    networks: list[Network]
    passwords: dict[str, dict[str, str]] = field(default_factory=dict)
    removed: list[str] = field(default_factory=list)


def _value(value: object) -> str:
    """*value* in TOML: a string in JSON's escapes (which TOML's basic strings share), a bool, an int, a list."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, list):
        return "[" + ", ".join(_value(each) for each in value) + "]"
    return json.dumps(str(value), ensure_ascii=False)


def dumps(networks: list[Network]) -> str:
    """*networks* as ``networks.toml``'s text."""
    lines = ["# Navigator's IRC networks, written by the IRC client's Networks box; passwords are in the keyring.",
             ""]
    for network in networks:
        lines.append("[[network]]")
        for item in fields(Network):
            if item.name != "servers":
                lines.append(f"{item.name} = {_value(getattr(network, item.name))}")
        for server in network.servers:
            lines.append("")
            lines.append("[[network.server]]")
            for item in fields(Server):
                lines.append(f"{item.name} = {_value(getattr(server, item.name))}")
        lines.append("")
    return "\n".join(lines)


def loads(text: str) -> list[Network]:
    """``networks.toml``'s text as networks; what is unknown or of the wrong kind is left out."""
    found: list[Network] = []
    known = {item.name: item for item in fields(Network)}
    for table in tomllib.loads(text).get("network", []):
        if not isinstance(table, dict) or not isinstance(table.get("name"), str) or not table["name"]:
            continue
        values: dict[str, object] = {}
        for key, value in table.items():
            if key in known and key != "servers" and isinstance(value, type(getattr(Network("x"), key))):
                values[key] = value
        servers = []
        for each in table.get("server", []):
            if isinstance(each, dict) and isinstance(each.get("host"), str) and each["host"]:
                servers.append(Server(each["host"], int(each.get("port", 6697)), bool(each.get("tls", True)),
                                      bool(each.get("verify", True))))
        found.append(Network(servers=servers, **values))  # type: ignore[arg-type]
    return found


def load(folder: Path) -> list[Network]:
    """The networks kept in *folder*; none when there is no file.  ``OSError``/``TOMLDecodeError`` from a bad one."""
    path = folder / FILE
    if not path.is_file():
        return []
    return loads(path.read_text(encoding="utf-8"))


def save(folder: Path, networks: list[Network]) -> None:
    """*networks* written to *folder*, through a temporary file so a crash never leaves half of it."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / FILE
    temporary = path.with_suffix(".toml.tmp")
    temporary.write_text(dumps(networks), encoding="utf-8")
    temporary.replace(path)


# -- passwords -------------------------------------------------------------------------------------


def account(network: str, kind: str) -> str:
    """The keyring account *network*'s *kind* password is kept under."""
    return f"{PREFIX}:{network}:{kind}"


def password(network: str, kind: str) -> str | None:
    """*network*'s *kind* password from the keyring, or None (no keyring, nothing kept, a backend's refusal)."""
    from navigator.lib.drives import credentials

    if not credentials.keyring_available():
        return None
    import keyring

    try:
        return keyring.get_password(credentials.KEYRING_SERVICE, account(network, kind))
    except Exception:  # any backend's refusal: as if none were kept
        return None


def put_password(network: str, kind: str, value: str) -> str | None:
    """*value* kept as *network*'s *kind* password -- removed when empty; None once done, else why not."""
    from navigator.lib.drives import credentials

    if not credentials.keyring_available():
        return "no keyring is installed"
    import keyring

    key = account(network, kind)
    try:
        if value:
            keyring.set_password(credentials.KEYRING_SERVICE, key, value)
        else:
            try:
                keyring.delete_password(credentials.KEYRING_SERVICE, key)
            except Exception:
                pass
    except Exception as error:  # noqa: BLE001 - a backend's refusal, said
        return " ".join(str(error).split()) or type(error).__name__
    return None
