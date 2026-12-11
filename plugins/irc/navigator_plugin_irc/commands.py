"""What the user types into a buffer, as an action: ``/join #chan``, ``/me waves``, or words to say.

:func:`parse_input` takes the line and the buffer it was typed in (a channel,
a query's nick, or ``""`` for the network's status) and returns one action --
a dataclass the session carries out -- or a :class:`Problem` saying why it
cannot be done.  It sends nothing and knows no connection: the tests read
it alone.

As mIRC: a line not starting with ``/`` is said to the buffer; ``//text`` or
``/ text`` says the text with its slash; a command the client does not know
goes to the server as it is (``/knock #chan`` is ``KNOCK #chan``).
"""

from __future__ import annotations

from dataclasses import dataclass

from navkit.i18n import tr

from navigator_plugin_irc.protocol import is_channel

__all__ = ["Action", "Away", "Ban", "Clear", "Close", "Ctcp", "Dcc", "Invite", "Join", "Kick", "List", "Mode",
           "Names", "Nick", "Notice", "Part", "Problem", "Query", "Quit", "Raw", "Say", "Topic", "Whois",
           "COMMANDS", "parse_input"]


class Action:
    """Something typed, to be done."""


@dataclass(frozen=True)
class Problem(Action):
    """Why the line can not be done, to show in the buffer."""

    text: str


@dataclass(frozen=True)
class Say(Action):
    """PRIVMSG *text* to *target*; *action* sends it as ``/me`` (CTCP ACTION)."""

    target: str
    text: str
    action: bool = False


@dataclass(frozen=True)
class Notice(Action):
    target: str
    text: str


@dataclass(frozen=True)
class Ctcp(Action):
    """A CTCP query: ``VERSION``, ``PING``, ``TIME``..."""

    target: str
    command: str
    argument: str = ""


@dataclass(frozen=True)
class Join(Action):
    channels: tuple[str, ...]
    keys: tuple[str, ...] = ()


@dataclass(frozen=True)
class Part(Action):
    channel: str
    reason: str = ""


@dataclass(frozen=True)
class Query(Action):
    """A query buffer opened with *nick*, *text* said in it when there is any."""

    nick: str
    text: str = ""


@dataclass(frozen=True)
class Nick(Action):
    nick: str


@dataclass(frozen=True)
class Topic(Action):
    """*text* None asks for the topic; ``""`` clears it."""

    channel: str
    text: str | None = None


@dataclass(frozen=True)
class Kick(Action):
    channel: str
    nick: str
    reason: str = ""


@dataclass(frozen=True)
class Ban(Action):
    """``+b`` on *mask* -- a nick alone is made ``nick!*@*``; *kick* kicks them too (``/kb``)."""

    channel: str
    mask: str
    kick: bool = False
    reason: str = ""


@dataclass(frozen=True)
class Mode(Action):
    target: str
    modes: tuple[str, ...] = ()


@dataclass(frozen=True)
class Invite(Action):
    nick: str
    channel: str


@dataclass(frozen=True)
class Whois(Action):
    nick: str


@dataclass(frozen=True)
class Names(Action):
    channel: str


@dataclass(frozen=True)
class Away(Action):
    """*text* ``""`` is back."""

    text: str = ""


@dataclass(frozen=True)
class Quit(Action):
    reason: str = ""


@dataclass(frozen=True)
class List(Action):
    """The server's channel list, *mask* narrowing it."""

    mask: str = ""


@dataclass(frozen=True)
class Raw(Action):
    """A line sent as it is."""

    line: str


@dataclass(frozen=True)
class Dcc(Action):
    """``/dcc send nick [file]``, ``/dcc chat nick``: *path* ``""`` asks for the file."""

    kind: str
    nick: str
    path: str = ""


@dataclass(frozen=True)
class Clear(Action):
    """The buffer's lines emptied (here only, not the log)."""


@dataclass(frozen=True)
class Close(Action):
    """The buffer closed: a channel parted, a query forgotten."""

    reason: str = ""


#: The commands the client knows, for completion and ``/help``: name -> what to type after it.
COMMANDS: dict[str, str] = {
    "join": "#channel[,#channel...] [key[,key...]]", "part": "[#channel] [reason]", "msg": "target text",
    "query": "nick [text]", "me": "text", "notice": "target text", "ctcp": "target command [argument]",
    "nick": "newnick", "topic": "[#channel] [text]", "kick": "[#channel] nick [reason]", "ban": "[#channel] nick|mask",
    "kb": "[#channel] nick [reason]", "mode": "[target] modes...", "op": "nick...", "deop": "nick...",
    "voice": "nick...", "devoice": "nick...", "invite": "nick [#channel]", "whois": "nick", "names": "[#channel]",
    "away": "[text]", "back": "", "quit": "[reason]", "list": "[mask]", "raw": "line", "quote": "line",
    "dcc": "send|chat nick [file]", "clear": "", "close": "[reason]",
}


def _words(text: str, count: int) -> list[str]:
    """The first *count* words of *text*, then the rest as one (absent ones ``""``)."""
    parts = text.split(None, count)
    if len(parts) > count:
        parts[count] = parts[count].strip()
    return parts + [""] * (count + 1 - len(parts))


