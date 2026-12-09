# navml: generated
"""Generated from ``transform_dialog.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # transform_dialog.nml:1
from navml.widgets.dialog.choice_field import ChoiceField    # transform_dialog.nml:2
from navml.widgets.dialog.dialog import Dialog    # transform_dialog.nml:3
from navml.widgets.dialog.field import Field    # transform_dialog.nml:4
from navml.widgets.dialog.label import Label    # transform_dialog.nml:5
from navml.widgets.dialog.radio_buttons import RadioButtons    # transform_dialog.nml:6

__navml_component__ = "TransformDialog"

__all__ = ["TransformDialog"]


class TransformDialog(Dialog, _Component):
    """Utilities > Photos > Transform pictures: what to do to each selected

    picture -- turn it upright, make it smaller, strip its metadata, save it
    in another format -- and whether the result replaces it or goes beside it.
    """

    #: The document this class was generated from.
    __navml_source__ = "transform_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    operations: CheckBoxes    # transform_dialog.nml:19
    longest: Field    # transform_dialog.nml:27
    kind: ChoiceField    # transform_dialog.nml:36
    quality: Field    # transform_dialog.nml:45
    output_caption: Label    # transform_dialog.nml:54
    output: RadioButtons    # transform_dialog.nml:62
    suffix: Field    # transform_dialog.nml:70

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.operations = CheckBoxes(parent=self)    # transform_dialog.nml:18
        self.longest = Field(parent=self)    # transform_dialog.nml:26
        self.kind = ChoiceField(parent=self)    # transform_dialog.nml:35
        self.quality = Field(parent=self)    # transform_dialog.nml:44
        self.output_caption = Label(parent=self)    # transform_dialog.nml:53
        self.output = RadioButtons(parent=self)    # transform_dialog.nml:61
        self.suffix = Field(parent=self)    # transform_dialog.nml:69

        self.modal_width = 64    # transform_dialog.nml:12
        self.modal_height = 18    # transform_dialog.nml:13
        self.title = _bind(lambda _o: _tr('Transform Pictures'), yielding=True)    # transform_dialog.nml:14
        self.help_topic = 'plugin_photos/README.md#transforming-pictures'    # transform_dialog.nml:15
        self.buttons = 'ok-cancel'    # transform_dialog.nml:16

        self.operations.x = 2    # transform_dialog.nml:20
        self.operations.y = 1    # transform_dialog.nml:21
        self.operations.width = 58    # transform_dialog.nml:22
        self.operations.height = 4    # transform_dialog.nml:23
        self.operations.items = _bind(    # transform_dialog.nml:24
            lambda _o: [_tr('~T~urn upright, as the camera recorded'), _tr('~M~ake smaller'), _tr('~S~trip metadata (EXIF, location, colour profile)'), _tr('~K~eep file times')],
            yielding=True,
        )

        self.longest.y = 6    # transform_dialog.nml:28
        self.longest.label_text = _bind(    # transform_dialog.nml:32
            lambda _o: _tr('~L~ongest side, in pixels'),
            yielding=True,
        )
        self.longest.label_width = 28    # transform_dialog.nml:33
        self.longest.x = 2    # transform_dialog.nml:30
        self.longest.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # transform_dialog.nml:31

        self.kind.y = 7    # transform_dialog.nml:37
        self.kind.label_text = _bind(    # transform_dialog.nml:41
            lambda _o: _tr('~F~ile format'),
            yielding=True,
        )
        self.kind.label_width = 28    # transform_dialog.nml:42
        self.kind.x = 2    # transform_dialog.nml:39
        self.kind.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # transform_dialog.nml:40

        self.quality.y = 8    # transform_dialog.nml:46
        self.quality.label_text = _bind(    # transform_dialog.nml:50
            lambda _o: _tr('JPEG and WebP ~q~uality'),
            yielding=True,
        )
        self.quality.label_width = 28    # transform_dialog.nml:51
        self.quality.x = 2    # transform_dialog.nml:48
        self.quality.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # transform_dialog.nml:49

        self.output_caption.x = 2    # transform_dialog.nml:55
        self.output_caption.y = 10    # transform_dialog.nml:56
        self.output_caption.width = 20    # transform_dialog.nml:57
        self.output_caption.text = _bind(    # transform_dialog.nml:58
            lambda _o: _tr('~W~rite'),
            yielding=True,
        )
        self.output_caption.link = _bind(lambda _o: self.output)    # transform_dialog.nml:59

        self.output.x = 2    # transform_dialog.nml:63
        self.output.y = 11    # transform_dialog.nml:64
        self.output.width = 58    # transform_dialog.nml:65
        self.output.height = 2    # transform_dialog.nml:66
        self.output.items = _bind(    # transform_dialog.nml:67
            lambda _o: [_tr('Over the ~o~riginals'), _tr('New files, the name with a s~u~ffix')],
            yielding=True,
        )

        self.suffix.y = 13    # transform_dialog.nml:71
        self.suffix.label_text = _bind(    # transform_dialog.nml:75
            lambda _o: _tr('Suffi~x~'),
            yielding=True,
        )
        self.suffix.label_width = 28    # transform_dialog.nml:76
        self.suffix.x = 2    # transform_dialog.nml:73
        self.suffix.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # transform_dialog.nml:74

        self._navml_built(__class__)
