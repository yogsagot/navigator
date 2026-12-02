"""The language servers running: one for each command and project root.

:func:`client_for` starts one the first time a text wants it, and every
text after with the same command in the same project shares it.  One with no
text open any more is stopped :data:`IDLE_SECONDS` later, unless a text comes
back first.  A server that could not start stays in the list, failed, so it is
not tried -- and its failure is not said -- again for every file
(:func:`first_failure`); Navigator's exit stops all of them (:func:`shutdown`).
"""

from __future__ import annotations

import asyncio
import contextlib
from pathlib import Path

from navigator.lib.editor.lsp.client import LanguageClient
from navigator.lib.editor.lsp.config import ServerSpec

#: Seconds a server with no text open is kept, for the next file it serves.
IDLE_SECONDS = 60.0

#: Every server started, by command and root, failed ones included.
CLIENTS: dict[tuple[tuple[str, ...], str], LanguageClient] = {}

_idle: dict[LanguageClient, asyncio.TimerHandle] = {}
_said: set[tuple[str, ...]] = set()


def client_for(spec: ServerSpec, root: Path) -> LanguageClient:
    """The server for *spec* in the project at *root*, started if it is not running."""
    key = (spec.command, str(root))
    client = CLIENTS.get(key)
    if client is None or client.state == "stopped":
        client = LanguageClient(spec, root)
        CLIENTS[key] = client
        client.start()
    timer = _idle.pop(client, None)
    if timer is not None:
        timer.cancel()
    return client


def first_failure(client: LanguageClient) -> bool:
    """Whether *client*'s command failing is news: True the first time only."""
    if client.spec.command in _said:
        return False
    _said.add(client.spec.command)
    return True


def released(client: LanguageClient) -> None:
    """A text left *client*: with none left, it is stopped after a while."""
    if client.documents or client.state not in ("starting", "ready") or client in _idle:
        return
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        return

    def stop() -> None:
        _idle.pop(client, None)
        if not client.documents:
            loop.create_task(client.stop())

    _idle[client] = loop.call_later(IDLE_SECONDS, stop)


async def shutdown() -> None:
    """Every server stopped: Navigator is leaving."""
    for timer in _idle.values():
        timer.cancel()
    _idle.clear()
    clients = [client for client in CLIENTS.values() if client.state in ("starting", "ready")]
    CLIENTS.clear()
    if clients:
        with contextlib.suppress(Exception):
            await asyncio.gather(*(client.stop() for client in clients), return_exceptions=True)


def forget() -> None:
    """Drop every record without stopping anything: for tests, between them."""
    for timer in _idle.values():
        timer.cancel()
    _idle.clear()
    CLIENTS.clear()
    _said.clear()
