# navml: generated
"""The merged surface of ``navigator.widgets.game.best_scores_dialog.best_scores_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog

from collections.abc import Sequence
from typing import Any
from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.label import Label
from navigator.lib.utilities.scores import ANONYMOUS, Column


class BestScoresDialog(Dialog, _Component):
    box_width: int
    box_height: int
    def __init__(self, columns: Sequence[Column] = ..., entries: Sequence[Any] = ..., highlight: int | None = ..., empty: str = ..., **kwargs: Any) -> None: ...
    headings: list[Label]
    lines: list[list[Label]]
