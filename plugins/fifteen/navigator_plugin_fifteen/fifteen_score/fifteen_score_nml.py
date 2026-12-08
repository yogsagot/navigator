# navml: generated
"""Generated from ``fifteen_score.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # fifteen_score.nml:1

__navml_component__ = "FifteenScore"

__all__ = ["FifteenScore"]


class FifteenScore(Model):    # fifteen_score.nml:5
    """One of the fifteen puzzle's best games: fewest moves for its size, a time beside them

    (``navigator.lib.utilities.scores.Board``, lower is better).
    """

    #: The document this class was generated from.
    __navml_source__ = "fifteen_score.nml"
    __table__ = "plugin_fifteen_scores"
    __fields__ = (
        _Field("kind", str, ''),    # fifteen_score.nml:8
        _Field("name", str, ''),    # fifteen_score.nml:10
        _Field("value", int, 0),    # fifteen_score.nml:12
        _Field("seconds", int, 0),    # fifteen_score.nml:14
        _Field("seq", int, 0),    # fifteen_score.nml:16
    )
    __indexes__ = (
        _Index("by_kind", ('kind', 'value')),    # fifteen_score.nml:17
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_fifteen_scores" ("id" INTEGER PRIMARY KEY, "kind" TEXT NOT NULL DEFAULT \'\', "name" TEXT NOT NULL DEFAULT \'\', "value" INTEGER NOT NULL DEFAULT 0, "seconds" INTEGER NOT NULL DEFAULT 0, "seq" INTEGER NOT NULL DEFAULT 0)',
        'CREATE INDEX "plugin_fifteen_scores_by_kind" ON "plugin_fifteen_scores" ("kind", "value")',
    )
    __schema__ = "477ea68aea861d30"

    id: int | None

    #: The board's size, ``"4x4"``.
    kind: str    # fifteen_score.nml:8

    #: The player's name, at most 30 characters.
    name: str    # fifteen_score.nml:10

    #: The moves the game took: fewer is better.
    value: int    # fifteen_score.nml:12

    #: How long it took, in seconds.
    seconds: int    # fifteen_score.nml:14

    #: Larger is newer: the tie-break, older first.
    seq: int    # fifteen_score.nml:16
