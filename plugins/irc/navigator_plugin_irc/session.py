"""One network's connection: logging in, keeping up, and what the server says, as events.

A :class:`Session` runs on the application's loop -- an ``asyncio`` stream,
never a blocking call, as the lsp plugin's language client does -- from
:meth:`Session.start` until :meth:`Session.stop`:

- **connecting**: the network's servers in turn, TLS through
  ``ssl.create_default_context`` (unchecked when the user said so, a client
  certificate when there is one); a failure or a dropped line waits and tries
  again, longer each time, and joins again what was joined;
- **logging in**: ``CAP LS 302`` and the capabilities it wants, SASL PLAIN or
  EXTERNAL, ``PASS``, ``NICK``/``USER`` with the alternates when the nick is
  taken, then NickServ, the commands to run and the channels to join;
- **keeping up**: ``PING`` answered, the server pinged when it has been quiet
  (the lag measured by it), the line dropped when it stays quiet; what is sent
  queued and paced -- a burst, then a line every :attr:`Timing.pace` seconds --
  so the server never kicks it for flooding;
- **what is said**: kept as state (channels, their members and topics,
  queries) and told to the listeners as events (:class:`Line` and the rest),
  plain dataclasses on the loop.  Nothing here is reactive: the window turns
  the events into what it shows.

What the user types arrives as a :mod:`.commands` action through
:meth:`Session.do`.  Passwords come in :class:`Session`'s *passwords*, read
from the keyring on a thread before it starts.
"""

from __future__ import annotations

import asyncio
import base64
import re
import ssl
import time
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import UTC, datetime

from navkit.i18n import tr

from navigator_plugin_irc import commands as typed
from navigator_plugin_irc.formatting import strip
from navigator_plugin_irc.networks import Network, Server
from navigator_plugin_irc.protocol import ISupport, Message, compose, ctcp, ctcp_message, parse, split_text

__all__ = ["BufferClosed", "BufferOpened", "BufferRenamed", "Channel", "DccOffer", "Event", "ListEntry", "Line",
           "Member", "MembersChanged", "Session", "StateChanged", "Timing", "TopicChanged", "VERSION"]

#: What a CTCP VERSION is answered with.
VERSION = "Navigator IRC client"
#: The capabilities asked for when the server has them.
WANTED = ("sasl", "server-time", "message-tags", "multi-prefix", "away-notify", "account-notify", "extended-join",
          "chghost", "cap-notify", "userhost-in-names")


@dataclass(frozen=True)
class Timing:
    """How long things take, in seconds: the tests make them short."""

    connect: float = 20.0
    #: Quiet this long, the server is pinged; quiet this long again after, the line is dropped.
    quiet: float = 120.0
    burst: int = 5
    pace: float = 2.0
    retry_first: float = 2.0
    retry_most: float = 120.0
    #: How long a QUIT waits for the server to close the line.
    goodbye: float = 2.0


# -- events -----------------------------------------------------------------------------------------


class Event:
    """Something the window shows."""


@dataclass(frozen=True)
class Line(Event):
    """A line for buffer *buffer* (``""`` the status).  *kind*: ``message``, ``action``, ``notice``, ``join``,
    ``part``, ``quit``, ``kick``, ``nick``, ``topic``, ``mode``, ``ctcp``, ``info`` or ``error``."""

    buffer: str
    kind: str
    text: str
    nick: str = ""
    time: datetime = field(default_factory=lambda: datetime.now(UTC))
    own: bool = False
    highlight: bool = False


@dataclass(frozen=True)
class BufferOpened(Event):
    """*name* opened: ``channel`` or ``query``.  *focus* when the user asked for it (``/join``, ``/query``)."""

    name: str
    kind: str
    focus: bool = False


@dataclass(frozen=True)
class BufferClosed(Event):
    name: str


@dataclass(frozen=True)
class BufferRenamed(Event):
    """A query's nick changed."""

    old: str
    new: str


@dataclass(frozen=True)
class MembersChanged(Event):
    channel: str


@dataclass(frozen=True)
class TopicChanged(Event):
    channel: str


@dataclass(frozen=True)
class StateChanged(Event):
    """Connected or not, the nick, the server, the lag, away -- read them off the session."""


@dataclass(frozen=True)
class DccOffer(Event):
    """A ``DCC`` CTCP from *nick*: what step 4's transfers read."""

    nick: str
    argument: str


