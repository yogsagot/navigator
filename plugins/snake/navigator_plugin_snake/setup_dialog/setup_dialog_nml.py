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
from navml.widgets.dialog.label import Label    # setup_dialog.nml:3
from navml.widgets.dialog.radio_buttons import RadioButtons    # setup_dialog.nml:4

__navml_component__ = "SnakeSetupDialog"

__all__ = ["SnakeSetupDialog"]


class SnakeSetupDialog(Dialog, _Component):
    """Snake's *Setup*: the speed, and whether the edge is a wall.  OK starts a

    new game.
    """

    #: The document this class was generated from.
    __navml_source__ = "setup_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    speeds: RadioButtons    # setup_dialog.nml:22
    options: CheckBoxes    # setup_dialog.nml:37

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # setup_dialog.nml:14
        self.speeds = RadioButtons(parent=self)    # setup_dialog.nml:21
        _w2 = Label(parent=self)    # setup_dialog.nml:29
        self.options = CheckBoxes(parent=self)    # setup_dialog.nml:36

        self.modal_width = 44    # setup_dialog.nml:9
        self.modal_height = 16    # setup_dialog.nml:10
        self.title = _bind(lambda _o: _tr('Setup game'), yielding=True)    # setup_dialog.nml:11
        self.help_topic = 'plugin_snake/README.md#setup'    # setup_dialog.nml:12

        _w1.x = 3# setup_dialog.nml:15
        _w1.y = 2# setup_dialog.nml:16
        _w1.width = 16    # setup_dialog.nml:17
        _w1.text = _bind(lambda _o: _tr('S~p~eed'), yielding=True)    # setup_dialog.nml:18
        _w1.link = _bind(lambda _o: self.speeds)    # setup_dialog.nml:19

        self.speeds.x = 3    # setup_dialog.nml:23
        self.speeds.y = 3    # setup_dialog.nml:24
        self.speeds.width = 16    # setup_dialog.nml:25
        self.speeds.height = 9    # setup_dialog.nml:26
        self.speeds.items = _bind(    # setup_dialog.nml:27
            lambda _o: [_tr('~1~ - slowest'), '~2~', '~3~', '~4~', '~5~', '~6~', '~7~', '~8~', _tr('~9~ - fastest')],
            yielding=True,
        )

        _w2.x = 21# setup_dialog.nml:30
        _w2.y = 2# setup_dialog.nml:31
        _w2.width = 20    # setup_dialog.nml:32
        _w2.text = _bind(lambda _o: _tr('~E~dge'), yielding=True)    # setup_dialog.nml:33
        _w2.link = _bind(lambda _o: self.options)    # setup_dialog.nml:34

        self.options.x = 21    # setup_dialog.nml:38
        self.options.y = 3    # setup_dialog.nml:39
        self.options.width = 20    # setup_dialog.nml:40
        self.options.height = 1    # setup_dialog.nml:41
        self.options.items = _bind(lambda _o: [_tr('~W~alls')], yielding=True)    # setup_dialog.nml:42
        self.options.tooltips = _bind(    # setup_dialog.nml:43
            lambda _o: [_tr('Off, the snake comes out the far side (and scores half)')],
            yielding=True,
        )

        self._navml_built(__class__)
