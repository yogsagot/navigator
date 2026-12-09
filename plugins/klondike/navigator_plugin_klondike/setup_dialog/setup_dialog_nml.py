# navml: generated
"""Generated from ``setup_dialog.nml``.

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

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog    # setup_dialog.nml:1
from navml.widgets.dialog.label import Label    # setup_dialog.nml:2
from navml.widgets.dialog.radio_buttons import RadioButtons    # setup_dialog.nml:3

__navml_component__ = "KlondikeSetupDialog"

__all__ = ["KlondikeSetupDialog"]


class KlondikeSetupDialog(Dialog, _Component):
    """Klondike's *Setup*: one card drawn from the stock at a time, or three.

    OK deals again.
    """

    #: The document this class was generated from.
    __navml_source__ = "setup_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    draws: RadioButtons    # setup_dialog.nml:21

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # setup_dialog.nml:13
        self.draws = RadioButtons(parent=self)    # setup_dialog.nml:20

        self.modal_width = 46    # setup_dialog.nml:8
        self.modal_height = 9    # setup_dialog.nml:9
        self.title = _bind(lambda _o: _tr('Setup game'), yielding=True)    # setup_dialog.nml:10
        self.help_topic = 'plugin_klondike/README.md#setup'    # setup_dialog.nml:11

        _w1.x = 3# setup_dialog.nml:14
        _w1.y = 2# setup_dialog.nml:15
        _w1.width = 20    # setup_dialog.nml:16
        _w1.text = _bind(lambda _o: _tr('~D~raw'), yielding=True)    # setup_dialog.nml:17
        _w1.link = _bind(lambda _o: self.draws)    # setup_dialog.nml:18

        self.draws.x = 3    # setup_dialog.nml:22
        self.draws.y = 3    # setup_dialog.nml:23
        self.draws.width = 40    # setup_dialog.nml:24
        self.draws.height = 2    # setup_dialog.nml:25
        self.draws.items = _bind(    # setup_dialog.nml:26
            lambda _o: [_tr('~O~ne card at a time'), _tr('~T~hree cards at a time (harder)')],
            yielding=True,
        )

        self._navml_built(__class__)
