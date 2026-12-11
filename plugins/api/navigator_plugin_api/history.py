"""What the API client sent and got back: :class:`HistoryEntry` rows in Navigator's database.

:func:`record` keeps one -- the request as ``.bru`` text with its variables as
written, the URL as sent, and the response's status, headers and body (as much
as was read) -- and drops the oldest past *limit*.  :func:`entries` lists them
newest first, :func:`request_of` and :func:`response_of` give one back as a
request to open and an answer to show.  The database is reached through the
model's class, on the loop (a row is small; the body is capped when read).
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from navigator_plugin_api import bru
from navigator_plugin_api.history_entry import HistoryEntry
from navigator_plugin_api.request import Request, from_bru, new_file
from navigator_plugin_api.send import Prepared, Response


def record(request: Request, prepared: Prepared, response: Response | None, *, path: Path | None = None,
           error: str = "", limit: int = 500, text: str | None = None) -> HistoryEntry:
    """*request*, sent as *prepared*, kept with its *response* -- or, with none,
    the *error* that stopped it -- and the history cut to *limit* entries.
    *text*: the request's ``.bru`` text, when it was read from one."""
    entry = HistoryEntry.create(
        sent=time.time(),
        collection=str(prepared.root) if prepared.root is not None else "",
        path=str(path) if path is not None else "",
        name=request.name,
        method=prepared.method,
        url=prepared.url,
        request=text if text is not None else new_file(request),
        status=response.status if response is not None else 0,
        reason=response.reason if response is not None else error,
        elapsed=response.elapsed if response is not None else 0.0,
        headers=json.dumps(response.headers if response is not None else []),
        body=response.body if response is not None else b"",
    )
    prune(limit)
    return entry


def prune(limit: int) -> int:
    """The oldest entries past *limit* deleted; how many."""
    if limit <= 0:
        return 0
    stale = HistoryEntry.where().order("-sent").offset(limit).values("id")
    for key in stale:
        HistoryEntry.where(id=key).delete()
    return len(stale)


def entries(limit: int | None = None) -> list[HistoryEntry]:
    """The entries, newest first."""
    query = HistoryEntry.where().order("-sent", "-id")
    return (query.limit(limit) if limit else query).all()


def clear() -> int:
    """Every entry deleted; how many."""
    return HistoryEntry.where().delete()


def request_of(entry: HistoryEntry) -> Request:
    """The request *entry* sent, as written then."""
    return from_bru(bru.loads(entry.request), name=entry.name)


def response_of(entry: HistoryEntry) -> Response | None:
    """The answer *entry* got, or None for one that got none."""
    if entry.status == 0:
        return None
    try:
        headers = [(str(key), str(value)) for key, value in json.loads(entry.headers or "[]")]
    except (ValueError, TypeError):
        headers = []
    return Response(entry.status, entry.reason, "", headers, entry.body, False, entry.elapsed, entry.url)


__all__ = ["HistoryEntry", "clear", "entries", "prune", "record", "request_of", "response_of"]
