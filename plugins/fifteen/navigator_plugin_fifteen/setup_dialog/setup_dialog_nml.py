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

__navml_component__ = "FifteenSetupDialog"

__all__ = ["FifteenSetupDialog"]


class FifteenSetupDialog(Dialog, _Component):
    """The fifteen puzzle's *Setup*: the board's size.  OK starts a new game on it."""

    #: The document this class was generated from.
    __navml_source__ = "setup_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    sizes: RadioButtons    # setup_dialog.nml:20

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # setup_dialog.nml:12
        self.sizes = RadioButtons(parent=self)    # setup_dialog.nml:19

        self.modal_width = 34    # setup_dialog.nml:7
        self.modal_height = 11    # setup_dialog.nml:8
        self.title = _bind(lambda _o: _tr('Setup game'), yielding=True)    # setup_dialog.nml:9
        self.help_topic = 'plugin_fifteen/README.md#setup'    # setup_dialog.nml:10

        _w1.x = 3# setup_dialog.nml:13
        _w1.y = 2# setup_dialog.nml:14
        _w1.width = 20    # setup_dialog.nml:15
        _w1.text = _bind(lambda _o: _tr('Board ~s~ize'), yielding=True)    # setup_dialog.nml:16
        _w1.link = _bind(lambda _o: self.sizes)    # setup_dialog.nml:17

        self.sizes.x = 3    # setup_dialog.nml:21
        self.sizes.y = 3    # setup_dialog.nml:22
        self.sizes.width = 26    # setup_dialog.nml:23
        self.sizes.height = 4    # setup_dialog.nml:24
        self.sizes.items = _bind(    # setup_dialog.nml:25
            lambda _o: [_tr('~3~ × 3 (eight tiles)'), _tr('~4~ × 4 (fifteen tiles)'), '~5~ × 5', '~6~ × 6'],
            yielding=True,
        )

        self._navml_built(__class__)
