"""The IRC line: RFC 1459/2812 as servers speak it now, with IRCv3's message tags.

A line is ``[@tags] [:source] COMMAND [params...] [:trailing]``, ended by CRLF
on the wire.  :func:`parse` reads one, :func:`compose` writes one; both work on
``str`` -- the session decodes the bytes (UTF-8, Latin-1 when that fails, as
mIRC does) and encodes what it sends.

Nicks and channel names compare by the server's casemapping (``rfc1459``
folds ``[]\\~`` with ``{}|^``), which :class:`ISupport` reads from ``005``.
CTCP -- ``\\x01ACTION waves\\x01`` and the rest -- is wrapped and unwrapped by
:func:`ctcp` and :func:`ctcp_message`.
"""

from __future__ import annotations

from dataclasses import dataclass, field

__all__ = ["CTCP", "ISupport", "Message", "Prefix", "casefold", "compose", "ctcp", "ctcp_message", "is_channel",
           "parse", "split_text"]

#: CTCP's delimiter.
CTCP = "\x01"
#: The most a line may be on the wire, CRLF included (tags are counted apart, as IRCv3 says).
LINE_BYTES = 512

_TAG_UNESCAPE = {":": ";", "s": " ", "\\": "\\", "r": "\r", "n": "\n"}
_TAG_ESCAPE = {";": "\\:", " ": "\\s", "\\": "\\\\", "\r": "\\r", "\n": "\\n"}


@dataclass(frozen=True)
class Prefix:
    """Where a message came from: ``nick!user@host``, or a server's name (no ``!`` nor ``@``)."""

    nick: str
    user: str = ""
    host: str = ""

    @classmethod
    def parse(cls, text: str) -> Prefix:
        nick, _, rest = text.partition("!")
        user, at, host = rest.partition("@")
        if not at and "@" in nick:  # nick@host, no user
            nick, _, host = nick.partition("@")
        return cls(nick, user, host)

    def __str__(self) -> str:
        text = self.nick
        if self.user:
            text += "!" + self.user
        if self.host:
            text += "@" + self.host
        return text


@dataclass(frozen=True)
class Message:
    """One IRC line, read or to be written.  *command* is upper case, or a three-digit numeric."""

    command: str
    params: tuple[str, ...] = ()
    source: Prefix | None = None
    tags: dict[str, str] = field(default_factory=dict)

    @property
    def nick(self) -> str:
        """Who sent it: the source's nick, or ``""`` from the server itself."""
        return self.source.nick if self.source is not None else ""

    def param(self, index: int, default: str = "") -> str:
        return self.params[index] if -len(self.params) <= index < len(self.params) else default

    @property
    def text(self) -> str:
        """The last parameter -- a PRIVMSG's text, a numeric's sentence."""
        return self.params[-1] if self.params else ""


def _unescape_tag(value: str) -> str:
    out, chars = [], iter(value)
    for char in chars:
        if char == "\\":
            following = next(chars, "")
            out.append(_TAG_UNESCAPE.get(following, following))
        else:
            out.append(char)
    return "".join(out)


def _escape_tag(value: str) -> str:
    return "".join(_TAG_ESCAPE.get(char, char) for char in value)


def parse(line: str) -> Message:
    """*line* (without CRLF; a trailing one is dropped) as a :class:`Message`.  ``ValueError`` when it has
    no command."""
    line = line.rstrip("\r\n")
    tags: dict[str, str] = {}
    if line.startswith("@"):
        raw, _, line = line[1:].partition(" ")
        for item in raw.split(";"):
            if item:
                key, _, value = item.partition("=")
                tags[key] = _unescape_tag(value)
        line = line.lstrip(" ")
    source = None
    if line.startswith(":"):
        raw, _, line = line[1:].partition(" ")
        source = Prefix.parse(raw)
        line = line.lstrip(" ")
    trailing = None
    head, sep, rest = line.partition(" :")
    if sep:
        trailing = rest
    elif head.startswith(":"):  # a command alone can not start with ':'; it is all trailing
        head, trailing = "", head[1:]
    words = head.split()
    if not words:
        raise ValueError(f"no command in {line!r}")
    command, params = words[0].upper(), words[1:]
    if trailing is not None:
        params.append(trailing)
    return Message(command, tuple(params), source, tags)


def compose(command: str, *params: str, tags: dict[str, str] | None = None, source: str = "") -> str:
    """A line to send, without CRLF.  The last parameter is made trailing (``:``) when it must be -- it holds a
    space, starts with ``:`` or is empty.  ``ValueError`` on CR, LF or NUL anywhere, or a space in a middle
    parameter."""
    parts: list[str] = []
    if tags:
        parts.append("@" + ";".join(key if value == "" else f"{key}={_escape_tag(value)}"
                                    for key, value in tags.items()))
    if source:
        parts.append(":" + source)
    parts.append(command.upper())
    for index, param in enumerate(params):
        if any(char in param for char in "\r\n\0"):
            raise ValueError(f"a line break or NUL in {param!r}")
        last = index == len(params) - 1
        if last and (not param or " " in param or param.startswith(":")):
            parts.append(":" + param)
        elif " " in param or param.startswith(":") or not param:
            raise ValueError(f"only the last parameter may hold a space or start with ':' ({param!r})")
        else:
            parts.append(param)
    return " ".join(parts)


