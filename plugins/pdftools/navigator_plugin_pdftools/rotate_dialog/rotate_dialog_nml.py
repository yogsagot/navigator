# navml: generated
"""Generated from ``rotate_dialog.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # rotate_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # rotate_dialog.nml:2
from navml.widgets.dialog.field import Field    # rotate_dialog.nml:3
from navml.widgets.dialog.label import Label    # rotate_dialog.nml:4
from navml.widgets.dialog.radio_buttons import RadioButtons    # rotate_dialog.nml:5

__navml_component__ = "RotateDialog"

__all__ = ["RotateDialog"]


class RotateDialog(Dialog, _Component):
    """PDF tools > Rotate pages: which pages, which way, and whether the result

    replaces the file or goes beside it.
    """

    #: The document this class was generated from.
    __navml_source__ = "rotate_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    pages: Field    # rotate_dialog.nml:17
    angle: RadioButtons    # rotate_dialog.nml:33
    replace: CheckBoxes    # rotate_dialog.nml:41

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.pages = Field(parent=self)    # rotate_dialog.nml:16
        _w1 = Label(parent=self)    # rotate_dialog.nml:25
        self.angle = RadioButtons(parent=self)    # rotate_dialog.nml:32
        self.replace = CheckBoxes(parent=self)    # rotate_dialog.nml:40

        self.modal_width = 56    # rotate_dialog.nml:10
        self.modal_height = 14    # rotate_dialog.nml:11
        self.title = _bind(lambda _o: _tr('Rotate Pages'), yielding=True)    # rotate_dialog.nml:12
        self.help_topic = 'plugin_pdftools/README.md#rotate-pages'    # rotate_dialog.nml:13
        self.buttons = 'ok-cancel'    # rotate_dialog.nml:14

        self.pages.y = 1    # rotate_dialog.nml:18
        self.pages.label_text = _bind(    # rotate_dialog.nml:22
            lambda _o: _tr('~P~ages (1-3,5,8-)'),
            yielding=True,
        )
        self.pages.label_width = 20    # rotate_dialog.nml:23
        self.pages.x = 2    # rotate_dialog.nml:20
        self.pages.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # rotate_dialog.nml:21

        _w1.x = 2# rotate_dialog.nml:26
        _w1.y = 3# rotate_dialog.nml:27
        _w1.width = 20    # rotate_dialog.nml:28
        _w1.text = _bind(lambda _o: _tr('~T~urn'), yielding=True)    # rotate_dialog.nml:29
        _w1.link = _bind(lambda _o: self.angle)    # rotate_dialog.nml:30

        self.angle.x = 2    # rotate_dialog.nml:34
        self.angle.y = 4    # rotate_dialog.nml:35
        self.angle.width = 40    # rotate_dialog.nml:36
        self.angle.height = 3    # rotate_dialog.nml:37
        self.angle.items = _bind(    # rotate_dialog.nml:38
            lambda _o: [_tr('90 degrees ~c~lockwise'), _tr('~1~80 degrees'), _tr('90 degrees ~a~nticlockwise')],
            yielding=True,
        )

        self.replace.x = 2    # rotate_dialog.nml:42
        self.replace.y = 8    # rotate_dialog.nml:43
        self.replace.width = 48    # rotate_dialog.nml:44
        self.replace.height = 1    # rotate_dialog.nml:45
        self.replace.items = _bind(    # rotate_dialog.nml:46
            lambda _o: [_tr('~R~eplace the original')],
            yielding=True,
        )

        self._navml_built(__class__)
