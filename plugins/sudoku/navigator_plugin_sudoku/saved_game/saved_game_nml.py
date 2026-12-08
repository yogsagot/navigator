# navml: generated
"""Generated from ``saved_game.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Model    # saved_game.nml:1

__navml_component__ = "SavedGame"

__all__ = ["SavedGame"]


class SavedGame(Model):    # saved_game.nml:5
    """The puzzle left unfinished when the window closed: one row at most, given

    back the next time it opens (``navigator_plugin_sudoku.game.Game.state``).
    """

    #: The document this class was generated from.
    __navml_source__ = "saved_game.nml"
    __table__ = "plugin_sudoku_saved"
    __fields__ = (
        _Field("givens", str, ''),    # saved_game.nml:8
        _Field("solution", str, ''),    # saved_game.nml:9
        _Field("values", str, ''),    # saved_game.nml:10
        _Field("notes", str, ''),    # saved_game.nml:12
        _Field("difficulty", str, ''),    # saved_game.nml:13
        _Field("seconds", int, 0),    # saved_game.nml:14
        _Field("hints", int, 0),    # saved_game.nml:15
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_sudoku_saved" ("id" INTEGER PRIMARY KEY, "givens" TEXT NOT NULL DEFAULT \'\', "solution" TEXT NOT NULL DEFAULT \'\', "values" TEXT NOT NULL DEFAULT \'\', "notes" TEXT NOT NULL DEFAULT \'\', "difficulty" TEXT NOT NULL DEFAULT \'\', "seconds" INTEGER NOT NULL DEFAULT 0, "hints" INTEGER NOT NULL DEFAULT 0)',
    )
    __schema__ = "6c68fd511c8d9df4"

    id: int | None

    #: The puzzle, the solution and what was entered: 81 digits each, 0 an empty cell.
    givens: str    # saved_game.nml:8
    solution: str    # saved_game.nml:9
    values: str    # saved_game.nml:10

    #: The pencil notes, a JSON list of 81 masks.
    notes: str    # saved_game.nml:12
    difficulty: str    # saved_game.nml:13
    seconds: int    # saved_game.nml:14
    hints: int    # saved_game.nml:15
