# navml: generated
"""Generated from ``reversi_record.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # reversi_record.nml:1

__navml_component__ = "ReversiRecord"

__all__ = ["ReversiRecord"]


class ReversiRecord(Model):    # reversi_record.nml:4
    """The games played against the computer at one strength: won, lost, drawn."""

    #: The document this class was generated from.
    __navml_source__ = "reversi_record.nml"
    __table__ = "plugin_reversi_record"
    __fields__ = (
        _Field("kind", str, ''),    # reversi_record.nml:7
        _Field("wins", int, 0),    # reversi_record.nml:8
        _Field("losses", int, 0),    # reversi_record.nml:9
        _Field("draws", int, 0),    # reversi_record.nml:10
    )
    __indexes__ = (
        _Index("by_kind", ('kind',), unique=True),    # reversi_record.nml:11
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_reversi_record" ("id" INTEGER PRIMARY KEY, "kind" TEXT NOT NULL DEFAULT \'\', "wins" INTEGER NOT NULL DEFAULT 0, "losses" INTEGER NOT NULL DEFAULT 0, "draws" INTEGER NOT NULL DEFAULT 0)',
        'CREATE UNIQUE INDEX "plugin_reversi_record_by_kind" ON "plugin_reversi_record" ("kind")',
    )
    __schema__ = "570742ab878ae81c"

    id: int | None

    #: ``easy``, ``normal`` or ``strong``.
    kind: str    # reversi_record.nml:7
    wins: int    # reversi_record.nml:8
    losses: int    # reversi_record.nml:9
    draws: int    # reversi_record.nml:10
