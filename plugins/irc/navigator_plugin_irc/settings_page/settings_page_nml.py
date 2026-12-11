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
from navml.widgets.dialog.field import Field    # settings_page.nml:2
from navml.widgets.dialog.masked_field import MaskedField    # settings_page.nml:3
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:4

__navml_component__ = "IrcSettingsPage"

__all__ = ["IrcSettingsPage"]


class IrcSettingsPage(SettingsPage, _Component):
    """Options > Settings > IRC client: ``[plugin_irc]`` -- who the user is by

    default, and how the lines are shown, kept and announced.  A page a
    plugin adds (``host.register_settings_page``); each control says what it edits.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_irc/README.md'    # settings_page.nml:10
    section_name = 'plugin_irc'    # settings_page.nml:11

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('IRC client')    # settings_page.nml:14

    #: Ids, annotated so the hand-written half completes them.
    nick: Field    # settings_page.nml:17
    realname: Field    # settings_page.nml:26
    quit_message: Field    # settings_page.nml:35
    highlights: Field    # settings_page.nml:44
    timestamp: Field    # settings_page.nml:53
    scrollback: MaskedField    # settings_page.nml:62
    switches: CheckBoxes    # settings_page.nml:73

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.nick = Field(parent=self)    # settings_page.nml:16
        self.realname = Field(parent=self)    # settings_page.nml:25
        self.quit_message = Field(parent=self)    # settings_page.nml:34
        self.highlights = Field(parent=self)    # settings_page.nml:43
        self.timestamp = Field(parent=self)    # settings_page.nml:52
        self.scrollback = MaskedField(parent=self)    # settings_page.nml:61
        self.switches = CheckBoxes(parent=self)    # settings_page.nml:72

        self.nick.key = 'nick'    # settings_page.nml:18
        self.nick.x = 2    # settings_page.nml:19
        self.nick.y = 1    # settings_page.nml:20
        self.nick.width = 50    # settings_page.nml:21
        self.nick.label_text = _bind(lambda _o: _tr('~N~ick'), yielding=True)    # settings_page.nml:22
        self.nick.label_width = 18    # settings_page.nml:23

        self.realname.key = 'realname'    # settings_page.nml:27
        self.realname.x = 2    # settings_page.nml:28
        self.realname.y = 2    # settings_page.nml:29
        self.realname.width = 50    # settings_page.nml:30
        self.realname.label_text = _bind(    # settings_page.nml:31
            lambda _o: _tr('~R~eal name'),
            yielding=True,
        )
        self.realname.label_width = 18    # settings_page.nml:32

        self.quit_message.key = 'quit_message'    # settings_page.nml:36
        self.quit_message.x = 2    # settings_page.nml:37
        self.quit_message.y = 3    # settings_page.nml:38
        self.quit_message.width = 50    # settings_page.nml:39
        self.quit_message.label_text = _bind(    # settings_page.nml:40
            lambda _o: _tr('~Q~uit message'),
            yielding=True,
        )
        self.quit_message.label_width = 18    # settings_page.nml:41

        self.highlights.key = 'highlights'    # settings_page.nml:45
        self.highlights.x = 2    # settings_page.nml:46
        self.highlights.y = 4    # settings_page.nml:47
        self.highlights.width = 50    # settings_page.nml:48
        self.highlights.label_text = _bind(    # settings_page.nml:49
            lambda _o: _tr('~H~ighlight words'),
            yielding=True,
        )
        self.highlights.label_width = 18    # settings_page.nml:50

        self.timestamp.key = 'timestamp'    # settings_page.nml:54
        self.timestamp.x = 2    # settings_page.nml:55
        self.timestamp.y = 5    # settings_page.nml:56
        self.timestamp.width = 30    # settings_page.nml:57
        self.timestamp.label_text = _bind(    # settings_page.nml:58
            lambda _o: _tr('~T~ime shown as'),
            yielding=True,
        )
        self.timestamp.label_width = 18    # settings_page.nml:59

        self.scrollback.key = 'scrollback'    # settings_page.nml:63
        self.scrollback.x = 2    # settings_page.nml:64
        self.scrollback.y = 6    # settings_page.nml:65
        self.scrollback.width = 26    # settings_page.nml:66
        self.scrollback.label_text = _bind(    # settings_page.nml:67
            lambda _o: _tr('Lines ~k~ept'),
            yielding=True,
        )
        self.scrollback.label_width = 18    # settings_page.nml:68
        self.scrollback.mask = '999999'    # settings_page.nml:69
        self.scrollback.page_keys = False    # settings_page.nml:70

        self.switches.key = 'OPTIONS'    # settings_page.nml:74
        self.switches.x = 2    # settings_page.nml:75
        self.switches.y = 8    # settings_page.nml:76
        self.switches.width = 50    # settings_page.nml:77
        self.switches.height = 5    # settings_page.nml:78
        self.switches.items = _bind(    # settings_page.nml:79
            lambda _o: [_tr('Show mIRC ~c~olours'), _tr('~B~ell on a highlight'), _tr('N~o~tify on a highlight'), _tr('~L~og each tab'), _tr('Connect at ~s~tart')],
            yielding=True,
        )

        self._navml_built(__class__)
