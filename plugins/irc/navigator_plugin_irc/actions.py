"""The IRC client's commands: the menu's, the window's and the nick list's."""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command


class ConnectIrc(Command):
    """Utilities > Plugins > IRC client > *Connect...*: a network, or a server typed in, connected to."""

    title = "Connect to IRC"


class EditNetworks(Command):
    """Utilities > Plugins > IRC client > *Networks...*: the networks kept, their servers, nicks and passwords."""

    title = "IRC networks"


class JoinChannel(Command):
    """The IRC window's *Join...*: a channel asked for and joined."""

    title = "Join channel"


class OpenQuery(Command):
    """The IRC window's *Query...*: a private conversation with a nick."""

    title = "Open query"


class ChangeNick(Command):
    """The IRC window's *Nick...*: the nick changed."""

    title = "Change nick"


class CloseTab(Command):
    """The IRC window's *Close tab* (Ctrl+W): a channel parted, a query closed."""

    title = "Close IRC tab"


class ToggleAway(Command):
    """The IRC window's *Away*: away with a message, or back."""

    title = "Away"


class Reconnect(Command):
    """The IRC window's *Reconnect*: the network connected again, or at last."""

    title = "Reconnect"


class Disconnect(Command):
    """The IRC window's *Disconnect*: the network left, the window kept."""

    title = "Disconnect"


class ChannelList(Command):
    """The IRC window's *Channel list*: the server's channels, one to join."""

    title = "Channel list"


class NextBuffer(Command):
    """Ctrl+Tab in the IRC window: the next tab."""

    title = "Next IRC tab"


class PreviousBuffer(Command):
    """Ctrl+Shift+Tab in the IRC window: the tab before."""

    title = "Previous IRC tab"


class QueryNick(Command):
    """Enter on the nick list, or its *Query*: a query with that nick."""

    title = "Query nick"


class WhoisNick(Command):
    """The nick list's *Whois*."""

    title = "Whois nick"


class ShowTransfers(Command):
    """Utilities > Plugins > IRC client > *Transfers*: the DCC files received and sent."""

    title = "DCC transfers"


@dataclass(frozen=True, slots=True)
class SendByDcc(Command):
    """A panel's right-click *Send by IRC DCC...* on a file: offered to a nick of an IRC network."""

    title = "Send by IRC DCC"

    path: str = ""
