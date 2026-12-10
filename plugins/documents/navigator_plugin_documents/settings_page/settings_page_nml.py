# navml: generated
"""Generated from ``settings_page.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # settings_page.nml:1
from navml.widgets.dialog.input_line import InputLine    # settings_page.nml:2
from navml.widgets.dialog.static_text import StaticText    # settings_page.nml:3
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:4

__navml_component__ = "DocumentsSettingsPage"

__all__ = ["DocumentsSettingsPage"]


class DocumentsSettingsPage(SettingsPage, _Component):
    """Options > Settings > Documents: ``[plugin_documents]`` -- whether F3

    renders reStructuredText and PDF, and the masks each takes.  Laid out as
    Navigator's *Viewer file types* page, which had these two rows until the
    formats became this plugin's.  A page a plugin adds
    (``host.register_settings_page``); each control says what it edits.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_documents/README.md'    # settings_page.nml:12
    section_name = 'plugin_documents'    # settings_page.nml:13

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Documents')    # settings_page.nml:16

    #: Ids, annotated so the hand-written half completes them.
    heading: StaticText    # settings_page.nml:19
    masks_heading: StaticText    # settings_page.nml:26
    rst: CheckBoxes    # settings_page.nml:34
    rst_masks: InputLine    # settings_page.nml:43
    pdf: CheckBoxes    # settings_page.nml:50
    pdf_masks: InputLine    # settings_page.nml:59

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.heading = StaticText(parent=self)    # settings_page.nml:18
        self.masks_heading = StaticText(parent=self)    # settings_page.nml:25
        self.rst = CheckBoxes(parent=self)    # settings_page.nml:33
        self.rst_masks = InputLine(parent=self)    # settings_page.nml:42
        self.pdf = CheckBoxes(parent=self)    # settings_page.nml:49
        self.pdf_masks = InputLine(parent=self)    # settings_page.nml:58

        self.heading.x = 2    # settings_page.nml:20
        self.heading.y = 1    # settings_page.nml:21
        self.heading.width = 25    # settings_page.nml:22
        self.heading.text = _bind(lambda _o: _tr('F3 renders'), yielding=True)    # settings_page.nml:23

        self.masks_heading.y = 1    # settings_page.nml:27
        self.masks_heading.text = _bind(    # settings_page.nml:31
            lambda _o: _tr('Masks, separated by ;'),
            yielding=True,
        )
        self.masks_heading.x = 28    # settings_page.nml:29
        self.masks_heading.width = _bind(    # settings_page.nml:30
            lambda _o: max(0, _o.parent.width - 30)
        )

        self.rst.key = 'render_rst'    # settings_page.nml:35
        self.rst.x = 2    # settings_page.nml:36
        self.rst.y = 2    # settings_page.nml:37
        self.rst.width = 26    # settings_page.nml:38
        self.rst.height = 1    # settings_page.nml:39
        self.rst.items = _bind(    # settings_page.nml:40
            lambda _o: [_tr('~r~eStructuredText')],
            yielding=True,
        )

        self.rst_masks.key = 'rst_masks'    # settings_page.nml:44
        self.rst_masks.x = 28    # settings_page.nml:45
        self.rst_masks.y = 2    # settings_page.nml:46
        self.rst_masks.width = _bind(lambda _o: max(1, _o.parent.width - 30))    # settings_page.nml:47

        self.pdf.key = 'render_pdf'    # settings_page.nml:51
        self.pdf.x = 2    # settings_page.nml:52
        self.pdf.y = 3    # settings_page.nml:53
        self.pdf.width = 26    # settings_page.nml:54
        self.pdf.height = 1    # settings_page.nml:55
        self.pdf.items = _bind(lambda _o: [_tr('~P~DF')], yielding=True)    # settings_page.nml:56

        self.pdf_masks.key = 'pdf_masks'    # settings_page.nml:60
        self.pdf_masks.x = 28    # settings_page.nml:61
        self.pdf_masks.y = 3    # settings_page.nml:62
        self.pdf_masks.width = _bind(lambda _o: max(1, _o.parent.width - 30))    # settings_page.nml:63

        self._navml_built(__class__)
