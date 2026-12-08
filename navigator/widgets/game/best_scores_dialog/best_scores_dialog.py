"""The handlers behind ``best_scores_dialog.nml``: the columns laid out, and the name box for a new entry."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

from navigator.lib.utilities.scores import ANONYMOUS, Column


class BestScoresDialog(Dialog):
    """*title*, with *entries* (a :class:`~navigator.lib.utilities.scores.Board`'s ``top``) in *columns*, the
    one at *highlight* bright; *empty* (the caller's text, translated) said when there are none, else the
    headings alone."""

    def __init__(self, columns: Sequence[Column] = (), entries: Sequence[Any] = (), highlight: int | None = None,
                 empty: str = "", **kwargs: Any) -> None:
        width = sum(column.width for column in columns) + max(0, len(columns) - 1)
        lines = max(1, len(entries))
        super().__init__(box_width=max(36, width + 6), box_height=lines + 8, **kwargs)
        # A label a column, as the built-in Top Ten's, so a translated heading stays over its column and a
        # mirrored screen moves both.
        self.headings: list[Label] = []
        self.lines: list[list[Label]] = []
        x = 0
        places = []
        for column in columns:
            places.append(x)
            label = Label(parent=self)
            label.x, label.y, label.width, label.height = 3 + x, 2, column.width, 1
            label.align = column.align
            label.text = f"~{escape_caption(tr(column.title))}~"
            self.headings.append(label)
            x += column.width + 1
        for row, entry in enumerate(entries):
            line = []
            for column, at in zip(columns, places):
                text = escape_caption(column.text(entry))[: column.width]
                label = Label(parent=self)
                label.x, label.y, label.width, label.height = 3 + at, 4 + row, column.width, 1
                label.align = column.align
                label.text = f"~{text}~" if row == highlight else text
                line.append(label)
            self.lines.append(line)
        if not entries and empty:
            label = Label(parent=self)
            label.x, label.y, label.width, label.height = 3, 4, max(10, width), 1
            label.text = escape_caption(empty)
            self.lines.append([label])


async def ask_name(app: Any, *, title: str = "", history: str = "games") -> str:
    """A name for a new best score, in the built-in Top Ten's box -- *title*, else its own, *You have entered
    Top Ten!* -- with the history *history*; *Anonymous* when the box is cancelled or left blank."""
    from navigator.widgets.game.winner_dialog import WinnerDialog

    box = WinnerDialog(title=title) if title else WinnerDialog()
    box.player.history_id = history
    name = await box.execute(app)
    return (name or "").strip()[:30] or tr(ANONYMOUS)
