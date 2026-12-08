# navml: generated
"""Generated from ``mines_score.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # mines_score.nml:1

__navml_component__ = "MinesScore"

__all__ = ["MinesScore"]


class MinesScore(Model):    # mines_score.nml:5
    """One of Mines' best times (``navigator.lib.utilities.scores.Board``, lower

    is better), per field.
    """

    #: The document this class was generated from.
    __navml_source__ = "mines_score.nml"
    __table__ = "plugin_mines_scores"
    __fields__ = (
        _Field("kind", str, ''),    # mines_score.nml:8
        _Field("name", str, ''),    # mines_score.nml:10
        _Field("value", int, 0),    # mines_score.nml:12
        _Field("seq", int, 0),    # mines_score.nml:14
    )
    __indexes__ = (
        _Index("by_kind", ('kind', 'value')),    # mines_score.nml:15
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_mines_scores" ("id" INTEGER PRIMARY KEY, "kind" TEXT NOT NULL DEFAULT \'\', "name" TEXT NOT NULL DEFAULT \'\', "value" INTEGER NOT NULL DEFAULT 0, "seq" INTEGER NOT NULL DEFAULT 0)',
        'CREATE INDEX "plugin_mines_scores_by_kind" ON "plugin_mines_scores" ("kind", "value")',
    )
    __schema__ = "fe9845dc3f8ffe43"

    id: int | None

    #: The field: ``beginner``, ``intermediate``, ``expert`` or ``WxH/M``.
    kind: str    # mines_score.nml:8

    #: The player's name, at most 30 characters.
    name: str    # mines_score.nml:10

    #: The time, in seconds: smaller is better.
    value: int    # mines_score.nml:12

    #: Larger is newer: the tie-break, older first.
    seq: int    # mines_score.nml:14
