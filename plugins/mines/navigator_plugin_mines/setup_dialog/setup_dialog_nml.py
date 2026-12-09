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
from navml.widgets.dialog.check_boxes import CheckBoxes    # setup_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # setup_dialog.nml:2
from navml.widgets.dialog.field import Field    # setup_dialog.nml:3
from navml.widgets.dialog.label import Label    # setup_dialog.nml:4
from navml.widgets.dialog.radio_buttons import RadioButtons    # setup_dialog.nml:5

__navml_component__ = "MinesSetupDialog"

__all__ = ["MinesSetupDialog"]


class MinesSetupDialog(Dialog, _Component):
    """Mines' *Setup*: one of the three fields or a custom one, and whether a

    flag's second click makes a question mark.  OK starts a new game.
    """

    #: The document this class was generated from.
    __navml_source__ = "setup_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    fields: RadioButtons    # setup_dialog.nml:23
    custom_width: Field    # setup_dialog.nml:31
    custom_height: Field    # setup_dialog.nml:39
    custom_mines: Field    # setup_dialog.nml:47
    options: CheckBoxes    # setup_dialog.nml:55

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # setup_dialog.nml:15
        self.fields = RadioButtons(parent=self)    # setup_dialog.nml:22
        self.custom_width = Field(parent=self)    # setup_dialog.nml:30
        self.custom_height = Field(parent=self)    # setup_dialog.nml:38
        self.custom_mines = Field(parent=self)    # setup_dialog.nml:46
        self.options = CheckBoxes(parent=self)    # setup_dialog.nml:54

        self.modal_width = 52    # setup_dialog.nml:10
        self.modal_height = 15    # setup_dialog.nml:11
        self.title = _bind(lambda _o: _tr('Setup game'), yielding=True)    # setup_dialog.nml:12
        self.help_topic = 'plugin_mines/README.md#setup'    # setup_dialog.nml:13

        _w1.x = 3# setup_dialog.nml:16
        _w1.y = 2# setup_dialog.nml:17
        _w1.width = 20    # setup_dialog.nml:18
        _w1.text = _bind(lambda _o: _tr('~F~ield'), yielding=True)    # setup_dialog.nml:19
        _w1.link = _bind(lambda _o: self.fields)    # setup_dialog.nml:20

        self.fields.x = 3    # setup_dialog.nml:24
        self.fields.y = 3    # setup_dialog.nml:25
        self.fields.width = 46    # setup_dialog.nml:26
        self.fields.height = 4    # setup_dialog.nml:27
        self.fields.items = _bind(    # setup_dialog.nml:28
            lambda _o: [_tr('~B~eginner: 9 × 9, 10 mines'), _tr('~I~ntermediate: 16 × 16, 40 mines'), _tr('~E~xpert: 30 × 16, 99 mines'), _tr('C~u~stom:')],
            yielding=True,
        )

        self.custom_width.x = 8    # setup_dialog.nml:32
        self.custom_width.y = 7    # setup_dialog.nml:33
        self.custom_width.width = 16    # setup_dialog.nml:34
        self.custom_width.label_text = _bind(    # setup_dialog.nml:35
            lambda _o: _tr('~W~idth'),
            yielding=True,
        )
        self.custom_width.label_width = 9    # setup_dialog.nml:36

        self.custom_height.x = 26    # setup_dialog.nml:40
        self.custom_height.y = 7    # setup_dialog.nml:41
        self.custom_height.width = 16    # setup_dialog.nml:42
        self.custom_height.label_text = _bind(    # setup_dialog.nml:43
            lambda _o: _tr('~H~eight'),
            yielding=True,
        )
        self.custom_height.label_width = 9    # setup_dialog.nml:44

        self.custom_mines.x = 8    # setup_dialog.nml:48
        self.custom_mines.y = 8    # setup_dialog.nml:49
        self.custom_mines.width = 16    # setup_dialog.nml:50
        self.custom_mines.label_text = _bind(    # setup_dialog.nml:51
            lambda _o: _tr('~M~ines'),
            yielding=True,
        )
        self.custom_mines.label_width = 9    # setup_dialog.nml:52

        self.options.x = 3    # setup_dialog.nml:56
        self.options.y = 10    # setup_dialog.nml:57
        self.options.width = 46    # setup_dialog.nml:58
        self.options.height = 1    # setup_dialog.nml:59
        self.options.items = _bind(    # setup_dialog.nml:60
            lambda _o: [_tr('~Q~uestion marks')],
            yielding=True,
        )
        self.options.tooltips = _bind(    # setup_dialog.nml:61
            lambda _o: [_tr("A flag's second right-click makes it a question mark")],
            yielding=True,
        )

        self._navml_built(__class__)
