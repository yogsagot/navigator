# navml: generated
"""Generated from ``request_window.nml``.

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
from navml.commands import CloseWindow    # request_window.nml:1
from navml.widgets.dialog.button import Button    # request_window.nml:2
from navml.widgets.dialog.choice_field import ChoiceField    # request_window.nml:3
from navml.widgets.dialog.field import Field    # request_window.nml:4
from navml.widgets.dialog.list_viewer import ListViewer    # request_window.nml:5
from navml.widgets.dialog.static_text import StaticText    # request_window.nml:6
from navml.widgets.dialog.tab_page import TabPage    # request_window.nml:7
from navml.widgets.dialog.tab_view import TabView    # request_window.nml:8
from navml.widgets.menu.menu_item import MenuItem    # request_window.nml:9
from navml.widgets.menu.menu_line import MenuLine    # request_window.nml:10
from navml.widgets.menu.sub_menu import SubMenu    # request_window.nml:11
from navml.widgets.window import Window    # request_window.nml:12
from navigator.widgets.editor.file_editor import FileEditor    # request_window.nml:13
from navigator.widgets.viewer.file_viewer import FileViewer    # request_window.nml:14
from navigator_plugin_api.commands import ResponseTree, SaveRequest, SaveResponse, SendRequest, StopRequest, ViewResponse    # request_window.nml:15
from navigator_plugin_api.entry_pane import EntryPane    # request_window.nml:16

__navml_component__ = "RequestWindow"

__all__ = ["RequestWindow"]


class RequestWindow(Window, _Component):
    """One request of the API client (not DN's: a departure, asked for), as

    Bruno and Postman show one: on top what is sent -- the method, the URL,
    the environment its ``{{variables}}`` come from, and pages for the query,
    the headers, the body, the auth and the request's own variables -- and
    under it what came back: the status line, and pages for the body (F3's
    viewer, JSON coloured, Markdown and HTML rendered) and the headers.

    Ctrl+Enter or *Send* sends it, on a thread (*Stop* ends it); F2 writes it
    back to its ``.bru`` file, what the window does not show -- scripts, tests
    -- kept as it was.  F3 shows the response's body in a viewer window,
    Shift+F3 a JSON body as F3's data tree, Shift+F2 writes it to a file.
    """

    #: The document this class was generated from.
    __navml_source__ = "request_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # request_window.nml:33
        'escape': CloseWindow,    # request_window.nml:34
        'ctrl+enter': SendRequest,    # request_window.nml:35
        'f2': SaveRequest,    # request_window.nml:36
        'f3': ViewResponse,    # request_window.nml:37
        'shift+f3': ResponseTree,    # request_window.nml:38
        'shift+f2': SaveResponse,    # request_window.nml:39
    }

    #: Whether the body is text (json, text, xml): the editor is shown.
    text_body: bool = _reactive(False)    # request_window.nml:53

    #: Whether the body is a form: its fields are shown.
    form_body: bool = _reactive(False)    # request_window.nml:55

    #: Ids, annotated so the hand-written half completes them.
    method: ChoiceField    # request_window.nml:58
    url: Field    # request_window.nml:66
    send_button: Button    # request_window.nml:76
    environment: ChoiceField    # request_window.nml:87
    missing_note: StaticText    # request_window.nml:96
    request_tabs: TabView    # request_window.nml:103
    query_pane: EntryPane    # request_window.nml:112
    headers_pane: EntryPane    # request_window.nml:116
    body_page: TabPage    # request_window.nml:120
    body_kind: ChoiceField    # request_window.nml:124
    body_editor: FileEditor    # request_window.nml:133
    form_pane: EntryPane    # request_window.nml:143
    auth_page: TabPage    # request_window.nml:152
    auth_mode: ChoiceField    # request_window.nml:156
    auth_pane: EntryPane    # request_window.nml:164
    vars_pane: EntryPane    # request_window.nml:172
    status: StaticText    # request_window.nml:177
    response_tabs: TabView    # request_window.nml:184
    response_body_page: TabPage    # request_window.nml:193
    response_viewer: FileViewer    # request_window.nml:197
    response_headers_page: TabPage    # request_window.nml:205
    response_headers: ListViewer    # request_window.nml:209
    request_menu: SubMenu    # request_window.nml:220

    #: The commands this component handles itself.
    async def on_send_request(self, event: _Any) -> bool:    # request_window.nml:43
        """``SendRequest``."""
        self.send()
        return True

    async def on_stop_request(self, event: _Any) -> bool:    # request_window.nml:44
        """``StopRequest``."""
        self.stop()
        return True

    async def on_save_request(self, event: _Any) -> bool:    # request_window.nml:45
        """``SaveRequest``."""
        self.spawn(self.save())
        return True

    async def on_view_response(self, event: _Any) -> bool:    # request_window.nml:46
        """``ViewResponse``."""
        self.view_response()
        return True

    async def on_response_tree(self, event: _Any) -> bool:    # request_window.nml:47
        """``ResponseTree``."""
        self.response_tree()
        return True

    async def on_save_response(self, event: _Any) -> bool:    # request_window.nml:48
        """``SaveResponse``."""
        self.spawn(self.save_response())
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_send_button_click(self, event: _Event) -> bool:    # request_window.nml:76
        """``send_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_query_pane_entries_changed(self, event: _Event) -> bool:    # request_window.nml:112
        """``query_pane`` raised an event whose handler is ``on_entries_changed``."""
        return False

    async def on_headers_pane_entries_changed(self, event: _Event) -> bool:    # request_window.nml:116
        """``headers_pane`` raised an event whose handler is ``on_entries_changed``."""
        return False

    async def on_form_pane_entries_changed(self, event: _Event) -> bool:    # request_window.nml:143
        """``form_pane`` raised an event whose handler is ``on_entries_changed``."""
        return False

    async def on_auth_pane_entries_changed(self, event: _Event) -> bool:    # request_window.nml:164
        """``auth_pane`` raised an event whose handler is ``on_entries_changed``."""
        return False

    async def on_vars_pane_entries_changed(self, event: _Event) -> bool:    # request_window.nml:172
        """``vars_pane`` raised an event whose handler is ``on_entries_changed``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.method = ChoiceField(parent=self)    # request_window.nml:57
        self.url = Field(parent=self)    # request_window.nml:65
        self.send_button = Button(parent=self)    # request_window.nml:75
        self.environment = ChoiceField(parent=self)    # request_window.nml:86
        self.missing_note = StaticText(parent=self)    # request_window.nml:95
        self.request_tabs = TabView(parent=self)    # request_window.nml:102
        self.query_pane = EntryPane(parent=self.request_tabs)    # request_window.nml:111
        self.headers_pane = EntryPane(parent=self.request_tabs)    # request_window.nml:115
        self.body_page = TabPage(parent=self.request_tabs)    # request_window.nml:119
        self.body_kind = ChoiceField(parent=self.body_page)    # request_window.nml:123
        self.body_editor = FileEditor(parent=self.body_page)    # request_window.nml:132
        self.form_pane = EntryPane(parent=self.body_page)    # request_window.nml:142
        self.auth_page = TabPage(parent=self.request_tabs)    # request_window.nml:151
        self.auth_mode = ChoiceField(parent=self.auth_page)    # request_window.nml:155
        self.auth_pane = EntryPane(parent=self.auth_page)    # request_window.nml:163
        self.vars_pane = EntryPane(parent=self.request_tabs)    # request_window.nml:171
        self.status = StaticText(parent=self)    # request_window.nml:176
        self.response_tabs = TabView(parent=self)    # request_window.nml:183
        self.response_body_page = TabPage(parent=self.response_tabs)    # request_window.nml:192
        self.response_viewer = FileViewer(parent=self.response_body_page)    # request_window.nml:196
        self.response_headers_page = TabPage(parent=self.response_tabs)    # request_window.nml:204
        self.response_headers = ListViewer(parent=self.response_headers_page)    # request_window.nml:208
        self.request_menu = SubMenu(parent=self)    # request_window.nml:219
        _w1 = MenuItem(parent=self.request_menu)    # request_window.nml:222
        _w2 = MenuItem(parent=self.request_menu)    # request_window.nml:223
        _w3 = MenuItem(parent=self.request_menu)    # request_window.nml:224
        _w4 = MenuLine(parent=self.request_menu)    # request_window.nml:225
        _w5 = MenuItem(parent=self.request_menu)    # request_window.nml:226
        _w6 = MenuItem(parent=self.request_menu)    # request_window.nml:227
        _w7 = MenuItem(parent=self.request_menu)    # request_window.nml:228
        _w8 = MenuLine(parent=self.request_menu)    # request_window.nml:229
        _w9 = MenuItem(parent=self.request_menu)    # request_window.nml:230

        self.help_topic = 'plugin_api/README.md'    # request_window.nml:30
        self.title = _bind(lambda _o: _tr('Request'), yielding=True)    # request_window.nml:31
        self.local_menu = _bind(lambda _o: self.request_menu)    # request_window.nml:50

        self.method.x = 2    # request_window.nml:59
        self.method.y = 1    # request_window.nml:60
        self.method.width = 19    # request_window.nml:61
        self.method.label_text = _bind(    # request_window.nml:62
            lambda _o: _tr('~M~ethod'),
            yielding=True,
        )
        self.method.label_width = 8    # request_window.nml:63

        self.url.x = 22    # request_window.nml:67
        self.url.y = 1    # request_window.nml:68
        self.url.label_text = _bind(lambda _o: _tr('~U~RL'), yielding=True)    # request_window.nml:71
        self.url.label_width = 4    # request_window.nml:72
        self.url.history_id = 'plugin_api_url'    # request_window.nml:73
        self.url.width = _bind(lambda _o: max(0, _o.parent.width - 13 - _o.x))    # request_window.nml:70

        self.send_button.text = _bind(lambda _o: _tr('~S~end'), yielding=True)    # request_window.nml:77
        self.send_button.default = True    # request_window.nml:78
        self.send_button.y = 1    # request_window.nml:79
        self.send_button.width = 10    # request_window.nml:80
        self.send_button.height = 2    # request_window.nml:81
        self.send_button.command = SendRequest    # request_window.nml:84
        self.send_button.x = _bind(    # request_window.nml:83
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )
        self.send_button.on_click = self.on_send_button_click    # request_window.nml:76

        self.environment.x = 2    # request_window.nml:88
        self.environment.y = 2    # request_window.nml:89
        self.environment.width = 42    # request_window.nml:90
        self.environment.label_text = _bind(    # request_window.nml:91
            lambda _o: _tr('En~v~ironment'),
            yielding=True,
        )
        self.environment.label_width = 13    # request_window.nml:92

        self.missing_note.x = 46    # request_window.nml:97
        self.missing_note.y = 2    # request_window.nml:98
        self.missing_note.width = _bind(    # request_window.nml:100
            lambda _o: max(0, _o.parent.width - 14 - _o.x)
        )

        self.request_tabs.y = 4    # request_window.nml:104
        self.request_tabs.height = _bind(    # request_window.nml:105
            lambda _o: max(6, (_o.parent.height - 7) // 2)
        )
        self.request_tabs.side = 'simple'    # request_window.nml:109
        self.request_tabs.x = 1    # request_window.nml:107
        self.request_tabs.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # request_window.nml:108

        self.query_pane.title = _bind(lambda _o: _tr('Params'), yielding=True)    # request_window.nml:113
        self.query_pane.on_entries_changed = self.on_query_pane_entries_changed    # request_window.nml:112

        self.headers_pane.title = _bind(    # request_window.nml:117
            lambda _o: _tr('Headers'),
            yielding=True,
        )
        self.headers_pane.on_entries_changed = self.on_headers_pane_entries_changed    # request_window.nml:116

        self.body_page.title = _bind(lambda _o: _tr('Body'), yielding=True)    # request_window.nml:121

        self.body_kind.x = 0    # request_window.nml:125
        self.body_kind.y = 0    # request_window.nml:126
        self.body_kind.width = 34    # request_window.nml:127
        self.body_kind.label_text = _bind(    # request_window.nml:128
            lambda _o: _tr('~K~ind'),
            yielding=True,
        )
        self.body_kind.label_width = 6    # request_window.nml:129

        self.body_editor.visible = _bind(lambda _o: self.text_body)    # request_window.nml:134
        self.body_editor.y = 1    # request_window.nml:135
        self.body_editor.x = 0    # request_window.nml:137
        self.body_editor.width = _bind(lambda _o: max(0, _o.parent.width))    # request_window.nml:138
        self.body_editor.height = _bind(    # request_window.nml:139
            lambda _o: max(0, _o.parent.height - _o.y)
        )

        self.form_pane.visible = _bind(lambda _o: self.form_body)    # request_window.nml:144
        self.form_pane.y = 1    # request_window.nml:145
        self.form_pane.x = 0    # request_window.nml:147
        self.form_pane.width = _bind(lambda _o: max(0, _o.parent.width))    # request_window.nml:148
        self.form_pane.height = _bind(    # request_window.nml:149
            lambda _o: max(0, _o.parent.height - _o.y)
        )
        self.form_pane.on_entries_changed = self.on_form_pane_entries_changed    # request_window.nml:143

        self.auth_page.title = _bind(lambda _o: _tr('Auth'), yielding=True)    # request_window.nml:153

        self.auth_mode.x = 0    # request_window.nml:157
        self.auth_mode.y = 0    # request_window.nml:158
        self.auth_mode.width = 34    # request_window.nml:159
        self.auth_mode.label_text = _bind(    # request_window.nml:160
            lambda _o: _tr('M~o~de'),
            yielding=True,
        )
        self.auth_mode.label_width = 6    # request_window.nml:161

        self.auth_pane.y = 1    # request_window.nml:165
        self.auth_pane.x = 0    # request_window.nml:167
        self.auth_pane.width = _bind(lambda _o: max(0, _o.parent.width))    # request_window.nml:168
        self.auth_pane.height = _bind(    # request_window.nml:169
            lambda _o: max(0, _o.parent.height - _o.y)
        )
        self.auth_pane.on_entries_changed = self.on_auth_pane_entries_changed    # request_window.nml:164

        self.vars_pane.title = _bind(lambda _o: _tr('Vars'), yielding=True)    # request_window.nml:173
        self.vars_pane.on_entries_changed = self.on_vars_pane_entries_changed    # request_window.nml:172

        self.status.y = _bind(    # request_window.nml:178
            lambda _o: self.request_tabs.y + self.request_tabs.height
        )
        self.status.x = 2    # request_window.nml:180
        self.status.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # request_window.nml:181

        self.response_tabs.y = _bind(lambda _o: self.status.y + 1)    # request_window.nml:185
        self.response_tabs.side = 'simple'    # request_window.nml:190
        self.response_tabs.x = 1    # request_window.nml:187
        self.response_tabs.width = _bind(    # request_window.nml:188
            lambda _o: max(0, _o.parent.width - 2)
        )
        self.response_tabs.height = _bind(    # request_window.nml:189
            lambda _o: max(0, _o.parent.height - 1 - _o.y)
        )

        self.response_body_page.title = _bind(    # request_window.nml:194
            lambda _o: _tr('Response'),
            yielding=True,
        )

        self.response_viewer.x = 0    # request_window.nml:199
        self.response_viewer.width = _bind(lambda _o: max(0, _o.parent.width))    # request_window.nml:200
        self.response_viewer.y = 0    # request_window.nml:201
        self.response_viewer.height = _bind(    # request_window.nml:202
            lambda _o: max(0, _o.parent.height)
        )

        self.response_headers_page.title = _bind(    # request_window.nml:206
            lambda _o: _tr('Response headers'),
            yielding=True,
        )

        self.response_headers.framed = False    # request_window.nml:210
        self.response_headers.x = 0    # request_window.nml:212
        self.response_headers.width = _bind(lambda _o: max(0, _o.parent.width))    # request_window.nml:213
        self.response_headers.y = 0    # request_window.nml:214
        self.response_headers.height = _bind(    # request_window.nml:215
            lambda _o: max(0, _o.parent.height)
        )

        self.request_menu.text = _bind(    # request_window.nml:219
            lambda _o: _tr('~R~equest'),
            yielding=True,
        )
        self.request_menu.after = 'File'    # request_window.nml:219
        self.request_menu.tooltip = _bind(    # request_window.nml:221
            lambda _o: _tr('Send, save and look at the request and its response'),
            yielding=True,
        )

        _w1.text = _bind(lambda _o: _tr('~S~end'), yielding=True)    # request_window.nml:222
        _w1.command = SendRequest    # request_window.nml:222
        _w1.key = 'Ctrl-Enter'    # request_window.nml:222

        _w2.text = _bind(lambda _o: _tr('Sto~p~'), yielding=True)    # request_window.nml:223
        _w2.command = StopRequest    # request_window.nml:223

        _w3.text = _bind(lambda _o: _tr('Sa~v~e'), yielding=True)    # request_window.nml:224
        _w3.command = SaveRequest    # request_window.nml:224
        _w3.key = 'F2'    # request_window.nml:224

        _w5.text = _bind(lambda _o: _tr('View ~r~esponse'), yielding=True)    # request_window.nml:226
        _w5.command = ViewResponse    # request_window.nml:226
        _w5.key = 'F3'    # request_window.nml:226

        _w6.text = _bind(lambda _o: _tr('Response as ~t~ree'), yielding=True)    # request_window.nml:227
        _w6.command = ResponseTree    # request_window.nml:227
        _w6.key = 'Shift-F3'    # request_window.nml:227

        _w7.text = _bind(    # request_window.nml:228
            lambda _o: _tr('Save response ~a~s...'),
            yielding=True,
        )
        _w7.command = SaveResponse    # request_window.nml:228
        _w7.key = 'Shift-F2'    # request_window.nml:228

        _w9.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # request_window.nml:230
        _w9.command = CloseWindow    # request_window.nml:230

        self._navml_built(__class__)
