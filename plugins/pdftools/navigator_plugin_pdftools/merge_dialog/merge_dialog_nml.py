# navml: generated
"""Generated from ``merge_dialog.nml``.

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
from navml.widgets.dialog.button import Button    # merge_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # merge_dialog.nml:2
from navml.widgets.dialog.field import Field    # merge_dialog.nml:3
from navml.widgets.dialog.label import Label    # merge_dialog.nml:4
from navml.widgets.dialog.list_viewer import ListViewer    # merge_dialog.nml:5

__navml_component__ = "MergeDialog"

__all__ = ["MergeDialog"]


class MergeDialog(Dialog, _Component):
    """PDF tools > Merge: the selected PDFs in the order their pages will follow

    one another -- moved up and down here, the panel keeping no order of its
    own for what was tagged -- and the new file's name.
    """

    #: The document this class was generated from.
    __navml_source__ = "merge_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    files: ListViewer    # merge_dialog.nml:25
    up_button: Button    # merge_dialog.nml:34
    down_button: Button    # merge_dialog.nml:42
    target: Field    # merge_dialog.nml:50

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # merge_dialog.nml:17
        self.files = ListViewer(parent=self)    # merge_dialog.nml:24
        self.up_button = Button(parent=self)    # merge_dialog.nml:33
        self.down_button = Button(parent=self)    # merge_dialog.nml:41
        self.target = Field(parent=self)    # merge_dialog.nml:49

        self.modal_width = 64    # merge_dialog.nml:11
        self.modal_height = 18    # merge_dialog.nml:12
        self.title = _bind(lambda _o: _tr('Merge PDF Files'), yielding=True)    # merge_dialog.nml:13
        self.help_topic = 'plugin_pdftools/README.md#merge'    # merge_dialog.nml:14
        self.buttons = 'ok-cancel'    # merge_dialog.nml:15

        _w1.x = 2# merge_dialog.nml:18
        _w1.y = 1# merge_dialog.nml:19
        _w1.width = 40    # merge_dialog.nml:20
        _w1.text = _bind(    # merge_dialog.nml:21
            lambda _o: _tr('~F~iles, in this order'),
            yielding=True,
        )
        _w1.link = _bind(lambda _o: self.files)    # merge_dialog.nml:22

        self.files.framed = False    # merge_dialog.nml:26
        self.files.page_keys = False    # merge_dialog.nml:27
        self.files.x = 2    # merge_dialog.nml:28
        self.files.y = 2    # merge_dialog.nml:29
        self.files.width = 42    # merge_dialog.nml:30
        self.files.height = 9    # merge_dialog.nml:31

        self.up_button.x = 46    # merge_dialog.nml:35
        self.up_button.y = 3    # merge_dialog.nml:36
        self.up_button.width = 14    # merge_dialog.nml:37
        self.up_button.text = _bind(lambda _o: _tr('Move ~u~p'), yielding=True)    # merge_dialog.nml:38

        async def _on_click(event):    # merge_dialog.nml:39
            self.move(-1)
            return True
        self.up_button.on_click = _on_click

        self.down_button.x = 46    # merge_dialog.nml:43
        self.down_button.y = 5    # merge_dialog.nml:44
        self.down_button.width = 14    # merge_dialog.nml:45
        self.down_button.text = _bind(    # merge_dialog.nml:46
            lambda _o: _tr('Move ~d~own'),
            yielding=True,
        )

        async def _on_click(event):    # merge_dialog.nml:47
            self.move(1)
            return True
        self.down_button.on_click = _on_click

        self.target.y = 12    # merge_dialog.nml:51
        self.target.label_text = _bind(    # merge_dialog.nml:55
            lambda _o: _tr('~N~ew file'),
            yielding=True,
        )
        self.target.label_width = 12    # merge_dialog.nml:56
        self.target.x = 2    # merge_dialog.nml:53
        self.target.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # merge_dialog.nml:54

        self._navml_built(__class__)
