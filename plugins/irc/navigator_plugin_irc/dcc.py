"""DCC: files sent and received directly between two clients, and chats outside the server.

An offer is a CTCP: ``DCC SEND <file> <ip> <port> <size> [token]`` -- the
address the sender listens on, an IPv4 address as one number (or dotted, or
IPv6); port 0 with a token is *passive* (reverse) DCC: the sender can not
listen, so the receiver does and answers with its own address and the token.
``DCC RESUME``/``DCC ACCEPT`` agree on where a partial file goes on, ``DCC
CHAT chat <ip> <port>`` offers a line-by-line chat.

A transfer (:class:`Transfer`) runs on a thread of its own with a blocking
socket, as the disk must stay off the loop: the window reads its plain
fields (bytes done, state) and sets its stop flag, nothing else.  Receiving
acknowledges each chunk with the four-byte count received so far, as DCC asks;
sending waits for the last acknowledgement before it calls the file sent.

A chat (:class:`Chat`) is lines on an ``asyncio`` stream, on the loop: no disk.
"""

from __future__ import annotations

import asyncio
import ipaddress
import shlex
import socket
import struct
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

__all__ = ["Chat", "Offer", "Transfer", "accept_text", "address_number", "chat_text", "parse_offer", "resume_text",
           "send_text"]

#: How much is read or sent at once.
CHUNK = 64 * 1024
#: How long a listening sender waits for the receiver, and a receiver for the data, in seconds.
WAIT = 120.0


@dataclass(frozen=True)
class Offer:
    """A DCC CTCP from *nick*: ``send`` (a file), ``chat``, ``resume`` or ``accept``."""

    kind: str
    nick: str
    filename: str = ""
    host: str = ""
    port: int = 0
    size: int = 0
    token: str = ""
    #: RESUME's and ACCEPT's position.
    position: int = 0

    @property
    def passive(self) -> bool:
        return self.kind == "send" and self.port == 0 and bool(self.token)


def _host(text: str) -> str:
    """An offer's address as text: a number (IPv4, as DCC has always sent it), else as written."""
    if text.isdigit():
        return str(ipaddress.IPv4Address(int(text) & 0xFFFFFFFF))
    return str(ipaddress.ip_address(text))


def address_number(host: str) -> str:
    """*host* as an offer writes it: an IPv4 address as one number, an IPv6 one as it is."""
    address = ipaddress.ip_address(host)
    return str(int(address)) if address.version == 4 else str(address)


def _quoted(filename: str) -> str:
    return f'"{filename}"' if " " in filename else filename


def parse_offer(nick: str, argument: str) -> Offer | None:
    """A DCC CTCP's argument (``SEND file.txt 2130706433 5000 12``) as an :class:`Offer`; None when it is not
    one this client knows."""
    try:
        words = shlex.split(argument)
    except ValueError:
        words = argument.split()
    if not words:
        return None
    kind = words[0].lower()
    try:
        if kind == "send" and len(words) >= 4:
            size = int(words[4]) if len(words) > 4 and words[4].isdigit() else 0
            token = words[5] if len(words) > 5 else ""
            return Offer("send", nick, Path(words[1]).name or "file", _host(words[2]), int(words[3]), size, token)
        if kind == "chat" and len(words) >= 4:
            return Offer("chat", nick, "", _host(words[2]), int(words[3]))
        if kind in ("resume", "accept") and len(words) >= 4:
            token = words[4] if len(words) > 4 else ""
            return Offer(kind, nick, Path(words[1]).name, "", int(words[2]), 0, token, int(words[3]))
    except ValueError:
        return None
    return None


def send_text(filename: str, host: str, port: int, size: int, token: str = "") -> str:
    """The argument of a ``DCC SEND`` offer."""
    return " ".join(["SEND", _quoted(filename), address_number(host), str(port), str(size), *([token] if token
                                                                                              else [])])


def chat_text(host: str, port: int) -> str:
    return f"CHAT chat {address_number(host)} {port}"


def resume_text(filename: str, port: int, position: int, token: str = "") -> str:
    return " ".join(["RESUME", _quoted(filename), str(port), str(position), *([token] if token else [])])


