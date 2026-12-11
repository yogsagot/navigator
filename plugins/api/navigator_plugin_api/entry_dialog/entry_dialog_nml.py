# navml: generated
"""Generated from ``entry_dialog.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # entry_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # entry_dialog.nml:2
from navml.widgets.dialog.field import Field    # entry_dialog.nml:3

__navml_component__ = "EntryDialog"

__all__ = ["EntryDialog"]


class EntryDialog(Dialog, _Component):
    """One ``name: value`` line of a request -- a parameter, a header, a

    variable, a form field, an auth field -- added or changed.  Unticked, the
    line is kept but not sent (Bruno's ``~``).
    """

    #: The document this class was generated from.
    __navml_source__ = "entry_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    entry_name: Field    # entry_dialog.nml:16
    entry_value: Field    # entry_dialog.nml:25
    enabled_box: CheckBoxes    # entry_dialog.nml:34

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.entry_name = Field(parent=self)    # entry_dialog.nml:15
        self.entry_value = Field(parent=self)    # entry_dialog.nml:24
        self.enabled_box = CheckBoxes(parent=self)    # entry_dialog.nml:33

        self.modal_width = 64    # entry_dialog.nml:9
        self.modal_height = 10    # entry_dialog.nml:10
        self.title = _bind(lambda _o: _tr('Entry'), yielding=True)    # entry_dialog.nml:11
        self.help_topic = 'plugin_api/README.md'    # entry_dialog.nml:12
        self.buttons = 'ok-cancel'    # entry_dialog.nml:13

        self.entry_name.y = 1    # entry_dialog.nml:17
        self.entry_name.label_text = _bind(    # entry_dialog.nml:21
            lambda _o: _tr('~N~ame'),
            yielding=True,
        )
        self.entry_name.label_width = 8    # entry_dialog.nml:22
        self.entry_name.x = 2    # entry_dialog.nml:19
        self.entry_name.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # entry_dialog.nml:20

        self.entry_value.y = 3    # entry_dialog.nml:26
        self.entry_value.label_text = _bind(    # entry_dialog.nml:30
            lambda _o: _tr('~V~alue'),
            yielding=True,
        )
        self.entry_value.label_width = 8    # entry_dialog.nml:31
        self.entry_value.x = 2    # entry_dialog.nml:28
        self.entry_value.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # entry_dialog.nml:29

        self.enabled_box.x = 10    # entry_dialog.nml:35
        self.enabled_box.y = 5    # entry_dialog.nml:36
        self.enabled_box.width = 30    # entry_dialog.nml:37
        self.enabled_box.height = 1    # entry_dialog.nml:38
        self.enabled_box.items = _bind(    # entry_dialog.nml:39
            lambda _o: [_tr('~S~ent')],
            yielding=True,
        )

        self._navml_built(__class__)
