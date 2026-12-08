# navml: generated
"""Generated from ``sudoku_score.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navkit.database import Model    # sudoku_score.nml:1

__navml_component__ = "SudokuScore"

__all__ = ["SudokuScore"]


class SudokuScore(Model):    # sudoku_score.nml:5
    """One of Sudoku's best times (``navigator.lib.utilities.scores.Board``,

    lower is better), per difficulty; a puzzle solved with hints takes none.
    """

    #: The document this class was generated from.
    __navml_source__ = "sudoku_score.nml"
    __table__ = "plugin_sudoku_scores"
    __fields__ = (
        _Field("kind", str, ''),    # sudoku_score.nml:8
        _Field("name", str, ''),    # sudoku_score.nml:10
        _Field("value", int, 0),    # sudoku_score.nml:12
        _Field("seq", int, 0),    # sudoku_score.nml:14
    )
    __indexes__ = (
        _Index("by_kind", ('kind', 'value')),    # sudoku_score.nml:15
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_sudoku_scores" ("id" INTEGER PRIMARY KEY, "kind" TEXT NOT NULL DEFAULT \'\', "name" TEXT NOT NULL DEFAULT \'\', "value" INTEGER NOT NULL DEFAULT 0, "seq" INTEGER NOT NULL DEFAULT 0)',
        'CREATE INDEX "plugin_sudoku_scores_by_kind" ON "plugin_sudoku_scores" ("kind", "value")',
    )
    __schema__ = "3c087f77c8178be6"

    id: int | None

    #: ``easy``, ``medium`` or ``hard``.
    kind: str    # sudoku_score.nml:8

    #: The player's name, at most 30 characters.
    name: str    # sudoku_score.nml:10

    #: The time, in seconds: smaller is better.
    value: int    # sudoku_score.nml:12

    #: Larger is newer: the tie-break, older first.
    seq: int    # sudoku_score.nml:14
