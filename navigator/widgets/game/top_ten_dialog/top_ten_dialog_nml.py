# navml: generated
"""Generated from ``top_ten_dialog.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog    # top_ten_dialog.nml:1
from navml.widgets.dialog.label import Label    # top_ten_dialog.nml:2

__navml_component__ = "TopTenDialog"

__all__ = ["TopTenDialog"]


class TopTenDialog(Dialog, _Component):
    """DOS Navigator's ``dlgTetrisTop10`` and ``dlgPentixTop10``: the heading,

    and ten lines under it in a frame (``ShowScores``), the one just entered
    bright.  OK alone, as DN's.
    """

    #: The document this class was generated from.
    __navml_source__ = "top_ten_dialog.nml"

    #: Whose Top Ten it is, ``"tetris"`` or ``"pentix"``: the title and the scores listed.
    game_style: str = _reactive('tetris')    # top_ten_dialog.nml:15

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)

        self.modal_width = 59    # top_ten_dialog.nml:8
        self.modal_height = 19    # top_ten_dialog.nml:9
        self.title = _bind(    # top_ten_dialog.nml:10
            lambda _o: _tr('Pentix Top Ten') if self.game_style == 'pentix' else _tr('Tetris Top Ten'),
            yielding=True,
        )
        self.help_topic = 'game.md#the-top-ten'    # top_ten_dialog.nml:11
        self.buttons = 'ok'    # top_ten_dialog.nml:12

        self._navml_built(__class__)
