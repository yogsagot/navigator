# navml: generated
"""Generated from ``best_scores_dialog.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.reactive import bind as _bind
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog    # best_scores_dialog.nml:1

__navml_component__ = "BestScoresDialog"

__all__ = ["BestScoresDialog"]


class BestScoresDialog(Dialog, _Component):
    """A game's best scores (``navigator.lib.utilities.scores``): a heading a

    column, the entries under them, the one just entered bright.  OK alone.
    Not DN's (its one Top Ten is ``TopTenDialog``): the plugins' games share it.
    """

    #: The document this class was generated from.
    __navml_source__ = "best_scores_dialog.nml"

    #: How wide the box is: its columns' widths and the blanks between them, and a frame.
    box_width: int = _reactive(40)    # best_scores_dialog.nml:13

    #: How tall: the heading, a line an entry (at least one), the buttons.
    box_height: int = _reactive(10)    # best_scores_dialog.nml:15

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)

        self.modal_width = _bind(lambda _o: self.box_width)    # best_scores_dialog.nml:7
        self.modal_height = _bind(lambda _o: self.box_height)    # best_scores_dialog.nml:8
        self.help_topic = 'game.md#the-top-ten'    # best_scores_dialog.nml:9
        self.buttons = 'ok'    # best_scores_dialog.nml:10

        self._navml_built(__class__)