@dataclass(frozen=True)
class ListEntry(Event):
    """One channel of ``/list``; *done* with no channel ends it."""

    channel: str = ""
    users: int = 0
    topic: str = ""
    done: bool = False


# -- state --------------------------------------------------------------------------------------------


@dataclass
class Member:
    nick: str
    #: Its marks in the channel, highest first: ``@+``.
    marks: str = ""
    away: bool = False


@dataclass
class Channel:
    name: str
    members: dict[str, Member] = field(default_factory=dict)
    topic: str = ""
    topic_by: str = ""
    modes: str = ""
    joined: bool = False
    #: ``353`` entries gathered until ``366``.
    names: dict[str, Member] | None = None


def _when(message: Message) -> datetime:
    """When *message* was said: its ``server-time`` tag, else now."""
    stamp = message.tags.get("time")
    if stamp:
        try:
            return datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        except ValueError:
            pass
    return datetime.now(UTC)


def _decode(raw: bytes) -> str:
    """A line's bytes: UTF-8, else Latin-1 (never fails), as mIRC reads them."""
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


class Session:
    """One network's connection; see the module."""

    def __init__(self, network: Network, *, passwords: dict[str, str] | None = None,
                 highlights: tuple[str, ...] = (), timing: Timing | None = None) -> None:
        self.network = network
        self.passwords = dict(passwords or {})
        self.highlights = highlights
        self.timing = timing or Timing()
        self.support = ISupport()
        #: The nick wanted, then the one the server gave.
        self.nick = network.nick or "navigator"
        self.server: Server | None = None
        self.server_name = ""
        self.connected = False
        self.registered = False
        self.away = False
        #: Round-trip to the server in seconds, from the last ``PING`` it answered; None before one.
        self.lag: float | None = None
        self.channels: dict[str, Channel] = {}
        #: Open queries: folded nick -> the nick as last seen.
        self.queries: dict[str, str] = {}
        self._listeners: list[Callable[[Event], None]] = []
        self._task: asyncio.Task | None = None
        self._writer_task: asyncio.Task | None = None
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._queue: deque[str] = deque()
        self._wake = asyncio.Event()
        self._stopping = False
        self._quitting = False
        self._closed = asyncio.Event()
        self._caps: set[str] = set()
        self._offered: dict[str, str] = {}
        self._nicks_tried = 0
        self._ping_sent: float | None = None
        self._pattern: re.Pattern[str] | None = None
        #: Channels the user joined by hand, whose tab is brought forward when the join comes back.
        self._focus_on_join: set[str] = set()

    # -- listening --------------------------------------------------------------------------------

    def listen(self, listener: Callable[[Event], None]) -> None:
        self._listeners.append(listener)

    def unlisten(self, listener: Callable[[Event], None]) -> None:
        if listener in self._listeners:
            self._listeners.remove(listener)

    def _emit(self, event: Event) -> None:
        for listener in list(self._listeners):
            listener(event)

    def _line(self, buffer: str, kind: str, text: str, **extra) -> None:
        self._emit(Line(buffer, kind, text, **extra))

    # -- running ------------------------------------------------------------------------------------

    def start(self) -> None:
        """Connect, and keep connected until :meth:`stop` or ``/quit``."""
        if self._task is None or self._task.done():
            self._stopping = self._quitting = False
            self._task = asyncio.get_running_loop().create_task(self._run(), name=f"irc:{self.network.name}")

    async def stop(self, reason: str = "") -> None:
        """``QUIT`` with *reason*, the line closed, nothing tried again."""
        self._stopping = True
        if self._writer is not None and self.connected:
            self._write(compose("QUIT", reason or tr("Leaving")))
            try:
                await asyncio.wait_for(self._closed.wait(), self.timing.goodbye)
            except TimeoutError:
                pass
        await self._close()
        task, self._task = self._task, None
        if task is not None and task is not asyncio.current_task():
            task.cancel()
            # Its cancellation (or failure) comes back as a value; stop's own cancellation still propagates.
            await asyncio.gather(task, return_exceptions=True)

    @property
    def local_address(self) -> str:
        """This end's address on the server's connection -- what a DCC offer names, unless the settings say."""
        if self._writer is None:
            return ""
        found = self._writer.get_extra_info("sockname")
        return str(found[0]) if found else ""

    @property
    def running(self) -> bool:
        return self._task is not None and not self._task.done()

    async def _run(self) -> None:
        servers = self.network.servers
        if not servers:
            self._line("", "error", tr("No server is set for {network}").format(network=self.network.name))
            return
        failures = 0
        attempt = 0
        while not self._stopping:
            server = servers[attempt % len(servers)]
            attempt += 1
            self.server = server
            self._line("", "info", tr("Connecting to {server}...").format(server=f"{server.host}:{server.port}"))
            try:
                await self._connect(server)
            except (OSError, TimeoutError, ssl.SSLError, ValueError) as error:
                self._line("", "error", tr("Could not connect to {server}: {why}").format(
                    server=server.host, why=" ".join(str(error).split()) or type(error).__name__))
            else:
                try:
                    if await self._converse():
                        failures = 0
                finally:
                    await self._close()
            if self._stopping or self._quitting:
                break
            delay = min(self.timing.retry_most, self.timing.retry_first * 2 ** failures)
            failures += 1
            self._line("", "info", tr("Connecting again in {seconds} s").format(seconds=f"{delay:g}"))
            await asyncio.sleep(delay)

    async def _connect(self, server: Server) -> None:
        context = None
        if server.tls:
            context = ssl.create_default_context()
            if not server.verify:
                context.check_hostname = False
                context.verify_mode = ssl.CERT_NONE
            if self.network.certificate:
                context.load_cert_chain(self.network.certificate)
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(server.host, server.port, ssl=context,
                                    server_hostname=server.host if context is not None else None),
            self.timing.connect)
        self._reader, self._writer = reader, writer
        self._closed.clear()
        self.connected = True
        self.registered = False
        self._caps, self._offered = set(), {}
        self._nicks_tried = 0
        self.nick = self.network.nick or self.nick
        self.support = ISupport()
        self._pattern = None
        self._queue.clear()
        self._writer_task = asyncio.get_running_loop().create_task(self._send_paced())
        self._emit(StateChanged())

    async def _converse(self) -> bool:
        """Log in and read until the line drops; whether it got as far as being welcomed."""
        self._write(compose("CAP", "LS", "302"))
        if self.passwords.get("server"):
            self._write(compose("PASS", self.passwords["server"]))
        self._write(compose("NICK", self.nick))
        self._write(compose("USER", self.network.user or self.nick, "0", "*",
                            self.network.realname or self.nick))
        assert self._reader is not None
        while True:
            try:
                raw = await asyncio.wait_for(self._reader.readline(), self.timing.quiet)
            except TimeoutError:
                if self._ping_sent is not None:
                    self._line("", "error", tr("No answer from the server for {seconds} s").format(
                        seconds=f"{2 * self.timing.quiet:g}"))
                    break
                self._ping_sent = time.monotonic()
                self._write(compose("PING", f"lag{int(self._ping_sent * 1000)}"))
                continue
            except (asyncio.LimitOverrunError, ValueError):
                continue  # a line past the reader's limit: skipped
            except (OSError, ssl.SSLError) as error:
                self._line("", "error", tr("The connection was lost: {why}").format(why=error))
                break
            if not raw:
                if not self._stopping:
                    self._line("", "error", tr("The server closed the connection"))
                break
            self._ping_sent = None
            line = _decode(raw).rstrip("\r\n")
            if not line:
                continue
            try:
                message = parse(line)
            except ValueError:
                continue
            self._handle(message)
        return self.registered

    async def _close(self) -> None:
        writer, self._writer = self._writer, None
        task, self._writer_task = self._writer_task, None
        if task is not None:
            task.cancel()
        if writer is not None:
            writer.close()
            try:  # never asyncio.CancelledError: a cancelled task must stay cancelled
                await asyncio.wait_for(writer.wait_closed(), 1.0)
            except (OSError, TimeoutError, ssl.SSLError):
                pass
        was = self.connected
        self.connected = self.registered = False
        self._ping_sent = None
        for channel in self.channels.values():
            channel.joined = False
        self._closed.set()
        if was:
            self._emit(StateChanged())

    # -- sending ------------------------------------------------------------------------------------

    def _write(self, line: str) -> None:
        """*line* sent at once, ahead of the queue: logging in, PONG, QUIT."""
        if self._writer is not None:
            self._writer.write(line.encode("utf-8") + b"\r\n")

    def send(self, line: str) -> None:
        """*line* queued, sent at the server's pace."""
        if self._writer is not None:
            self._queue.append(line)
            self._wake.set()

    async def _send_paced(self) -> None:
        tokens, last = float(self.timing.burst), time.monotonic()
        while True:
            if not self._queue:
                self._wake.clear()
                await self._wake.wait()
                continue
            now = time.monotonic()
            tokens = min(float(self.timing.burst), tokens + (now - last) / self.timing.pace)
            last = now
            if tokens < 1:
                await asyncio.sleep((1 - tokens) * self.timing.pace)
                continue
            tokens -= 1
            line = self._queue.popleft()
            if self._writer is None:
                return
            self._writer.write(line.encode("utf-8") + b"\r\n")
            try:
                await self._writer.drain()
            except (OSError, ssl.SSLError):
                return

    # -- buffers --------------------------------------------------------------------------------

    def fold(self, name: str) -> str:
        return self.support.fold(name)

    def channel(self, name: str) -> Channel | None:
        return self.channels.get(self.fold(name))

    def _open_query(self, nick: str, *, focus: bool = False) -> str:
        key = self.fold(nick)
        if key not in self.queries:
            self.queries[key] = nick
            self._emit(BufferOpened(nick, "query", focus))
        elif focus:
            self._emit(BufferOpened(self.queries[key], "query", True))
        return self.queries[key]

    def buffer_of(self, name: str) -> str:
        """The buffer *name* is shown in, as it is named: a channel's or query's own spelling, ``""`` else."""
        if not name:
            return ""
        found = self.channel(name)
        if found is not None:
            return found.name
        return self.queries.get(self.fold(name), "")

    def close_buffer(self, name: str, reason: str = "") -> None:
        """*name*'s buffer closed: a joined channel parted first."""
        found = self.channel(name)
        if found is not None:
            if found.joined and self.registered:
                self.send(compose("PART", found.name, reason) if reason else compose("PART", found.name))
            del self.channels[self.fold(name)]
            self._emit(BufferClosed(found.name))
        elif self.fold(name) in self.queries:
            self._emit(BufferClosed(self.queries.pop(self.fold(name))))

    def _is_me(self, nick: str) -> bool:
        return self.support.same(nick, self.nick)

    def _highlighted(self, text: str) -> bool:
        if self._pattern is None:
            words = [self.nick, *self.highlights]
            self._pattern = re.compile("|".join(rf"(?<![\w\[\]\\`^{{}}|-]){re.escape(word)}(?![\w\[\]\\`^{{}}|-])"
                                                for word in words if word), re.IGNORECASE)
        return bool(self._pattern.pattern) and self._pattern.search(strip(text)) is not None

    # -- what the user typed ------------------------------------------------------------------------

    def do(self, action: typed.Action, buffer: str = "") -> bool:
        """*action* typed in *buffer* carried out; False when it is the window's to do (clear, close, DCC)."""
        if isinstance(action, typed.Problem):
            self._line(buffer, "error", action.text)
            return True
        if isinstance(action, (typed.Clear, typed.Dcc)):
            return False
        if isinstance(action, typed.Close):
            if buffer:
                self.close_buffer(buffer, action.reason)
            return bool(buffer)
        if isinstance(action, typed.Query):
            self._open_query(action.nick, focus=True)
            if action.text:
                self.do(typed.Say(action.nick, action.text), action.nick)
            return True
        if not self.registered:
            if isinstance(action, typed.Nick):
                self.nick = action.nick
                self._emit(StateChanged())
                return True
            if isinstance(action, typed.Quit):
                self._quitting = True
                asyncio.get_running_loop().create_task(self.stop(action.reason))
                return True
            self._line(buffer, "error", tr("Not connected"))
            return True
        if isinstance(action, typed.Say):
            self._say(action.target, action.text, buffer, action=action.action)
        elif isinstance(action, typed.Notice):
            for piece in split_text(action.text, self._room("NOTICE", action.target)):
                self.send(compose("NOTICE", action.target, piece))
            self._line(self.buffer_of(action.target) or buffer, "notice", action.text, nick=self.nick, own=True)
        elif isinstance(action, typed.Ctcp):
            self.send(compose("PRIVMSG", action.target, ctcp_message(action.command, action.argument)))
            self._line(buffer, "ctcp", tr("CTCP {command} sent to {nick}").format(command=action.command,
                                                                                  nick=action.target))
        elif isinstance(action, typed.Join):
            self.send(compose("JOIN", ",".join(action.channels), *((",".join(action.keys),) if action.keys else ())))
            self._focus_on_join = {self.fold(name) for name in action.channels}
        elif isinstance(action, typed.Part):
            self.send(compose("PART", action.channel, *((action.reason,) if action.reason else ())))
        elif isinstance(action, typed.Nick):
            self.send(compose("NICK", action.nick))
        elif isinstance(action, typed.Topic):
            self.send(compose("TOPIC", action.channel, *(() if action.text is None else (action.text,))))
        elif isinstance(action, typed.Kick):
            self.send(compose("KICK", action.channel, action.nick, *((action.reason,) if action.reason else ())))
        elif isinstance(action, typed.Ban):
            self.send(compose("MODE", action.channel, "+b", action.mask))
            if action.kick:
                nick = action.mask.split("!", 1)[0]
                self.send(compose("KICK", action.channel, nick, *((action.reason,) if action.reason else ())))
        elif isinstance(action, typed.Mode):
            self.send(compose("MODE", action.target, *action.modes))
        elif isinstance(action, typed.Invite):
            self.send(compose("INVITE", action.nick, action.channel))
        elif isinstance(action, typed.Whois):
            self.send(compose("WHOIS", action.nick))
        elif isinstance(action, typed.Names):
            self.send(compose("NAMES", action.channel))
        elif isinstance(action, typed.Away):
            self.send(compose("AWAY", action.text) if action.text else compose("AWAY"))
        elif isinstance(action, typed.List):
            self.send(compose("LIST", action.mask) if action.mask else compose("LIST"))
        elif isinstance(action, typed.Raw):
            if any(char in action.line for char in "\r\n\0"):
                self._line(buffer, "error", tr("A line break can not be sent"))
            else:
                self.send(action.line)
        elif isinstance(action, typed.Quit):
            self._quitting = True
            asyncio.get_running_loop().create_task(self.stop(action.reason))
        return True

    def _room(self, command: str, target: str) -> int:
        """How many bytes of text fit in one *command* to *target*, as the server relays it with our source."""
        source = len(f":{self.nick}!{self.network.user or self.nick}@") + 64
        return 510 - source - len(f"{command} {target} :".encode("utf-8"))

    def _say(self, target: str, text: str, buffer: str, *, action: bool = False) -> None:
        room = self._room("PRIVMSG", target) - (len(ctcp_message("ACTION")) + 1 if action else 0)
        for piece in split_text(text, room):
            self.send(compose("PRIVMSG", target, ctcp_message("ACTION", piece) if action else piece))
        shown = self.buffer_of(target)
        if not shown and not self.support.is_channel(target):
            shown = self._open_query(target)
        if shown:
            self._line(shown, "action" if action else "message", text, nick=self.nick, own=True)
        else:
            self._line(buffer, "message", tr("-> {target}: {text}").format(target=target, text=text),
                       nick=self.nick, own=True)

    # -- what the server says -----------------------------------------------------------------------

    def _handle(self, message: Message) -> None:
        handler = getattr(self, "_on_" + message.command.lower(), None)
        if handler is not None:
            handler(message)
        elif message.command.isdigit():
            self._numeric(message)
        else:
            self._line("", "info", " ".join(message.params), time=_when(message))

    def _on_ping(self, message: Message) -> None:
        self._write(compose("PONG", message.param(0)))

    def _on_pong(self, message: Message) -> None:
        token = message.text
        if token.startswith("lag") and token[3:].isdigit():
            self.lag = max(0.0, time.monotonic() - int(token[3:]) / 1000)
            self._emit(StateChanged())

    def _on_error(self, message: Message) -> None:
        self._line("", "error", message.text)

    def _on_cap(self, message: Message) -> None:
        sub = message.param(1).upper()
        if sub == "LS":
            more = message.param(2) == "*"
            for item in message.text.split():
                name, _, value = item.partition("=")
                self._offered[name] = value
            if more:
                return
            wanted = [cap for cap in WANTED if cap in self._offered and (cap != "sasl" or self._sasl_ready())]
            if wanted and not self.registered:
                self._write(compose("CAP", "REQ", " ".join(wanted)))
            elif not self.registered:
                self._write(compose("CAP", "END"))
        elif sub == "ACK":
            self._caps |= set(message.text.split())
            if not self.registered:
                if "sasl" in self._caps and self._sasl_ready():
                    self._write(compose("AUTHENTICATE", self.network.sasl.upper()))
                else:
                    self._write(compose("CAP", "END"))
        elif sub == "NAK" and not self.registered:
            self._write(compose("CAP", "END"))
        elif sub == "NEW":
            for item in message.text.split():
                name, _, value = item.partition("=")
                self._offered[name] = value
        elif sub == "DEL":
            self._caps -= set(message.text.split())

    def _sasl_ready(self) -> bool:
        mechanism = self.network.sasl
        if mechanism == "plain":
            return bool(self.passwords.get("sasl"))
        return mechanism == "external" and bool(self.network.certificate)

    def _on_authenticate(self, message: Message) -> None:
        if message.param(0) != "+":
            return
        if self.network.sasl == "external":
            self._write(compose("AUTHENTICATE", "+"))
            return
        login = self.network.login()
        payload = base64.b64encode(f"{login}\0{login}\0{self.passwords.get('sasl', '')}".encode()).decode()
        for start in range(0, len(payload), 400):
            self._write(compose("AUTHENTICATE", payload[start:start + 400]))
        if len(payload) % 400 == 0:
            self._write(compose("AUTHENTICATE", "+"))

    def _sasl_done(self, message: Message, failed: bool) -> None:
        if failed:
            self._line("", "error", tr("SASL login failed: {why}").format(why=message.text))
        if not self.registered:
            self._write(compose("CAP", "END"))

    def _welcome(self, message: Message) -> None:
        self.registered = True
        self.nick = message.param(0) or self.nick
        self.server_name = message.nick
        self._pattern = None
        self._line("", "info", message.text, time=_when(message))
        self._emit(StateChanged())
        password = self.passwords.get("nickserv")
        if self.network.nickserv and password:
            self.send(compose("PRIVMSG", "NickServ", f"IDENTIFY {self.network.login()} {password}"))
        for line in self.network.commands:
            action = typed.parse_input(line, "", self.support.chantypes)
            if action is not None:
                self.do(action, "")
        joins = [entry.split(None, 1) for entry in self.network.autojoin if entry.strip()]
        known = {self.fold(name) for name, *_ in joins}
        joins += [[channel.name] for key, channel in self.channels.items() if key not in known]
        for entry in joins:
            self.send(compose("JOIN", *entry))

    def _nick_taken(self, message: Message) -> None:
        if self.registered:
            self._line("", "error", message.text + (": " + message.param(1) if message.param(1) else ""))
            return
        alternates = self.network.alternates
        if self._nicks_tried < len(alternates):
            self.nick = alternates[self._nicks_tried]
        else:
            self.nick = self.nick + "_"
        self._nicks_tried += 1
        self._write(compose("NICK", self.nick))

    def _numeric(self, message: Message) -> None:
        code = int(message.command)
        when = _when(message)
        if code == 1:
            self._welcome(message)
        elif code == 5:
            self.support.update(message.params)
        elif code in (432, 433, 436, 437):
            self._nick_taken(message)
        elif code == 903:
            self._line("", "info", message.text, time=when)
            self._sasl_done(message, False)
        elif code in (902, 904, 905, 906, 908):
            self._sasl_done(message, True)
        elif code == 907:
            self._sasl_done(message, False)
        elif code == 900:
            self._line("", "info", message.text, time=when)
        elif code == 332:
            channel = self.channel(message.param(1))
            if channel is not None:
                channel.topic = message.text
                self._line(channel.name, "topic", tr("Topic: {text}").format(text=message.text), time=when)
                self._emit(TopicChanged(channel.name))
        elif code == 333:
            channel = self.channel(message.param(1))
            if channel is not None:
                channel.topic_by = message.param(2).split("!", 1)[0]
                self._emit(TopicChanged(channel.name))
        elif code == 353:
            channel = self.channel(message.param(2))
            if channel is not None:
                gathered = channel.names if channel.names is not None else {}
                for entry in message.text.split():
                    marks, nick = self.support.split_prefixes(entry)
                    nick = nick.split("!", 1)[0]
                    if nick:
                        gathered[self.fold(nick)] = Member(nick, self._ordered(marks))
                channel.names = gathered
            else:
                self._line("", "info", f"{message.param(2)}: {message.text}", time=when)
        elif code == 366:
            channel = self.channel(message.param(1))
            if channel is not None and channel.names is not None:
                channel.members, channel.names = channel.names, None
                self._emit(MembersChanged(channel.name))
        elif code == 324:
            channel = self.channel(message.param(1))
            if channel is not None:
                channel.modes = " ".join(message.params[2:])
                self._line(channel.name, "mode", tr("Modes: {modes}").format(modes=channel.modes), time=when)
        elif code == 301:
            nick = message.param(1)
            self._line(self.buffer_of(nick), "info", tr("{nick} is away: {text}").format(nick=nick,
                                                                                      text=message.text), time=when)
        elif code == 322:
            users = message.param(2)
            self._emit(ListEntry(message.param(1), int(users) if users.isdigit() else 0, strip(message.text)))
        elif code == 323:
            self._emit(ListEntry(done=True))
        elif code == 321:
            pass
        elif code in (305, 306):  # back, away: the server's word on it
            self.away = code == 306
            self._line("", "info", message.text, time=when)
            self._emit(StateChanged())
        else:
            params = message.params[1:] if message.params and self._is_me(message.param(0)) else message.params
            kind = "error" if 400 <= code < 600 else "info"
            self._line("", kind, " ".join(params), time=when)

    def _ordered(self, marks: str) -> str:
        """*marks* highest first, each once."""
        order = self.support.prefix_marks
        return "".join(mark for mark in order if mark in marks)

    def _on_join(self, message: Message) -> None:
        name = message.param(0)
        when = _when(message)
        key = self.fold(name)
        if self._is_me(message.nick):
            channel = self.channels.get(key)
            if channel is None:
                channel = self.channels[key] = Channel(name)
                self._emit(BufferOpened(name, "channel", key in self._focus_on_join))
            channel.joined, channel.members, channel.names = True, {}, None
            self._focus_on_join = self._focus_on_join - {key}
            self._line(channel.name, "join", tr("You have joined {channel}").format(channel=channel.name), time=when)
            self._emit(MembersChanged(channel.name))
            return
        channel = self.channels.get(key)
        if channel is None:
            return
        channel.members[self.fold(message.nick)] = Member(message.nick)
        who = f"{message.source.user}@{message.source.host}" if message.source and message.source.host else ""
        self._line(channel.name, "join", tr("{nick} ({who}) has joined").format(nick=message.nick, who=who)
                   if who else tr("{nick} has joined").format(nick=message.nick), nick=message.nick, time=when)
        self._emit(MembersChanged(channel.name))

    def _on_part(self, message: Message) -> None:
        channel = self.channel(message.param(0))
        if channel is None:
            return
        reason = message.param(1)
        if self._is_me(message.nick):
            channel.joined, channel.members = False, {}
            self._line(channel.name, "part", tr("You have left {channel}").format(channel=channel.name),
                       time=_when(message))
        else:
            channel.members.pop(self.fold(message.nick), None)
            text = tr("{nick} has left").format(nick=message.nick)
            self._line(channel.name, "part", f"{text} ({reason})" if reason else text, nick=message.nick,
                       time=_when(message))
        self._emit(MembersChanged(channel.name))

    def _on_kick(self, message: Message) -> None:
        channel = self.channel(message.param(0))
        if channel is None:
            return
        target, reason = message.param(1), message.param(2)
        if self._is_me(target):
            channel.joined, channel.members = False, {}
            self._line(channel.name, "kick", tr("You were kicked by {nick} ({reason})").format(
                nick=message.nick, reason=reason), nick=message.nick, highlight=True, time=_when(message))
        else:
            channel.members.pop(self.fold(target), None)
            self._line(channel.name, "kick", tr("{target} was kicked by {nick} ({reason})").format(
                target=target, nick=message.nick, reason=reason), nick=message.nick, time=_when(message))
        self._emit(MembersChanged(channel.name))

    def _on_quit(self, message: Message) -> None:
        key = self.fold(message.nick)
        reason = message.text
        text = tr("{nick} has quit").format(nick=message.nick) + (f" ({reason})" if reason else "")
        for channel in self.channels.values():
            if channel.members.pop(key, None) is not None:
                self._line(channel.name, "quit", text, nick=message.nick, time=_when(message))
                self._emit(MembersChanged(channel.name))
        if key in self.queries:
            self._line(self.queries[key], "quit", text, nick=message.nick, time=_when(message))

    def _on_nick(self, message: Message) -> None:
        old, new = message.nick, message.param(0)
        old_key, new_key = self.fold(old), self.fold(new)
        mine = self._is_me(old)
        if mine:
            self.nick = new
            self._pattern = None
            text = tr("You are now known as {nick}").format(nick=new)
            self._line("", "nick", text, time=_when(message))
            self._emit(StateChanged())
        else:
            text = tr("{old} is now known as {new}").format(old=old, new=new)
        for channel in self.channels.values():
            member = channel.members.pop(old_key, None)
            if member is not None:
                member.nick = new
                channel.members[new_key] = member
                self._line(channel.name, "nick", text, nick=new, time=_when(message))
                self._emit(MembersChanged(channel.name))
        if old_key in self.queries and not mine:
            del self.queries[old_key]
            self.queries[new_key] = new
            self._emit(BufferRenamed(old, new))
            self._line(new, "nick", text, nick=new, time=_when(message))

    def _on_topic(self, message: Message) -> None:
        channel = self.channel(message.param(0))
        if channel is None:
            return
        channel.topic, channel.topic_by = message.text, message.nick
        self._line(channel.name, "topic", tr("{nick} changed the topic to: {text}").format(
            nick=message.nick, text=message.text), nick=message.nick, time=_when(message))
        self._emit(TopicChanged(channel.name))

    def _on_mode(self, message: Message) -> None:
        target = message.param(0)
        changes = " ".join(message.params[1:])
        channel = self.channel(target)
        if channel is None:
            self._line("", "mode", tr("{nick} sets mode {modes}").format(nick=message.nick or target,
                                                                         modes=changes), time=_when(message))
            return
        arguments = list(message.params[2:])
        adding = True
        changed = False
        for letter in message.param(1):
            if letter in "+-":
                adding = letter == "+"
                continue
            argument = arguments.pop(0) if self.support.takes_parameter(letter, adding) and arguments else ""
            mark = self.support.mode_mark(letter)
            if mark and argument:
                member = channel.members.get(self.fold(argument))
                if member is not None:
                    member.marks = self._ordered(member.marks + mark if adding else member.marks.replace(mark, ""))
                    changed = True
        self._line(channel.name, "mode", tr("{nick} sets mode {modes}").format(nick=message.nick, modes=changes),
                   nick=message.nick, time=_when(message))
        if changed:
            self._emit(MembersChanged(channel.name))

    def _on_away(self, message: Message) -> None:
        key = self.fold(message.nick)
        for channel in self.channels.values():
            member = channel.members.get(key)
            if member is not None:
                member.away = bool(message.params)
                self._emit(MembersChanged(channel.name))

    def _on_invite(self, message: Message) -> None:
        self._line("", "info", tr("{nick} invites you to {channel}").format(nick=message.nick,
                                                                            channel=message.param(1)),
                   highlight=True, time=_when(message))

    def _on_privmsg(self, message: Message) -> None:
        target, text, nick = message.param(0), message.text, message.nick
        when = _when(message)
        query = ctcp(text)
        if query is not None and query[0] != "ACTION":
            self._ctcp_query(nick, query[0], query[1], when)
            return
        action = query is not None
        body = query[1] if query is not None else text
        if self.support.is_channel(target):
            channel = self.channel(target)
            buffer = channel.name if channel is not None else target
            mine = self._is_me(nick)
            self._line(buffer, "action" if action else "message", body, nick=nick, own=mine,
                       highlight=not mine and self._highlighted(body), time=when)
            return
        if message.source is None or not (message.source.user or message.source.host):
            self._line("", "message", body, nick=nick, time=when)  # the server's own, not a person's
            return
        buffer = self._open_query(nick)
        self._line(buffer, "action" if action else "message", body, nick=nick, highlight=True, time=when)

    def _ctcp_query(self, nick: str, command: str, argument: str, when: datetime) -> None:
        if command == "DCC":
            self._emit(DccOffer(nick, argument))
            return
        replies = {"VERSION": VERSION, "PING": argument, "TIME": datetime.now().astimezone().strftime("%c"),
                   "CLIENTINFO": "ACTION CLIENTINFO DCC PING TIME VERSION"}
        if command in replies:
            self.send(compose("NOTICE", nick, ctcp_message(command, replies[command])))
        self._line("", "ctcp", tr("{nick} asked for CTCP {command}").format(nick=nick, command=command),
                   nick=nick, time=when)

    def _on_notice(self, message: Message) -> None:
        target, text, nick = message.param(0), message.text, message.nick
        when = _when(message)
        reply = ctcp(text)
        if reply is not None:
            self._line("", "ctcp", tr("CTCP {command} reply from {nick}: {text}").format(
                command=reply[0], nick=nick, text=reply[1]), nick=nick, time=when)
            return
        if self.support.is_channel(target):
            self._line(self.buffer_of(target) or target, "notice", text, nick=nick, time=when)
            return
        from_server = not self.registered or message.source is None or not message.source.user
        buffer = "" if from_server else self.buffer_of(nick)
        self._line(buffer, "notice", text, nick=nick, time=when)

    def _on_chghost(self, message: Message) -> None:
        pass

    def _on_account(self, message: Message) -> None:
        pass
