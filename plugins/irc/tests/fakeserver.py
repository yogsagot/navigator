"""A scripted IRC server on localhost: a test says what it sends and waits for what the client sends."""

from __future__ import annotations

import asyncio


class FakeServer:
    """Accepts clients on ``127.0.0.1``; the latest one is the one :meth:`send` and :meth:`expect` talk to."""

    def __init__(self, ssl_context=None) -> None:
        #: TLS on the server's side, when given: what a client's ``tls`` connects to.
        self.ssl_context = ssl_context
        self.port = 0
        self.clients = 0
        self.lines: list[str] = []
        #: What clients send, each line with its client's number; None when that client hung up.
        self._received: asyncio.Queue[tuple[int, str | None]] = asyncio.Queue()
        self._writer: asyncio.StreamWriter | None = None
        self._server: asyncio.Server | None = None
        self._arrived = asyncio.Event()

    async def __aenter__(self) -> FakeServer:
        self._server = await asyncio.start_server(self._client, "127.0.0.1", 0, ssl=self.ssl_context)
        self.port = self._server.sockets[0].getsockname()[1]
        return self

    async def __aexit__(self, *exc) -> None:
        await self.drop()
        assert self._server is not None
        self._server.close()
        try:  # 3.12's wait_closed waits for every connection: a test that failed left one open
            await asyncio.wait_for(self._server.wait_closed(), 1.0)
        except TimeoutError:
            pass

    async def _client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        self.clients += 1
        number = self.clients
        self._writer = writer
        self._arrived.set()
        while True:
            raw = await reader.readline()
            if not raw:
                await self._received.put((number, None))
                return
            line = raw.decode("utf-8").rstrip("\r\n")
            self.lines.append(line)
            await self._received.put((number, line))
            if line.startswith("QUIT") and writer is self._writer:
                writer.close()  # as a server does: QUIT ends the connection

    async def connection(self, number: int = 1, timeout: float = 5.0) -> None:
        """Until the *number*-th client has connected."""
        async def wait() -> None:
            while self.clients < number:
                self._arrived.clear()
                await self._arrived.wait()
        await asyncio.wait_for(wait(), timeout)

    async def expect(self, start: str, timeout: float = 5.0) -> str:
        """The next line the latest client sends starting with *start*; the ones before it, and an earlier
        client's, are passed over."""
        async def wait() -> str:
            while True:
                number, line = await self._received.get()
                if number < self.clients:
                    continue
                if line is None:
                    raise AssertionError(f"the client hung up before sending {start!r}")
                if line.startswith(start):
                    return line
        return await asyncio.wait_for(wait(), timeout)

    async def silent(self, start: str, seconds: float) -> None:
        """Nothing starting with *start* sent for *seconds*."""
        try:
            line = await self.expect(start, seconds)
        except TimeoutError:
            return
        raise AssertionError(f"the client sent {line!r}")

    def send(self, *lines: str) -> None:
        assert self._writer is not None
        for line in lines:
            self._writer.write(line.encode("utf-8") + b"\r\n")

    async def drop(self) -> None:
        """The client's connection closed from this side."""
        writer, self._writer = self._writer, None
        if writer is not None:
            writer.close()
            try:
                await writer.wait_closed()
            except OSError:
                pass

    async def welcome(self, nick: str = "me", *, caps: str = "") -> None:
        """Logging in as an old server does: no capability is offered, the client welcomed."""
        await self.expect("CAP LS")
        await self.expect("USER")  # NICK and USER follow CAP LS at once, before any answer
        self.send(f":irc.test CAP * LS :{caps}")
        if not caps:
            await self.expect("CAP END")
        self.send(f":irc.test 001 {nick} :Welcome to the Test network, {nick}",
                  f":irc.test 005 {nick} NETWORK=Test CHANTYPES=# PREFIX=(ov)@+ CASEMAPPING=rfc1459 "
                  ":are supported by this server")