# -- CTCP ---------------------------------------------------------------------------------------------


def ctcp(text: str) -> tuple[str, str] | None:
    """A PRIVMSG's or NOTICE's text as CTCP ``(COMMAND, argument)``, or None when it is not one.  The closing
    ``\\x01`` is optional, as clients send it both ways."""
    if not text.startswith(CTCP):
        return None
    body = text[1:]
    if body.endswith(CTCP):
        body = body[:-1]
    command, _, argument = body.partition(" ")
    return (command.upper(), argument) if command else None


def ctcp_message(command: str, argument: str = "") -> str:
    """``\\x01COMMAND argument\\x01``: the text of a CTCP query or reply."""
    return CTCP + command.upper() + (" " + argument if argument else "") + CTCP


# -- the server's own rules -----------------------------------------------------------------------


def casefold(text: str, mapping: str = "rfc1459") -> str:
    """*text* folded for comparing nicks and channels by the server's ``CASEMAPPING``."""
    folded = text.lower() if mapping != "ascii" else "".join(
        chr(ord(char) + 32) if "A" <= char <= "Z" else char for char in text)
    if mapping in ("rfc1459", "strict-rfc1459"):
        folded = folded.replace("[", "{").replace("]", "}").replace("\\", "|")
        if mapping == "rfc1459":
            folded = folded.replace("~", "^")
    return folded


@dataclass
class ISupport:
    """What a server said of itself in ``005 RPL_ISUPPORT``, with the defaults before it has said anything."""

    network: str = ""
    casemapping: str = "rfc1459"
    chantypes: str = "#&"
    #: Membership modes and their marks, highest first: ``(ov)@+``.
    prefix_modes: str = "ov"
    prefix_marks: str = "@+"
    #: CHANMODES: modes with a list (``b``), always a parameter, a parameter when set, never one.
    chanmodes: tuple[str, str, str, str] = ("beI", "k", "l", "imnpst")
    nicklen: int = 30
    tokens: dict[str, str] = field(default_factory=dict)

    def update(self, params: tuple[str, ...]) -> None:
        """Read one ``005``'s tokens: ``params`` is the whole message's (target first, sentence last)."""
        for token in params[1:-1]:
            negated = token.startswith("-")
            key, _, value = token.lstrip("-").partition("=")
            key = key.upper()
            if negated:
                self.tokens.pop(key, None)
                continue
            self.tokens[key] = value
            if key == "NETWORK":
                self.network = value
            elif key == "CASEMAPPING" and value:
                self.casemapping = value.lower()
            elif key == "CHANTYPES":
                self.chantypes = value
            elif key == "PREFIX" and value.startswith("(") and ")" in value:
                modes, marks = value[1:].split(")", 1)
                if len(modes) == len(marks):
                    self.prefix_modes, self.prefix_marks = modes, marks
            elif key == "CHANMODES":
                kinds = (value.split(",") + ["", "", "", ""])[:4]
                self.chanmodes = (kinds[0], kinds[1], kinds[2], kinds[3])
            elif key == "NICKLEN" and value.isdigit():
                self.nicklen = int(value)

    def fold(self, text: str) -> str:
        return casefold(text, self.casemapping)

    def same(self, one: str, other: str) -> bool:
        return self.fold(one) == self.fold(other)

    def is_channel(self, name: str) -> bool:
        return is_channel(name, self.chantypes)

    def split_prefixes(self, name: str) -> tuple[str, str]:
        """``"@+nick"`` (a ``353`` entry with ``multi-prefix``) as ``("@+", "nick")``."""
        index = 0
        while index < len(name) and name[index] in self.prefix_marks:
            index += 1
        return name[:index], name[index:]

    def mode_mark(self, mode: str) -> str:
        """The mark of membership mode *mode* (``o`` -> ``@``), or ``""`` when it is not one."""
        at = self.prefix_modes.find(mode)
        return self.prefix_marks[at] if at >= 0 else ""

    def rank(self, marks: str) -> int:
        """How high *marks* stand: 0 for the highest mark, one past the last for none."""
        return min((self.prefix_marks.index(mark) for mark in marks if mark in self.prefix_marks),
                   default=len(self.prefix_marks))

    def takes_parameter(self, mode: str, adding: bool) -> bool:
        """Whether channel mode *mode* takes a parameter when *adding* (or removing) it."""
        if mode in self.prefix_modes or mode in self.chanmodes[0] or mode in self.chanmodes[1]:
            return True
        return mode in self.chanmodes[2] and adding


def is_channel(name: str, chantypes: str = "#&") -> bool:
    return bool(name) and name[0] in chantypes


def split_text(text: str, room: int) -> list[str]:
    """*text* cut into pieces of at most *room* UTF-8 bytes, at a space where there is one, never inside a
    character: what one PRIVMSG can carry after its command and target."""
    room = max(room, 4)
    pieces: list[str] = []
    while len(text.encode("utf-8")) > room:
        cut, size = 0, 0
        for index, char in enumerate(text):
            size += len(char.encode("utf-8"))
            if size > room:
                break
            cut = index + 1
        space = text.rfind(" ", 0, cut)
        if space > cut // 2:
            cut = space
        pieces.append(text[:cut])
        text = text[cut:].lstrip(" ") if space > 0 and cut == space else text[cut:]
    if text or not pieces:
        pieces.append(text)
    return pieces
