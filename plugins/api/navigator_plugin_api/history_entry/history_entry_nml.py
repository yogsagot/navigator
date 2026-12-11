# navml: generated
"""Generated from ``history_entry.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # history_entry.nml:1

__navml_component__ = "HistoryEntry"

__all__ = ["HistoryEntry"]


class HistoryEntry(Model):    # history_entry.nml:7
    """A request the API client sent, and what came back (not DN's): newest first

    in *History*, the oldest dropped past ``[plugin_api] history_limit``.  The
    request as ``.bru`` text with its variables as written, so it can be opened
    and sent again; the URL and headers as they went out, resolved.
    """

    #: The document this class was generated from.
    __navml_source__ = "history_entry.nml"
    __table__ = "plugin_api_history"
    __fields__ = (
        _Field("sent", float, 0.0),    # history_entry.nml:10
        _Field("collection", str, ''),    # history_entry.nml:12
        _Field("path", str, ''),    # history_entry.nml:14
        _Field("name", str, ''),    # history_entry.nml:16
        _Field("method", str, ''),    # history_entry.nml:18
        _Field("url", str, ''),    # history_entry.nml:20
        _Field("request", str, ''),    # history_entry.nml:22
        _Field("status", int, 0),    # history_entry.nml:24
        _Field("reason", str, ''),    # history_entry.nml:26
        _Field("elapsed", float, 0.0),    # history_entry.nml:28
        _Field("headers", str, ''),    # history_entry.nml:30
        _Field("body", bytes, b''),    # history_entry.nml:32
    )
    __indexes__ = (
        _Index("by_sent", ('sent',)),    # history_entry.nml:33
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_api_history" ("id" INTEGER PRIMARY KEY, "sent" REAL NOT NULL DEFAULT 0.0, "collection" TEXT NOT NULL DEFAULT \'\', "path" TEXT NOT NULL DEFAULT \'\', "name" TEXT NOT NULL DEFAULT \'\', "method" TEXT NOT NULL DEFAULT \'\', "url" TEXT NOT NULL DEFAULT \'\', "request" TEXT NOT NULL DEFAULT \'\', "status" INTEGER NOT NULL DEFAULT 0, "reason" TEXT NOT NULL DEFAULT \'\', "elapsed" REAL NOT NULL DEFAULT 0.0, "headers" TEXT NOT NULL DEFAULT \'\', "body" BLOB NOT NULL DEFAULT X\'\')',
        'CREATE INDEX "plugin_api_history_by_sent" ON "plugin_api_history" ("sent")',
    )
    __schema__ = "23ca91e71fa97c2b"

    id: int | None

    #: When it was sent, by ``time.time()``.
    sent: float    # history_entry.nml:10

    #: The collection's folder, "" for a request outside one.
    collection: str    # history_entry.nml:12

    #: The ``.bru`` file it was sent from, "" for one never saved.
    path: str    # history_entry.nml:14

    #: Its name, as its ``meta`` says.
    name: str    # history_entry.nml:16

    #: ``GET``, ``POST``...
    method: str    # history_entry.nml:18

    #: The URL as sent, variables filled in.
    url: str    # history_entry.nml:20

    #: The request as ``.bru`` text, as written.
    request: str    # history_entry.nml:22

    #: The status code, 0 for a request that got no answer.
    status: int    # history_entry.nml:24

    #: The reason phrase, or why there was no answer.
    reason: str    # history_entry.nml:26

    #: Seconds from sending to the last byte read.
    elapsed: float    # history_entry.nml:28

    #: The response's headers as JSON pairs.
    headers: str    # history_entry.nml:30

    #: The response's body, as much of it as was kept.
    body: bytes    # history_entry.nml:32