def _usage(name: str) -> Problem:
    return Problem(tr("Use: /{command} {arguments}").format(command=name, arguments=COMMANDS.get(name, "")))


def _channel_and_rest(rest: str, buffer: str, chantypes: str) -> tuple[str, str]:
    """A command's leading ``#channel``, else the buffer when it is one: ``(channel, rest)``."""
    first, remainder = _words(rest, 1)
    if first and is_channel(first, chantypes):
        return first, remainder
    return (buffer if is_channel(buffer, chantypes) else ""), rest.strip()


def parse_input(line: str, buffer: str = "", chantypes: str = "#&") -> Action | None:
    """*line* typed in *buffer* as an action; None for an empty line."""
    if not line.strip():
        return None
    if not line.startswith("/") or line.startswith("//") or line.startswith("/ "):
        text = line[1:] if line.startswith("//") else line[2:] if line.startswith("/ ") else line
        if not buffer:
            return Problem(tr("This is the network's status: join a channel or open a query to talk"))
        return Say(buffer, text)
    name, rest = _words(line[1:], 1)
    name = name.lower()
    in_channel = is_channel(buffer, chantypes)
    channel_needed = Problem(tr("Not in a channel: name one"))

    if name == "me":
        if not buffer:
            return Problem(tr("This is the network's status: join a channel or open a query to talk"))
        return Say(buffer, rest, action=True) if rest else _usage(name)
    if name in ("msg", "privmsg"):
        target, text = _words(rest, 1)
        return Say(target, text) if target and text else _usage("msg")
    if name == "notice":
        target, text = _words(rest, 1)
        return Notice(target, text) if target and text else _usage(name)
    if name == "ctcp":
        target, command, argument = _words(rest, 2)
        return Ctcp(target, command.upper(), argument) if target and command else _usage(name)
    if name in ("query", "q"):
        nick, text = _words(rest, 1)
        return Query(nick, text) if nick else _usage("query")
    if name in ("join", "j"):
        channels, keys = _words(rest, 1)
        if not channels:
            return _usage("join")
        names = tuple(each if is_channel(each, chantypes) else "#" + each for each in channels.split(",") if each)
        return Join(names, tuple(keys.split(",")) if keys else ())
    if name in ("part", "leave"):
        channel, reason = _channel_and_rest(rest, buffer, chantypes)
        return Part(channel, reason) if channel else channel_needed
    if name == "nick":
        nick = rest.strip()
        return Nick(nick) if nick and " " not in nick else _usage(name)
    if name == "topic":
        channel, text = _channel_and_rest(rest, buffer, chantypes)
        if not channel:
            return channel_needed
        return Topic(channel, text if text else None)
    if name in ("kick", "k", "kb", "ban"):
        channel, remainder = _channel_and_rest(rest, buffer, chantypes)
        if not channel:
            return channel_needed
        nick, reason = _words(remainder, 1)
        if not nick:
            return _usage("kick" if name == "k" else name)
        if name in ("kick", "k"):
            return Kick(channel, nick, reason)
        mask = nick if any(char in nick for char in "!@*") else nick + "!*@*"
        return Ban(channel, mask, kick=name == "kb", reason=reason if name == "kb" else "")
    if name in ("op", "deop", "voice", "devoice"):
        nicks = rest.split()
        if not nicks:
            return _usage(name)
        if not in_channel:
            return channel_needed
        sign = "-" if name.startswith("de") else "+"
        letter = "o" if name.endswith("op") else "v"
        return Mode(buffer, (sign + letter * len(nicks), *nicks))
    if name == "mode":
        words = rest.split()
        if not words:
            return Mode(buffer) if buffer else _usage(name)
        if is_channel(words[0], chantypes) or words[0][0] not in "+-":
            return Mode(words[0], tuple(words[1:]))
        return Mode(buffer, tuple(words)) if buffer else _usage(name)
    if name == "invite":
        nick, channel = _words(rest, 1)
        channel = channel.split()[0] if channel else (buffer if in_channel else "")
        if not nick:
            return _usage(name)
        return Invite(nick, channel) if channel else channel_needed
    if name in ("whois", "wi"):
        nick = rest.split()[0] if rest.split() else (buffer if buffer and not in_channel else "")
        return Whois(nick) if nick else _usage("whois")
    if name == "names":
        channel = rest.split()[0] if rest.split() else (buffer if in_channel else "")
        return Names(channel) if channel else channel_needed
    if name == "away":
        return Away(rest.strip() or tr("Away"))
    if name == "back":
        return Away("")
    if name in ("quit", "disconnect"):
        return Quit(rest.strip())
    if name == "list":
        return List(rest.strip())
    if name in ("raw", "quote"):
        return Raw(rest.strip()) if rest.strip() else _usage("raw")
    if name == "dcc":
        kind, nick, path = _words(rest, 2)
        kind = kind.lower()
        if kind not in ("send", "chat") or not nick:
            return _usage(name)
        return Dcc(kind, nick, path if kind == "send" else "")
    if name == "clear":
        return Clear()
    if name in ("close", "wc"):
        return Close(rest.strip())
    if not name:
        return _usage("msg")
    return Raw((name.upper() + " " + rest).strip())
