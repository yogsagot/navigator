# navml: generated
"""Generated from ``viewer_types_page.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # viewer_types_page.nml:1
from navml.widgets.dialog.input_line import InputLine    # viewer_types_page.nml:2
from navml.widgets.dialog.label import Label    # viewer_types_page.nml:3
from navml.widgets.dialog.static_text import StaticText    # viewer_types_page.nml:4
from navigator.widgets.setup.settings_page import SettingsPage    # viewer_types_page.nml:5

__navml_component__ = "ViewerTypesPage"

__all__ = ["ViewerTypesPage"]


class ViewerTypesPage(SettingsPage, _Component):
    """Options > Settings > *Viewer file types*: which files F3 shows rendered --

    a Markdown page, a picture, a spreadsheet, a tree, a database -- and by
    what masks (``[viewer] render_*``, ``*_masks``).  Not DN's: its viewer
    rendered nothing, so these are departures' settings, given a page so that
    none is the ini file's alone.  View > *Markup view* still switches one
    file; this sets what F3 starts with.
    """

    #: The document this class was generated from.
    __navml_source__ = "viewer_types_page.nml"

    help_topic = 'settings.md#viewer-types'    # viewer_types_page.nml:14
    section_name = 'viewer'    # viewer_types_page.nml:15

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('')    # viewer_types_page.nml:18

    #: Ids, annotated so the hand-written half completes them.
    heading: StaticText    # viewer_types_page.nml:22
    masks_heading: StaticText    # viewer_types_page.nml:29
    markdown: CheckBoxes    # viewer_types_page.nml:37
    markdown_masks: InputLine    # viewer_types_page.nml:46
    html: CheckBoxes    # viewer_types_page.nml:53
    html_masks: InputLine    # viewer_types_page.nml:62
    images: CheckBoxes    # viewer_types_page.nml:69
    images_masks: InputLine    # viewer_types_page.nml:78
    tables: CheckBoxes    # viewer_types_page.nml:85
    tables_masks: InputLine    # viewer_types_page.nml:94
    structured: CheckBoxes    # viewer_types_page.nml:101
    structured_masks: InputLine    # viewer_types_page.nml:110
    database_caption: Label    # viewer_types_page.nml:119
    database_masks: InputLine    # viewer_types_page.nml:127

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.heading = StaticText(parent=self)    # viewer_types_page.nml:21
        self.masks_heading = StaticText(parent=self)    # viewer_types_page.nml:28
        self.markdown = CheckBoxes(parent=self)    # viewer_types_page.nml:36
        self.markdown_masks = InputLine(parent=self)    # viewer_types_page.nml:45
        self.html = CheckBoxes(parent=self)    # viewer_types_page.nml:52
        self.html_masks = InputLine(parent=self)    # viewer_types_page.nml:61
        self.images = CheckBoxes(parent=self)    # viewer_types_page.nml:68
        self.images_masks = InputLine(parent=self)    # viewer_types_page.nml:77
        self.tables = CheckBoxes(parent=self)    # viewer_types_page.nml:84
        self.tables_masks = InputLine(parent=self)    # viewer_types_page.nml:93
        self.structured = CheckBoxes(parent=self)    # viewer_types_page.nml:100
        self.structured_masks = InputLine(parent=self)    # viewer_types_page.nml:109
        self.database_caption = Label(parent=self)    # viewer_types_page.nml:118
        self.database_masks = InputLine(parent=self)    # viewer_types_page.nml:126

        self.heading.x = 2    # viewer_types_page.nml:23
        self.heading.y = 1    # viewer_types_page.nml:24
        self.heading.width = 25    # viewer_types_page.nml:25
        self.heading.text = _bind(lambda _o: _tr('F3 renders'), yielding=True)    # viewer_types_page.nml:26

        self.masks_heading.y = 1    # viewer_types_page.nml:30
        self.masks_heading.text = _bind(    # viewer_types_page.nml:34
            lambda _o: _tr('Masks, separated by ;'),
            yielding=True,
        )
        self.masks_heading.x = 28    # viewer_types_page.nml:32
        self.masks_heading.width = _bind(    # viewer_types_page.nml:33
            lambda _o: max(0, _o.parent.width - 30)
        )

        self.markdown.key = 'render_markdown'    # viewer_types_page.nml:38
        self.markdown.x = 2    # viewer_types_page.nml:39
        self.markdown.y = 2    # viewer_types_page.nml:40
        self.markdown.width = 26    # viewer_types_page.nml:41
        self.markdown.height = 1    # viewer_types_page.nml:42
        self.markdown.items = _bind(    # viewer_types_page.nml:43
            lambda _o: [_tr('~M~arkdown')],
            yielding=True,
        )

        self.markdown_masks.key = 'markdown_masks'    # viewer_types_page.nml:47
        self.markdown_masks.x = 28    # viewer_types_page.nml:48
        self.markdown_masks.y = 2    # viewer_types_page.nml:49
        self.markdown_masks.width = _bind(    # viewer_types_page.nml:50
            lambda _o: max(1, _o.parent.width - 30)
        )

        self.html.key = 'render_html'    # viewer_types_page.nml:54
        self.html.x = 2    # viewer_types_page.nml:55
        self.html.y = 3    # viewer_types_page.nml:56
        self.html.width = 26    # viewer_types_page.nml:57
        self.html.height = 1    # viewer_types_page.nml:58
        self.html.items = _bind(lambda _o: [_tr('~H~TML')], yielding=True)    # viewer_types_page.nml:59

        self.html_masks.key = 'html_masks'    # viewer_types_page.nml:63
        self.html_masks.x = 28    # viewer_types_page.nml:64
        self.html_masks.y = 3    # viewer_types_page.nml:65
        self.html_masks.width = _bind(lambda _o: max(1, _o.parent.width - 30))    # viewer_types_page.nml:66

        self.images.key = 'render_images'    # viewer_types_page.nml:70
        self.images.x = 2    # viewer_types_page.nml:71
        self.images.y = 4    # viewer_types_page.nml:72
        self.images.width = 26    # viewer_types_page.nml:73
        self.images.height = 1    # viewer_types_page.nml:74
        self.images.items = _bind(    # viewer_types_page.nml:75
            lambda _o: [_tr('P~i~ctures')],
            yielding=True,
        )

        self.images_masks.key = 'image_masks'    # viewer_types_page.nml:79
        self.images_masks.x = 28    # viewer_types_page.nml:80
        self.images_masks.y = 4    # viewer_types_page.nml:81
        self.images_masks.width = _bind(    # viewer_types_page.nml:82
            lambda _o: max(1, _o.parent.width - 30)
        )

        self.tables.key = 'render_tables'    # viewer_types_page.nml:86
        self.tables.x = 2    # viewer_types_page.nml:87
        self.tables.y = 5    # viewer_types_page.nml:88
        self.tables.width = 26    # viewer_types_page.nml:89
        self.tables.height = 1    # viewer_types_page.nml:90
        self.tables.items = _bind(    # viewer_types_page.nml:91
            lambda _o: [_tr('~T~ables (CSV, TSV)')],
            yielding=True,
        )

        self.tables_masks.key = 'table_masks'    # viewer_types_page.nml:95
        self.tables_masks.x = 28    # viewer_types_page.nml:96
        self.tables_masks.y = 5    # viewer_types_page.nml:97
        self.tables_masks.width = _bind(    # viewer_types_page.nml:98
            lambda _o: max(1, _o.parent.width - 30)
        )

        self.structured.key = 'render_structured'    # viewer_types_page.nml:102
        self.structured.x = 2    # viewer_types_page.nml:103
        self.structured.y = 6    # viewer_types_page.nml:104
        self.structured.width = 26    # viewer_types_page.nml:105
        self.structured.height = 1    # viewer_types_page.nml:106
        self.structured.items = _bind(    # viewer_types_page.nml:107
            lambda _o: [_tr('~S~tructured, as a tree')],
            yielding=True,
        )

        self.structured_masks.key = 'structured_masks'    # viewer_types_page.nml:111
        self.structured_masks.x = 28    # viewer_types_page.nml:112
        self.structured_masks.y = 6    # viewer_types_page.nml:113
        self.structured_masks.width = _bind(    # viewer_types_page.nml:114
            lambda _o: max(1, _o.parent.width - 30)
        )

        self.database_caption.x = 6    # viewer_types_page.nml:120
        self.database_caption.y = 7    # viewer_types_page.nml:121
        self.database_caption.width = 22    # viewer_types_page.nml:122
        self.database_caption.text = _bind(    # viewer_types_page.nml:123
            lambda _o: _tr('SQ~L~ite databases'),
            yielding=True,
        )
        self.database_caption.link = _bind(lambda _o: self.database_masks)    # viewer_types_page.nml:124

        self.database_masks.key = 'database_masks'    # viewer_types_page.nml:128
        self.database_masks.x = 28    # viewer_types_page.nml:129
        self.database_masks.y = 7    # viewer_types_page.nml:130
        self.database_masks.width = _bind(    # viewer_types_page.nml:131
            lambda _o: max(1, _o.parent.width - 30)
        )

        self._navml_built(__class__)
