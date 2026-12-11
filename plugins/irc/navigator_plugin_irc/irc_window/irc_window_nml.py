# navml: generated
"""Generated from ``irc_window.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.events import Event as _Event
from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navml.commands import CloseWindow    # irc_window.nml:1
from navml.widgets.dialog.input_line import InputLine    # irc_window.nml:2
from navml.widgets.dialog.static_text import StaticText    # irc_window.nml:3
from navml.widgets.menu.menu_item import MenuItem    # irc_window.nml:4
from navml.widgets.menu.menu_line import MenuLine    # irc_window.nml:5
from navml.widgets.menu.sub_menu import SubMenu    # irc_window.nml:6
from navml.widgets.tab_strip import TabStrip    # irc_window.nml:7
from navml.widgets.window import Window    # irc_window.nml:8
from navigator_plugin_irc.actions import ChangeNick, ChannelList, CloseTab, Disconnect, JoinChannel, NextBuffer, OpenQuery, PreviousBuffer, QueryNick, Reconnect, ToggleAway, WhoisNick    # irc_window.nml:9
from navigator_plugin_irc.log_view import MessageLog    # irc_window.nml:10
from navigator_plugin_irc.nick_list import NickList    # irc_window.nml:11

__navml_component__ = "IrcWindow"

__all__ = ["IrcWindow"]


class IrcWindow(Window, _Component):
    """One IRC network (not DN's: a departure, asked for), as mIRC and HexChat

    show one: a tab for its status and each channel and query, the tab's
    lines with the channel's members beside them, and a line to type in.
    Enter sends what is typed -- words to the tab, or a ``/command`` --,
    Up and Down recall it, Tab completes a nick, a channel or a command;
    PgUp and PgDn scroll, Ctrl+Tab and Alt+1..9 change tabs, Ctrl+W closes one.
    """

    #: The document this class was generated from.
    __navml_source__ = "irc_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # irc_window.nml:34
        'ctrl+tab': NextBuffer,    # irc_window.nml:35
        'ctrl+shift+tab': PreviousBuffer,    # irc_window.nml:36
        'ctrl+w': CloseTab,    # irc_window.nml:37
    }

    #: The tab shown.
    current: int = _reactive(0)    # irc_window.nml:24

    #: Whether the tab shown is a channel: the nick list is beside the lines.
    channel_shown: bool = _reactive(False)    # irc_window.nml:26

    #: The nick list's width, the divider before it included.
    nicks_width: int = _reactive(18)    # irc_window.nml:28

    #: The prompt's width: the nick and ``> ``, set as the nick changes.
    prompt_width: int = _reactive(4)    # irc_window.nml:30

    #: Ids, annotated so the hand-written half completes them.
    tabs: TabStrip    # irc_window.nml:56
    topic: StaticText    # irc_window.nml:65
    log: MessageLog    # irc_window.nml:71
    nicks: NickList    # irc_window.nml:79
    prompt: StaticText    # irc_window.nml:89
    entry: InputLine    # irc_window.nml:95
    irc_menu: SubMenu    # irc_window.nml:102

    #: The commands this component handles.
    async def on_next_buffer(self, event: _Any) -> bool:    # irc_window.nml:40
        """``NextBuffer``."""
        self.step(1)
        return True

    async def on_previous_buffer(self, event: _Any) -> bool:    # irc_window.nml:41
        """``PreviousBuffer``."""
        self.step(-1)
        return True

    async def on_close_tab(self, event: _Any) -> bool:    # irc_window.nml:42
        """``CloseTab``."""
        self.close_tab()
        return True

    async def on_join_channel(self, event: _Any) -> bool:    # irc_window.nml:43
        """``JoinChannel``."""
        self.spawn(self.ask_join())
        return True

    async def on_open_query(self, event: _Any) -> bool:    # irc_window.nml:44
        """``OpenQuery``."""
        self.spawn(self.ask_query())
        return True

    async def on_change_nick(self, event: _Any) -> bool:    # irc_window.nml:45
        """``ChangeNick``."""
        self.spawn(self.ask_nick())
        return True

    async def on_toggle_away(self, event: _Any) -> bool:    # irc_window.nml:46
        """``ToggleAway``."""
        self.spawn(self.toggle_away())
        return True

    async def on_reconnect(self, event: _Any) -> bool:    # irc_window.nml:47
        """``Reconnect``."""
        self.reconnect()
        return True

    async def on_disconnect(self, event: _Any) -> bool:    # irc_window.nml:48
        """``Disconnect``."""
        self.spawn(self.disconnect())
        return True

    async def on_channel_list(self, event: _Any) -> bool:    # irc_window.nml:49
        """``ChannelList``."""
        self.list_channels()
        return True

    async def on_query_nick(self, event: _Any) -> bool:    # irc_window.nml:50
        """``QueryNick``."""
        self.query_nick()
        return True

    async def on_whois_nick(self, event: _Any) -> bool:    # irc_window.nml:51
        """``WhoisNick``."""
        self.whois_nick()
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_tabs_tab_closing(self, event: _Event) -> bool:    # irc_window.nml:56
        """``tabs`` raised an event whose handler is ``on_tab_closing``."""
        return False

    async def on_tabs_tab_moved(self, event: _Event) -> bool:    # irc_window.nml:56
        """``tabs`` raised an event whose handler is ``on_tab_moved``."""
        return False

    async def on_tabs_tab_selected(self, event: _Event) -> bool:    # irc_window.nml:56
        """``tabs`` raised an event whose handler is ``on_tab_selected``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.tabs = TabStrip(parent=self)    # irc_window.nml:55
        self.topic = StaticText(parent=self)    # irc_window.nml:64
        self.log = MessageLog(parent=self)    # irc_window.nml:70
        self.nicks = NickList(parent=self)    # irc_window.nml:78
        self.prompt = StaticText(parent=self)    # irc_window.nml:88
        self.entry = InputLine(parent=self)    # irc_window.nml:94
        self.irc_menu = SubMenu(parent=self)    # irc_window.nml:101
        _w1 = MenuItem(parent=self.irc_menu)    # irc_window.nml:104
        _w2 = MenuItem(parent=self.irc_menu)    # irc_window.nml:105
        _w3 = MenuItem(parent=self.irc_menu)    # irc_window.nml:106
        _w4 = MenuItem(parent=self.irc_menu)    # irc_window.nml:107
        _w5 = MenuItem(parent=self.irc_menu)    # irc_window.nml:108
        _w6 = MenuLine(parent=self.irc_menu)    # irc_window.nml:109
        _w7 = MenuItem(parent=self.irc_menu)    # irc_window.nml:110
        _w8 = MenuItem(parent=self.irc_menu)    # irc_window.nml:111
        _w9 = MenuItem(parent=self.irc_menu)    # irc_window.nml:112
        _w10 = MenuLine(parent=self.irc_menu)    # irc_window.nml:113
        _w11 = MenuItem(parent=self.irc_menu)    # irc_window.nml:114
        _w12 = MenuItem(parent=self.irc_menu)    # irc_window.nml:115
        _w13 = MenuLine(parent=self.irc_menu)    # irc_window.nml:116
        _w14 = MenuItem(parent=self.irc_menu)    # irc_window.nml:117
        _w15 = MenuItem(parent=self.irc_menu)    # irc_window.nml:118
        _w16 = MenuItem(parent=self.irc_menu)    # irc_window.nml:119

        self.help_topic = 'plugin_irc/README.md'    # irc_window.nml:20
        self.title = _bind(lambda _o: _tr('IRC'), yielding=True)    # irc_window.nml:21
        self.first_focus = _bind(lambda _o: self.entry)    # irc_window.nml:32
        self.local_menu = _bind(lambda _o: self.irc_menu)    # irc_window.nml:53

        self.tabs.x = 1    # irc_window.nml:57
        self.tabs.y = 1    # irc_window.nml:58
        self.tabs.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # irc_window.nml:59
        self.tabs.height = 1    # irc_window.nml:60
        self.tabs.current = _bind(lambda _o: self.current)    # irc_window.nml:61
        self.tabs.on_tab_closing = self.on_tabs_tab_closing    # irc_window.nml:56
        self.tabs.on_tab_moved = self.on_tabs_tab_moved    # irc_window.nml:56
        self.tabs.on_tab_selected = self.on_tabs_tab_selected    # irc_window.nml:56

        self.topic.x = 1    # irc_window.nml:66
        self.topic.y = 2    # irc_window.nml:67
        self.topic.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # irc_window.nml:68

        self.log.framed = False    # irc_window.nml:72
        self.log.x = 1    # irc_window.nml:73
        self.log.y = 3    # irc_window.nml:74
        self.log.width = _bind(    # irc_window.nml:75
            lambda _o: max(0, _o.parent.width - 2 - (self.nicks_width if self.channel_shown else 0))
        )
        self.log.height = _bind(lambda _o: max(0, _o.parent.height - 5))    # irc_window.nml:76

        self.nicks.framed = False    # irc_window.nml:80
        self.nicks.visible = _bind(lambda _o: self.channel_shown)    # irc_window.nml:81
        self.nicks.x = _bind(lambda _o: _o.parent.width - self.nicks_width)    # irc_window.nml:82
        self.nicks.y = 3    # irc_window.nml:83
        self.nicks.width = _bind(lambda _o: max(0, self.nicks_width - 1))    # irc_window.nml:84
        self.nicks.height = _bind(lambda _o: max(0, _o.parent.height - 5))    # irc_window.nml:85

        self.prompt.x = 1    # irc_window.nml:90
        self.prompt.y = _bind(lambda _o: _o.parent.height - 2)    # irc_window.nml:91
        self.prompt.width = _bind(lambda _o: self.prompt_width)    # irc_window.nml:92

        self.entry.x = _bind(lambda _o: 1 + self.prompt_width)    # irc_window.nml:96
        self.entry.y = _bind(lambda _o: _o.parent.height - 2)    # irc_window.nml:97
        self.entry.width = _bind(    # irc_window.nml:98
            lambda _o: max(0, _o.parent.width - 2 - self.prompt_width)
        )

        self.irc_menu.text = _bind(lambda _o: _tr('~I~RC'), yielding=True)    # irc_window.nml:101
        self.irc_menu.after = 'File'    # irc_window.nml:101
        self.irc_menu.tooltip = _bind(    # irc_window.nml:103
            lambda _o: _tr("Join channels, talk to nicks, and the network's connection"),
            yielding=True,
        )

        _w1.text = _bind(lambda _o: _tr('~J~oin...'), yielding=True)    # irc_window.nml:104
        _w1.command = JoinChannel    # irc_window.nml:104

        _w2.text = _bind(lambda _o: _tr('Open ~q~uery...'), yielding=True)    # irc_window.nml:105
        _w2.command = OpenQuery    # irc_window.nml:105

        _w3.text = _bind(lambda _o: _tr('~N~ick...'), yielding=True)    # irc_window.nml:106
        _w3.command = ChangeNick    # irc_window.nml:106

        _w4.text = _bind(lambda _o: _tr('~A~way'), yielding=True)    # irc_window.nml:107
        _w4.command = ToggleAway    # irc_window.nml:107

        _w5.text = _bind(lambda _o: _tr('C~h~annel list'), yielding=True)    # irc_window.nml:108
        _w5.command = ChannelList    # irc_window.nml:108

        _w7.text = _bind(lambda _o: _tr('~C~lose tab'), yielding=True)    # irc_window.nml:110
        _w7.command = CloseTab    # irc_window.nml:110
        _w7.key = 'Ctrl-W'    # irc_window.nml:110

        _w8.text = _bind(lambda _o: _tr('Ne~x~t tab'), yielding=True)    # irc_window.nml:111
        _w8.command = NextBuffer    # irc_window.nml:111
        _w8.key = 'Ctrl-Tab'    # irc_window.nml:111

        _w9.text = _bind(lambda _o: _tr('~P~revious tab'), yielding=True)    # irc_window.nml:112
        _w9.command = PreviousBuffer    # irc_window.nml:112
        _w9.key = 'Ctrl-Shift-Tab'    # irc_window.nml:112

        _w11.text = _bind(lambda _o: _tr('Q~u~ery nick'), yielding=True)    # irc_window.nml:114
        _w11.command = QueryNick    # irc_window.nml:114

        _w12.text = _bind(lambda _o: _tr('~W~hois nick'), yielding=True)    # irc_window.nml:115
        _w12.command = WhoisNick    # irc_window.nml:115

        _w14.text = _bind(lambda _o: _tr('~R~econnect'), yielding=True)    # irc_window.nml:117
        _w14.command = Reconnect    # irc_window.nml:117

        _w15.text = _bind(lambda _o: _tr('D~i~sconnect'), yielding=True)    # irc_window.nml:118
        _w15.command = Disconnect    # irc_window.nml:118

        _w16.text = _bind(lambda _o: _tr('C~l~ose'), yielding=True)    # irc_window.nml:119
        _w16.command = CloseWindow    # irc_window.nml:119

        self._navml_built(__class__)
