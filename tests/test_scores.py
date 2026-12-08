"""A game's best scores: ``navigator/lib/utilities/scores.py`` and its box, ``BestScoresDialog``."""

from __future__ import annotations

import pytest

from navkit.database import Field, Model, ddl_for, fingerprint

from navigator.lib.utilities import scores


def _model():
    fields = [Field("kind", str, ""), Field("name", str, ""), Field("value", int, 0), Field("moves", int, 0),
              Field("seq", int, 0)]
    ddl = ddl_for("game_scores", fields, ())
    return type("GameScore", (Model,), {"__table__": "game_scores", "__fields__": tuple(fields),
                                       "__indexes__": (), "__dropped__": (), "__ddl__": ddl,
                                       "__schema__": fingerprint(ddl, ())})


GameScore = _model()


def test_lower_is_better_kept_apart_by_kind_ties_after():
    board = scores.Board(GameScore, better="lower", keep=3)
    assert board.place_for("4x4", 999) == 0  # an empty table takes anything
    assert board.enter("4x4", "ann", 90, moves=120) == 0
    assert board.enter("4x4", "bob", 60, moves=80) == 0
    assert board.enter("4x4", "cy", 90, moves=100) == 2  # a tie goes after
    assert board.enter("3x3", "dee", 300) == 0
    assert [(e.name, e.value) for e in board.top("4x4")] == [("bob", 60), ("ann", 90), ("cy", 90)]
    assert board.place_for("4x4", 95) is None  # full, and beats nobody
    assert board.enter("4x4", "  ", 10) == 0
    assert [e.name for e in board.top("4x4")] == ["Anonymous", "bob", "ann"]  # the fourth out
    assert [e.name for e in board.top("3x3")] == ["dee"]


def test_higher_is_better_and_nothing_scored_takes_no_place():
    board = scores.Board(GameScore)
    assert board.place_for("walls", 0) is None
    board.enter("walls", "ann", 5)
    assert board.enter("walls", "bob", 50) == 0
    with pytest.raises(ValueError):
        scores.Board(GameScore, better="sideways")


def test_time_text():
    assert scores.time_text(5) == "0:05" and scores.time_text(754) == "12:34" and scores.time_text(3725) == "1:02:05"


def test_the_box_lines_up_its_columns():
    from navigator.widgets.game.best_scores_dialog import BestScoresDialog

    board = scores.Board(GameScore, better="lower")
    board.enter("4x4", "ann", 90, moves=120)
    board.enter("4x4", "bob", 60, moves=80)
    columns = (scores.Column("Name", 20, lambda e: e.name, "left"),
               scores.Column("Moves", 6, lambda e: str(e.moves)),
               scores.Column("Time", 8, lambda e: scores.time_text(e.value)))
    box = BestScoresDialog(columns, board.top("4x4"), highlight=0, title="Best")
    assert [label.text for label in box.headings] == ["~Name~", "~Moves~", "~Time~"]
    assert [[label.text for label in line] for line in box.lines] == [["~bob~", "~80~", "~1:00~"],
                                                                     ["ann", "120", "1:30"]]
    assert [label.x for label in box.lines[1]] == [3, 24, 31]
    assert box.modal_width == 42 and box.modal_height == 10
    assert BestScoresDialog(columns, [], title="Best").lines == []
    said = BestScoresDialog(columns, [], empty="Nobody yet", title="Best")
    assert [label.text for label in said.lines[0]] == ["Nobody yet"]
