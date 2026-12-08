# navml: generated
"""Generated from ``snake_score.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # snake_score.nml:1

__navml_component__ = "SnakeScore"

__all__ = ["SnakeScore"]


class SnakeScore(Model):    # snake_score.nml:5
    """One of Snake's best games (``navigator.lib.utilities.scores.Board``,

    higher is better), with walls or without.
    """

    #: The document this class was generated from.
    __navml_source__ = "snake_score.nml"
    __table__ = "plugin_snake_scores"
    __fields__ = (
        _Field("kind", str, ''),    # snake_score.nml:8
        _Field("name", str, ''),    # snake_score.nml:10
        _Field("value", int, 0),    # snake_score.nml:12
        _Field("length", int, 0),    # snake_score.nml:14
        _Field("speed", int, 0),    # snake_score.nml:16
        _Field("seq", int, 0),    # snake_score.nml:18
    )
    __indexes__ = (
        _Index("by_kind", ('kind', 'value')),    # snake_score.nml:19
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_snake_scores" ("id" INTEGER PRIMARY KEY, "kind" TEXT NOT NULL DEFAULT \'\', "name" TEXT NOT NULL DEFAULT \'\', "value" INTEGER NOT NULL DEFAULT 0, "length" INTEGER NOT NULL DEFAULT 0, "speed" INTEGER NOT NULL DEFAULT 0, "seq" INTEGER NOT NULL DEFAULT 0)',
        'CREATE INDEX "plugin_snake_scores_by_kind" ON "plugin_snake_scores" ("kind", "value")',
    )
    __schema__ = "43c7f22b7fb96eb8"

    id: int | None

    #: ``"walls"`` or ``"wrap"``.
    kind: str    # snake_score.nml:8

    #: The player's name, at most 30 characters.
    name: str    # snake_score.nml:10

    #: The score: larger is better.
    value: int    # snake_score.nml:12

    #: How long the snake was at the end.
    length: int    # snake_score.nml:14

    #: The speed it was played at, 1 to 9.
    speed: int    # snake_score.nml:16

    #: Larger is newer: the tie-break, older first.
    seq: int    # snake_score.nml:18