def accept_text(filename: str, port: int, position: int, token: str = "") -> str:
    return " ".join(["ACCEPT", _quoted(filename), str(port), str(position), *([token] if token else [])])


def listen(host: str = "", ports: tuple[int, int] | None = None) -> socket.socket:
    """A socket listening on a port of *ports* (any free one without), for one peer."""
    family = socket.AF_INET6 if ":" in host else socket.AF_INET
    candidates = range(ports[0], ports[1] + 1) if ports else [0]
    error: OSError | None = None
    for port in candidates:
        server = socket.socket(family, socket.SOCK_STREAM)
        try:
            server.bind(("", port))
            server.listen(1)
            server.settimeout(1.0)
            return server
        except OSError as failure:
            server.close()
            error = failure
    raise error or OSError("no port to listen on")


@dataclass
class Transfer:
    """One file going one way.  The thread writes the fields; the window reads them."""

    direction: str
    nick: str
    filename: str
    path: Path
    size: int = 0
    #: Where it started: a resumed file's length before.
    offset: int = 0
    done: int = 0
    state: str = "waiting"
    error: str = ""
    started: float = field(default_factory=time.monotonic)
    stop: threading.Event = field(default_factory=threading.Event)
    #: For sending: the socket listening for the receiver, and its port.
    listener: socket.socket | None = None
    port: int = 0
    token: str = ""

    @property
    def finished(self) -> bool:
        return self.state in ("done", "failed", "cancelled")

    @property
    def fraction(self) -> float:
        return min(1.0, self.done / self.size) if self.size else 0.0

    def speed(self) -> float:
        """Bytes a second since it started."""
        seconds = max(0.001, time.monotonic() - self.started)
        return max(0, self.done - self.offset) / seconds

    def cancel(self) -> None:
        self.stop.set()

    def _ended(self, state: str, error: str = "") -> None:
        if not self.finished:
            self.state, self.error = state, error

    # -- receiving -----------------------------------------------------------------------------

    def receive_from(self, host: str, port: int) -> None:
        """Connect to the sender and receive (on this thread)."""
        try:
            self.state = "connecting"
            with socket.create_connection((host, port), timeout=30) as peer:
                self._receive(peer)
        except OSError as error:
            self._ended("cancelled" if self.stop.is_set() else "failed", error.strerror or str(error))

    def receive_listening(self) -> None:
        """Wait for a passive sender on :attr:`listener`, then receive (on this thread)."""
        assert self.listener is not None
        try:
            peer = self._accept()
            if peer is not None:
                with peer:
                    self._receive(peer)
        except OSError as error:
            self._ended("cancelled" if self.stop.is_set() else "failed", error.strerror or str(error))
        finally:
            self.listener.close()

    def _receive(self, peer: socket.socket) -> None:
        self.state, self.started, self.done = "running", time.monotonic(), self.offset
        peer.settimeout(1.0)
        quiet = 0.0
        with self.path.open("ab" if self.offset else "wb") as out:
            while not self.stop.is_set() and (not self.size or self.done < self.size):
                try:
                    data = peer.recv(CHUNK)
                except TimeoutError:
                    quiet += 1.0
                    if quiet >= WAIT:
                        raise OSError("the sender went quiet") from None
                    continue
                if not data:
                    break
                quiet = 0.0
                out.write(data)
                self.done += len(data)
                peer.sendall(struct.pack("!I", self.done & 0xFFFFFFFF))
        if self.stop.is_set():
            self._ended("cancelled")
        elif self.size and self.done < self.size:
            self._ended("failed", "the sender stopped at {done} of {size} bytes".format(done=self.done,
                                                                                       size=self.size))
        else:
            self._ended("done")

    # -- sending -------------------------------------------------------------------------------

    def _accept(self) -> socket.socket | None:
        assert self.listener is not None
        waited = 0.0
        while not self.stop.is_set():
            try:
                peer, _ = self.listener.accept()
                return peer
            except TimeoutError:
                waited += 1.0
                if waited >= WAIT:
                    self._ended("failed", "no one came for it")
                    return None
        self._ended("cancelled")
        return None

    def send_listening(self) -> None:
        """Wait for the receiver on :attr:`listener`, then send (on this thread)."""
        assert self.listener is not None
        try:
            peer = self._accept()
            if peer is not None:
                with peer:
                    self._send(peer)
        except OSError as error:
            self._ended("cancelled" if self.stop.is_set() else "failed", error.strerror or str(error))
        finally:
            self.listener.close()

    def send_to(self, host: str, port: int) -> None:
        """Connect to a passive receiver and send (on this thread)."""
        try:
            with socket.create_connection((host, port), timeout=30) as peer:
                self._send(peer)
        except OSError as error:
            self._ended("cancelled" if self.stop.is_set() else "failed", error.strerror or str(error))

    def _send(self, peer: socket.socket) -> None:
        self.state, self.started, self.done = "running", time.monotonic(), self.offset
        peer.settimeout(WAIT)
        with self.path.open("rb") as source:
            source.seek(self.offset)
            while not self.stop.is_set():
                data = source.read(CHUNK)
                if not data:
                    break
                peer.sendall(data)
                self.done += len(data)
        if self.stop.is_set():
            self._ended("cancelled")
            return
        # The receiver's count of what it has, until it is all of it (or it hangs up, having it all).
        wanted = self.done & 0xFFFFFFFF
        pending = b""
        peer.settimeout(10.0)
        try:
            while True:
                data = peer.recv(64)
                if not data:
                    break
                pending += data
                counts = [struct.unpack("!I", pending[at:at + 4])[0] for at in range(0, len(pending) - 3, 4)]
                pending = pending[len(counts) * 4:]
                if wanted in counts:
                    break
        except TimeoutError:
            pass
        self._ended("done")


