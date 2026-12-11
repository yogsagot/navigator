# navml: generated
"""Generated from ``history_window.nml``.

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

from navml.component import Component as _Component
from navml.commands import CloseWindow    # history_window.nml:1
from navml.widgets.dialog.button import Button    # history_window.nml:2
from navml.widgets.dialog.field import Field    # history_window.nml:3
from navml.widgets.dialog.list_viewer import ListViewer    # history_window.nml:4
from navml.widgets.dialog.static_text import StaticText    # history_window.nml:5
from navml.widgets.menu.menu_item import MenuItem    # history_window.nml:6
from navml.widgets.menu.menu_line import MenuLine    # history_window.nml:7
from navml.widgets.menu.sub_menu import SubMenu    # history_window.nml:8
from navml.widgets.window import Window    # history_window.nml:9
from navigator_plugin_api.commands import ClearHistory, DeleteHistoryEntry, OpenHistoryEntry, ViewHistoryResponse    # history_window.nml:10

__navml_component__ = "HistoryWindow"

__all__ = ["HistoryWindow"]


class HistoryWindow(Window, _Component):
    """What the API client sent, newest first (not DN's: a departure, asked

    for): when, the method, the status, how long, the URL as sent.  The filter
    keeps the lines holding what is typed in it.  Enter opens the request as it
    was sent -- unsaved, its answer shown -- F3 shows the answer, Del deletes
    the entry, *Clear* every one.
    """

    #: The document this class was generated from.
    __navml_source__ = "history_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # history_window.nml:21
        'escape': CloseWindow,    # history_window.nml:22
        'enter': OpenHistoryEntry,    # history_window.nml:23
        'f3': ViewHistoryResponse,    # history_window.nml:24
        'delete': DeleteHistoryEntry,    # history_window.nml:25
    }

    #: Ids, annotated so the hand-written half completes them.
    filter: Field    # history_window.nml:37
    entries: ListViewer    # history_window.nml:46
    status: StaticText    # history_window.nml:55
    clear_button: Button    # history_window.nml:62
    close_button: Button    # history_window.nml:72
    history_menu: SubMenu    # history_window.nml:82

    #: The commands this component handles itself.
    async def on_open_history_entry(self, event: _Any) -> bool:    # history_window.nml:29
        """``OpenHistoryEntry``."""
        self.spawn(self.open_entry())
        return True

    async def on_view_history_response(self, event: _Any) -> bool:    # history_window.nml:30
        """``ViewHistoryResponse``."""
        self.view_response()
        return True

    async def on_delete_history_entry(self, event: _Any) -> bool:    # history_window.nml:31
        """``DeleteHistoryEntry``."""
        self.delete_entry()
        return True

    async def on_clear_history(self, event: _Any) -> bool:    # history_window.nml:32
        """``ClearHistory``."""
        self.spawn(self.clear())
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_clear_button_click(self, event: _Event) -> bool:    # history_window.nml:62
        """``clear_button`` raised an event whose handler is ``on_click``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.filter = Field(parent=self)    # history_window.nml:36
        self.entries = ListViewer(parent=self)    # history_window.nml:45
        self.status = StaticText(parent=self)    # history_window.nml:54
        self.clear_button = Button(parent=self)    # history_window.nml:61
        self.close_button = Button(parent=self)    # history_window.nml:71
        self.history_menu = SubMenu(parent=self)    # history_window.nml:81
        _w1 = MenuItem(parent=self.history_menu)    # history_window.nml:84
        _w2 = MenuItem(parent=self.history_menu)    # history_window.nml:85
        _w3 = MenuLine(parent=self.history_menu)    # history_window.nml:86
        _w4 = MenuItem(parent=self.history_menu)    # history_window.nml:87
        _w5 = MenuItem(parent=self.history_menu)    # history_window.nml:88
        _w6 = MenuLine(parent=self.history_menu)    # history_window.nml:89
        _w7 = MenuItem(parent=self.history_menu)    # history_window.nml:90

        self.help_topic = 'plugin_api/README.md'    # history_window.nml:18
        self.title = _bind(lambda _o: _tr('API history'), yielding=True)    # history_window.nml:19
        self.local_menu = _bind(lambda _o: self.history_menu)    # history_window.nml:34

        self.filter.x = 2    # history_window.nml:38
        self.filter.y = 1    # history_window.nml:39
        self.filter.label_text = _bind(    # history_window.nml:42
            lambda _o: _tr('~F~ilter'),
            yielding=True,
        )
        self.filter.label_width = 8    # history_window.nml:43
        self.filter.width = _bind(    # history_window.nml:41
            lambda _o: max(0, _o.parent.width - 2 - _o.x)
        )

        self.entries.framed = False    # history_window.nml:47
        self.entries.x = 1    # history_window.nml:49
        self.entries.width = _bind(lambda _o: max(0, _o.parent.width - 1))    # history_window.nml:50
        self.entries.y = 2    # history_window.nml:51
        self.entries.height = _bind(lambda _o: max(0, _o.parent.height - 5))    # history_window.nml:52

        self.status.x = 2    # history_window.nml:57
        self.status.width = _bind(lambda _o: max(0, _o.parent.width - 28))    # history_window.nml:58
        self.status.y = _bind(    # history_window.nml:59
            lambda _o: max(0, _o.parent.height - 2 - _o.height)
        )

        self.clear_button.text = _bind(    # history_window.nml:63
            lambda _o: _tr('~C~lear'),
            yielding=True,
        )
        self.clear_button.width = 10    # history_window.nml:64
        self.clear_button.height = 2    # history_window.nml:65
        self.clear_button.command = ClearHistory    # history_window.nml:69
        self.clear_button.x = _bind(    # history_window.nml:67
            lambda _o: max(0, _o.parent.width - 13 - _o.width)
        )
        self.clear_button.y = _bind(    # history_window.nml:68
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.clear_button.on_click = self.on_clear_button_click    # history_window.nml:62

        self.close_button.text = _bind(lambda _o: _tr('Close'), yielding=True)    # history_window.nml:73
        self.close_button.width = 10    # history_window.nml:74
        self.close_button.height = 2    # history_window.nml:75
        self.close_button.x = _bind(    # history_window.nml:77
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )
        self.close_button.y = _bind(    # history_window.nml:78
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        async def _on_click(event):    # history_window.nml:79
            self.request_close()
            return True
        self.close_button.on_click = _on_click

        self.history_menu.text = _bind(    # history_window.nml:81
            lambda _o: _tr('~H~istory'),
            yielding=True,
        )
        self.history_menu.after = 'File'    # history_window.nml:81
        self.history_menu.tooltip = _bind(    # history_window.nml:83
            lambda _o: _tr('Open, look at and delete what the API client sent'),
            yielding=True,
        )

        _w1.text = _bind(lambda _o: _tr('~O~pen request'), yielding=True)    # history_window.nml:84
        _w1.command = OpenHistoryEntry    # history_window.nml:84
        _w1.key = 'Enter'    # history_window.nml:84

        _w2.text = _bind(lambda _o: _tr('~V~iew response'), yielding=True)    # history_window.nml:85
        _w2.command = ViewHistoryResponse    # history_window.nml:85
        _w2.key = 'F3'    # history_window.nml:85

        _w4.text = _bind(lambda _o: _tr('~D~elete entry'), yielding=True)    # history_window.nml:87
        _w4.command = DeleteHistoryEntry    # history_window.nml:87
        _w4.key = 'Del'    # history_window.nml:87

        _w5.text = _bind(lambda _o: _tr('~C~lear history'), yielding=True)    # history_window.nml:88
        _w5.command = ClearHistory    # history_window.nml:88

        _w7.text = _bind(lambda _o: _tr('C~l~ose'), yielding=True)    # history_window.nml:90
        _w7.command = CloseWindow    # history_window.nml:90

        self._navml_built(__class__)
