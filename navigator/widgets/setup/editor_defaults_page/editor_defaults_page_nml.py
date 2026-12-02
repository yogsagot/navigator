# navml: generated
"""Generated from ``editor_defaults_page.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # editor_defaults_page.nml:1
from navml.widgets.dialog.choice_field import ChoiceField    # editor_defaults_page.nml:2
from navml.widgets.dialog.label import Label    # editor_defaults_page.nml:3
from navml.widgets.dialog.masked_field import MaskedField    # editor_defaults_page.nml:4
from navml.widgets.dialog.radio_buttons import RadioButtons    # editor_defaults_page.nml:5
from navigator.widgets.setup.settings_page import SettingsPage    # editor_defaults_page.nml:6

__navml_component__ = "EditorDefaultsPage"

__all__ = ["EditorDefaultsPage"]


class EditorDefaultsPage(SettingsPage, _Component):
    """Options > Configuration > Editor/Viewer: DOS Navigator's ``dlgEditorDefaults``.

    The resource's two clusters, four numbers and the line divisor, less *Use
    EMS memory* and *Use XMS memory*.  The numbers are three-digit masked lines
    rather than DN's free input lines, so nothing but a number goes in.  Four
    columns wider than DN's 52.
    The line divisor lists LF first, a departure from DN's CR+LF, CR, LF:
    POSIX's own ending leads.  *Option strip* in each cluster is a departure
    too, the strip being one (``OptionStrip``), and so is *Fallback encoding*,
    what a file that is not UTF-8 is read as (``[editor] fallback_encoding``).
    So is *Tab key inserts tabs* (``[editor] insert_tabs``; DN's Tab wrote
    blanks): the editor cluster is a row taller for it, all below a row down.
    *Line numbers* (``[editor] line_numbers``; DN numbered no lines) fills
    the cluster's last place, with no hot key: the page has no letter of it left.
    *Language server* (``[editor] language_servers``, asked for; DN knew none)
    makes the cluster a row taller, all below a row down, again with no hot key.
    """

    #: The document this class was generated from.
    __navml_source__ = "editor_defaults_page.nml"

    help_topic = 'settings.md#editorviewer'    # editor_defaults_page.nml:25
    section_name = 'editor'    # editor_defaults_page.nml:26

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('')    # editor_defaults_page.nml:29

    #: Ids, annotated so the hand-written half completes them.
    editor_caption: Label    # editor_defaults_page.nml:32
    editor: CheckBoxes    # editor_defaults_page.nml:40
    viewer_caption: Label    # editor_defaults_page.nml:50
    viewer: CheckBoxes    # editor_defaults_page.nml:58
    left_margin: MaskedField    # editor_defaults_page.nml:67
    right_margin: MaskedField    # editor_defaults_page.nml:79
    paragraph: MaskedField    # editor_defaults_page.nml:91
    tab_size: MaskedField    # editor_defaults_page.nml:103
    divisor_caption: Label    # editor_defaults_page.nml:115
    line_divisor: RadioButtons    # editor_defaults_page.nml:123
    encoding_caption: Label    # editor_defaults_page.nml:135
    fallback_encoding: ChoiceField    # editor_defaults_page.nml:144

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.editor_caption = Label(parent=self)    # editor_defaults_page.nml:31
        self.editor = CheckBoxes(parent=self)    # editor_defaults_page.nml:39
        self.viewer_caption = Label(parent=self)    # editor_defaults_page.nml:49
        self.viewer = CheckBoxes(parent=self)    # editor_defaults_page.nml:57
        self.left_margin = MaskedField(parent=self)    # editor_defaults_page.nml:66
        self.right_margin = MaskedField(parent=self)    # editor_defaults_page.nml:78
        self.paragraph = MaskedField(parent=self)    # editor_defaults_page.nml:90
        self.tab_size = MaskedField(parent=self)    # editor_defaults_page.nml:102
        self.divisor_caption = Label(parent=self)    # editor_defaults_page.nml:114
        self.line_divisor = RadioButtons(parent=self)    # editor_defaults_page.nml:122
        self.encoding_caption = Label(parent=self)    # editor_defaults_page.nml:134
        self.fallback_encoding = ChoiceField(parent=self)    # editor_defaults_page.nml:143

        self.editor_caption.x = 2    # editor_defaults_page.nml:33
        self.editor_caption.y = 1    # editor_defaults_page.nml:34
        self.editor_caption.width = 16    # editor_defaults_page.nml:35
        self.editor_caption.text = _bind(    # editor_defaults_page.nml:36
            lambda _o: _tr('Editor options'),
            yielding=True,
        )
        self.editor_caption.link = _bind(lambda _o: self.editor)    # editor_defaults_page.nml:37

        self.editor.key = 'OPTIONS'    # editor_defaults_page.nml:41
        self.editor.y = 2    # editor_defaults_page.nml:42
        self.editor.height = 9    # editor_defaults_page.nml:43
        self.editor.items = _bind(    # editor_defaults_page.nml:47
            lambda _o: [_tr('~C~reate backup files'), _tr('~B~ackspace unindents'), _tr('Au~t~oBrackets'), _tr('~A~uto indent'), _tr('A~u~towrap'), _tr('~J~ustify on wrap'), _tr('~V~ertical blocks'), _tr('Opti~m~al fill'), _tr('~H~ighlight line'), _tr('H~i~ghlight column'), _tr('~P~ersistent blocks'), _tr('~O~verwrite blocks'), _tr('Lock ~f~ile'), _tr('Tab ~k~ey inserts tabs'), _tr('Line numbers'), _tr('Language server'), _tr('Option ~s~trip')],
            yielding=True,
        )
        self.editor.x = 2    # editor_defaults_page.nml:45
        self.editor.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # editor_defaults_page.nml:46

        self.viewer_caption.x = 2    # editor_defaults_page.nml:51
        self.viewer_caption.y = 12    # editor_defaults_page.nml:52
        self.viewer_caption.width = 16    # editor_defaults_page.nml:53
        self.viewer_caption.text = _bind(    # editor_defaults_page.nml:54
            lambda _o: _tr('Viewer options'),
            yielding=True,
        )
        self.viewer_caption.link = _bind(lambda _o: self.viewer)    # editor_defaults_page.nml:55

        self.viewer.key = 'viewer.OPTIONS'    # editor_defaults_page.nml:59
        self.viewer.x = 2    # editor_defaults_page.nml:60
        self.viewer.y = 13    # editor_defaults_page.nml:61
        self.viewer.width = 26    # editor_defaults_page.nml:62
        self.viewer.height = 3    # editor_defaults_page.nml:63
        self.viewer.items = _bind(    # editor_defaults_page.nml:64
            lambda _o: [_tr('He~x~ mode'), _tr('~W~rap lines'), _tr('Optio~n~ strip')],
            yielding=True,
        )

        self.left_margin.key = 'left_margin'    # editor_defaults_page.nml:68
        self.left_margin.x = 30    # editor_defaults_page.nml:69
        self.left_margin.y = 12    # editor_defaults_page.nml:70
        self.left_margin.width = 20    # editor_defaults_page.nml:71
        self.left_margin.label_text = _bind(    # editor_defaults_page.nml:72
            lambda _o: _tr('~L~eft margin'),
            yielding=True,
        )
        self.left_margin.label_width = 15    # editor_defaults_page.nml:73
        self.left_margin.mask = '999'    # editor_defaults_page.nml:74
        self.left_margin.page_keys = False    # editor_defaults_page.nml:76

        self.right_margin.key = 'right_margin'    # editor_defaults_page.nml:80
        self.right_margin.x = 30    # editor_defaults_page.nml:81
        self.right_margin.y = 13    # editor_defaults_page.nml:82
        self.right_margin.width = 20    # editor_defaults_page.nml:83
        self.right_margin.label_text = _bind(    # editor_defaults_page.nml:84
            lambda _o: _tr('~R~ight margin'),
            yielding=True,
        )
        self.right_margin.label_width = 15    # editor_defaults_page.nml:85
        self.right_margin.mask = '999'    # editor_defaults_page.nml:86
        self.right_margin.page_keys = False    # editor_defaults_page.nml:88

        self.paragraph.key = 'paragraph'    # editor_defaults_page.nml:92
        self.paragraph.x = 30    # editor_defaults_page.nml:93
        self.paragraph.y = 14    # editor_defaults_page.nml:94
        self.paragraph.width = 20    # editor_defaults_page.nml:95
        self.paragraph.label_text = _bind(    # editor_defaults_page.nml:96
            lambda _o: _tr('Para~g~raph'),
            yielding=True,
        )
        self.paragraph.label_width = 15    # editor_defaults_page.nml:97
        self.paragraph.mask = '999'    # editor_defaults_page.nml:98
        self.paragraph.page_keys = False    # editor_defaults_page.nml:100

        self.tab_size.key = 'tab_size'    # editor_defaults_page.nml:104
        self.tab_size.x = 30    # editor_defaults_page.nml:105
        self.tab_size.y = 15    # editor_defaults_page.nml:106
        self.tab_size.width = 20    # editor_defaults_page.nml:107
        self.tab_size.label_text = _bind(    # editor_defaults_page.nml:108
            lambda _o: _tr('Tab si~z~e'),
            yielding=True,
        )
        self.tab_size.label_width = 15    # editor_defaults_page.nml:109
        self.tab_size.mask = '999'    # editor_defaults_page.nml:110
        self.tab_size.page_keys = False    # editor_defaults_page.nml:112

        self.divisor_caption.x = 2    # editor_defaults_page.nml:116
        self.divisor_caption.y = 16    # editor_defaults_page.nml:117
        self.divisor_caption.width = 24    # editor_defaults_page.nml:118
        self.divisor_caption.text = _bind(    # editor_defaults_page.nml:119
            lambda _o: _tr('Line ~d~ivisor (editor)'),
            yielding=True,
        )
        self.divisor_caption.link = _bind(lambda _o: self.line_divisor)    # editor_defaults_page.nml:120

        self.line_divisor.key = 'line_divisor'    # editor_defaults_page.nml:124
        self.line_divisor.x = 2    # editor_defaults_page.nml:125
        self.line_divisor.y = 17    # editor_defaults_page.nml:126
        self.line_divisor.width = 26    # editor_defaults_page.nml:127
        self.line_divisor.height = 1    # editor_defaults_page.nml:128
        self.line_divisor.items = _bind(    # editor_defaults_page.nml:129
            lambda _o: [_tr('LF'), _tr('CR+LF'), _tr('CR')],
            yielding=True,
        )

        self.encoding_caption.y = 16    # editor_defaults_page.nml:136
        self.encoding_caption.text = _bind(    # editor_defaults_page.nml:140
            lambda _o: _tr('Fallback ~e~ncoding'),
            yielding=True,
        )
        self.encoding_caption.link = _bind(    # editor_defaults_page.nml:141
            lambda _o: self.fallback_encoding.entry
        )
        self.encoding_caption.x = 30    # editor_defaults_page.nml:138
        self.encoding_caption.width = _bind(    # editor_defaults_page.nml:139
            lambda _o: max(0, _o.parent.width - 32)
        )

        self.fallback_encoding.y = 17    # editor_defaults_page.nml:145
        self.fallback_encoding.label_text = ''    # editor_defaults_page.nml:149
        self.fallback_encoding.label_width = 0    # editor_defaults_page.nml:150
        self.fallback_encoding.x = 30    # editor_defaults_page.nml:147
        self.fallback_encoding.width = _bind(    # editor_defaults_page.nml:148
            lambda _o: max(0, _o.parent.width - 32)
        )

        self._navml_built(__class__)
