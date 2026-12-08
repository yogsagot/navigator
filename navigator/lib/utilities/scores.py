"""Best scores for a game: the built-in Top Ten's rules (``tetris.top_ten``,
``place_for``, ``enter``) for any game's own table.

A game -- a plugin's, as a rule -- declares a model with at least ``kind``
(which of its tables: a board size, a difficulty), ``name``, ``value`` (what
is ranked: points, seconds, moves) and ``seq`` (the tie-break, older first),
plus any columns of its own, and keeps a :class:`Board` over it.  Whether a
larger value is better (points) or a smaller one (a time, a count of moves)
is the board's ``better``.  :class:`BestScoresDialog
<navigator.widgets.game.best_scores_dialog.BestScoresDialog>` shows one, and
:func:`ask_name <navigator.widgets.game.best_scores_dialog.ask_name>` asks the
name for a new entry.  The built-in game keeps its own, transcribed from
DN's TETRIS.PAS.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

#: What a name left blank is entered as.
ANONYMOUS = "Anonymous"


def time_text(seconds: int | float) -> str:
    """Seconds as ``M:SS``, or ``H:MM:SS`` from an hour."""
    whole = max(0, int(seconds))
    hours, rest = divmod(whole, 3600)
    return f"{hours}:{rest // 60:02d}:{rest % 60:02d}" if hours else f"{rest // 60}:{rest % 60:02d}"


@dataclass(frozen=True)
class Column:
    """One column of a best-scores box: its heading (an English key, translated when shown), its width, and
    the text of an entry in it."""

    title: str
    width: int
    text: Callable[[Any], str]
    align: str = "right"


class Board:
    """The best *keep* entries of each ``kind`` in *model*'s table, best first."""

    def __init__(self, model: type, *, better: str = "higher", keep: int = 10) -> None:
        if better not in ("higher", "lower"):
            raise ValueError("better is 'higher' or 'lower'")
        self.model, self.better, self.keep = model, better, keep

    def _ordered(self, kind: str) -> Any:
        return self.model.where(kind=kind).order("-value" if self.better == "higher" else "value", "seq")

    def top(self, kind: str) -> list:
        """*kind*'s entries, best first; ties older first."""
        return self._ordered(kind).limit(self.keep).all()

    def _beats(self, value: int, other: int) -> bool:
        return value > other if self.better == "higher" else value < other

    def place_for(self, kind: str, value: int) -> int | None:
        """The place, from 0, *value* would take -- above the first entry it beats, or after the rest while
        there is room -- or None.  A score of 0 or less, where higher is better, takes none."""
        table = self.top(kind)
        for index, entry in enumerate(table):
            if self._beats(value, entry.value):
                return index
        if len(table) < self.keep and (self.better == "lower" or value > 0):
            return len(table)
        return None

    def enter(self, kind: str, name: str, value: int, **extra: Any) -> int | None:
        """*name*'s *value* (and the model's other columns, *extra*) into *kind*'s table, the entries past
        *keep* out; its place, or None when it took none."""
        from navkit.database import DATABASE

        place = self.place_for(kind, value)
        if place is None:
            return None
        with DATABASE.transaction():
            newest = self.model.query().order("-seq").first()
            self.model.create(kind=kind, name=(name.strip() or ANONYMOUS)[:30], value=value,
                              seq=1 if newest is None else newest.seq + 1, **extra)
            for entry in self._ordered(kind).offset(self.keep).all():
                entry.delete()
        return place