class Chat:
    """A DCC chat: lines both ways on a stream, on the loop.  *on_line* hears each line read, *on_end* the end."""

    def __init__(self, nick: str, on_line: Callable[[str], None], on_end: Callable[[str], None]) -> None:
        self.nick = nick
        self.on_line = on_line
        self.on_end = on_end
        self._writer: asyncio.StreamWriter | None = None
        self._task: asyncio.Task | None = None
        self._server: asyncio.Server | None = None

    @property
    def connected(self) -> bool:
        return self._writer is not None

    async def connect(self, host: str, port: int) -> None:
        reader, writer = await asyncio.wait_for(asyncio.open_connection(host, port), 30)
        self._start(reader, writer)

    async def listen(self, ports: tuple[int, int] | None = None, address: str = "") -> int:
        """Listening for the peer, on the family of *address* (the one the offer names); the port to offer.
        One family: listening on every one makes a socket each, on ports of their own."""
        host = "::" if ":" in address else "0.0.0.0"
        candidates = range(ports[0], ports[1] + 1) if ports else [0]
        error: OSError | None = None
        for port in candidates:
            try:
                self._server = await asyncio.start_server(self._arrived, host, port)
                break
            except OSError as failure:
                error = failure
        if self._server is None:
            raise error or OSError("no port to listen on")
        return self._server.sockets[0].getsockname()[1]

    async def _arrived(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        if self._writer is not None:
            writer.close()
            return
        if self._server is not None:
            self._server.close()
        self._start(reader, writer)

    def _start(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        self._writer = writer
        self._task = asyncio.get_running_loop().create_task(self._read(reader))

    async def _read(self, reader: asyncio.StreamReader) -> None:
        why = ""
        try:
            while True:
                raw = await reader.readline()
                if not raw:
                    break
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError:
                    text = raw.decode("latin-1")
                self.on_line(text.rstrip("\r\n"))
        except (OSError, ValueError) as error:
            why = str(error)
        self._writer = None
        self.on_end(why)

    def send(self, text: str) -> None:
        if self._writer is not None:
            self._writer.write(text.encode("utf-8") + b"\n")

    async def close(self) -> None:
        if self._server is not None:
            self._server.close()
        writer, self._writer = self._writer, None
        if writer is not None:
            writer.close()
        task, self._task = self._task, None
        if task is not None and task is not asyncio.current_task():
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
