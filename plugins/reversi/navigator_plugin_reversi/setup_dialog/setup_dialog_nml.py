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

__navml_component__ = "ReversiSetupDialog"

__all__ = ["ReversiSetupDialog"]


class ReversiSetupDialog(Dialog, _Component):
    """Reversi's *Setup*: who plays, how strong the computer is, and which side

    you take against it (dark moves first).  OK starts a new game.
    """

    #: The document this class was generated from.
    __navml_source__ = "setup_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    opponents: RadioButtons    # setup_dialog.nml:21
    strengths: RadioButtons    # setup_dialog.nml:36
    sides: RadioButtons    # setup_dialog.nml:51

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # setup_dialog.nml:13
        self.opponents = RadioButtons(parent=self)    # setup_dialog.nml:20
        _w2 = Label(parent=self)    # setup_dialog.nml:28
        self.strengths = RadioButtons(parent=self)    # setup_dialog.nml:35
        _w3 = Label(parent=self)    # setup_dialog.nml:43
        self.sides = RadioButtons(parent=self)    # setup_dialog.nml:50

        self.modal_width = 52    # setup_dialog.nml:8
        self.modal_height = 14    # setup_dialog.nml:9
        self.title = _bind(lambda _o: _tr('Setup game'), yielding=True)    # setup_dialog.nml:10
        self.help_topic = 'plugin_reversi/README.md#setup'    # setup_dialog.nml:11

        _w1.x = 3# setup_dialog.nml:14
        _w1.y = 2# setup_dialog.nml:15
        _w1.width = 22    # setup_dialog.nml:16
        _w1.text = _bind(lambda _o: _tr('~O~pponent'), yielding=True)    # setup_dialog.nml:17
        _w1.link = _bind(lambda _o: self.opponents)    # setup_dialog.nml:18

        self.opponents.x = 3    # setup_dialog.nml:22
        self.opponents.y = 3    # setup_dialog.nml:23
        self.opponents.width = 22    # setup_dialog.nml:24
        self.opponents.height = 2    # setup_dialog.nml:25
        self.opponents.items = _bind(    # setup_dialog.nml:26
            lambda _o: [_tr('The ~c~omputer'), _tr('~A~nother person')],
            yielding=True,
        )

        _w2.x = 27# setup_dialog.nml:29
        _w2.y = 2# setup_dialog.nml:30
        _w2.width = 22    # setup_dialog.nml:31
        _w2.text = _bind(lambda _o: _tr('~S~trength'), yielding=True)    # setup_dialog.nml:32
        _w2.link = _bind(lambda _o: self.strengths)    # setup_dialog.nml:33

        self.strengths.x = 27    # setup_dialog.nml:37
        self.strengths.y = 3    # setup_dialog.nml:38
        self.strengths.width = 22    # setup_dialog.nml:39
        self.strengths.height = 3    # setup_dialog.nml:40
        self.strengths.items = _bind(    # setup_dialog.nml:41
            lambda _o: [_tr('~E~asy'), _tr('~N~ormal'), _tr('S~t~rong')],
            yielding=True,
        )

        _w3.x = 3# setup_dialog.nml:44
        _w3.y = 7# setup_dialog.nml:45
        _w3.width = 22    # setup_dialog.nml:46
        _w3.text = _bind(lambda _o: _tr('~Y~ou play'), yielding=True)    # setup_dialog.nml:47
        _w3.link = _bind(lambda _o: self.sides)    # setup_dialog.nml:48

        self.sides.x = 3    # setup_dialog.nml:52
        self.sides.y = 8    # setup_dialog.nml:53
        self.sides.width = 30    # setup_dialog.nml:54
        self.sides.height = 2    # setup_dialog.nml:55
        self.sides.items = _bind(    # setup_dialog.nml:56
            lambda _o: [_tr('~D~ark (moves first)'), _tr('~L~ight')],
            yielding=True,
        )

        self._navml_built(__class__)
