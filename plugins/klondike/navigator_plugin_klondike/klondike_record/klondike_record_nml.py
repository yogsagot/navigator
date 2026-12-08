# navml: generated
"""Generated from ``klondike_record.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # klondike_record.nml:1

__navml_component__ = "KlondikeRecord"

__all__ = ["KlondikeRecord"]


class KlondikeRecord(Model):    # klondike_record.nml:4
    """The deals played and won, one or three drawn, and the best of those won."""

    #: The document this class was generated from.
    __navml_source__ = "klondike_record.nml"
    __table__ = "plugin_klondike_record"
    __fields__ = (
        _Field("kind", str, ''),    # klondike_record.nml:7
        _Field("played", int, 0),    # klondike_record.nml:8
        _Field("won", int, 0),    # klondike_record.nml:9
        _Field("best", int, 0),    # klondike_record.nml:11
        _Field("fewest", int, 0),    # klondike_record.nml:13
    )
    __indexes__ = (
        _Index("by_kind", ('kind',), unique=True),    # klondike_record.nml:14
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_klondike_record" ("id" INTEGER PRIMARY KEY, "kind" TEXT NOT NULL DEFAULT \'\', "played" INTEGER NOT NULL DEFAULT 0, "won" INTEGER NOT NULL DEFAULT 0, "best" INTEGER NOT NULL DEFAULT 0, "fewest" INTEGER NOT NULL DEFAULT 0)',
        'CREATE UNIQUE INDEX "plugin_klondike_record_by_kind" ON "plugin_klondike_record" ("kind")',
    )
    __schema__ = "914e0231450e94f6"

    id: int | None

    #: ``draw1`` or ``draw3``.
    kind: str    # klondike_record.nml:7
    played: int    # klondike_record.nml:8
    won: int    # klondike_record.nml:9

    #: The fastest deal won, in seconds (0: none yet).
    best: int    # klondike_record.nml:11

    #: The fewest moves a deal was won in (0: none yet).
    fewest: int    # klondike_record.nml:13
