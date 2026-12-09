# navml: generated
"""Generated from ``cron_window.nml``.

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
from navigator.widgets.manager.commands import Rescan    # cron_window.nml:1
from navigator_plugin_cron.commands import CronEdit, CronLog, CronNew, CronRunNow    # cron_window.nml:2
from navigator_plugin_cron.cron_list import CronList    # cron_window.nml:3
from navml.commands import CloseWindow    # cron_window.nml:4
from navml.widgets.dialog.button import Button    # cron_window.nml:5
from navml.widgets.dialog.static_text import StaticText    # cron_window.nml:6
from navml.widgets.menu.menu_item import MenuItem    # cron_window.nml:7
from navml.widgets.menu.menu_line import MenuLine    # cron_window.nml:8
from navml.widgets.menu.sub_menu import SubMenu    # cron_window.nml:9
from navml.widgets.window import Window    # cron_window.nml:10

__navml_component__ = "CronWindow"

__all__ = ["CronWindow"]


class CronWindow(Window, _Component):
    """Utilities > Cron jobs and timers: everything that runs on a schedule --

    the user's crontab, the system's crontabs and systemd's timers -- a row
    each, the next to run first.  Laid out as Services is.
    """

    #: The document this class was generated from.
    __navml_source__ = "cron_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # cron_window.nml:20
        'escape': CloseWindow,    # cron_window.nml:21
        'ctrl+r': Rescan,    # cron_window.nml:22
        'f3': CronLog,    # cron_window.nml:23
        'f4': CronEdit,    # cron_window.nml:24
        'f5': CronRunNow,    # cron_window.nml:25
        'insert': CronNew,    # cron_window.nml:26
    }

    #: Ids, annotated so the hand-written half completes them.
    jobs: CronList    # cron_window.nml:38
    status: StaticText    # cron_window.nml:47
    new_button: Button    # cron_window.nml:54
    edit_button: Button    # cron_window.nml:64
    log_button: Button    # cron_window.nml:75
    run_button: Button    # cron_window.nml:85
    close_button: Button    # cron_window.nml:95
    cron_menu: SubMenu    # cron_window.nml:105

    #: The commands this component handles.
    async def on_rescan(self, event: _Any) -> bool:    # cron_window.nml:29
        """``Rescan``."""
        self.reload()
        return True

    async def on_cron_edit(self, event: _Any) -> bool:    # cron_window.nml:30
        """``CronEdit``."""
        self.spawn(self.edit())
        return True

    async def on_cron_new(self, event: _Any) -> bool:    # cron_window.nml:31
        """``CronNew``."""
        self.spawn(self.new_job())
        return True

    async def on_cron_log(self, event: _Any) -> bool:    # cron_window.nml:32
        """``CronLog``."""
        self.spawn(self.log())
        return True

    async def on_cron_run_now(self, event: _Any) -> bool:    # cron_window.nml:33
        """``CronRunNow``."""
        self.spawn(self.run_now())
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_jobs_chosen(self, event: _Event) -> bool:    # cron_window.nml:38
        """``jobs`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_jobs_sort_chosen(self, event: _Event) -> bool:    # cron_window.nml:38
        """``jobs`` raised an event whose handler is ``on_sort_chosen``."""
        return False

    async def on_new_button_click(self, event: _Event) -> bool:    # cron_window.nml:54
        """``new_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_edit_button_click(self, event: _Event) -> bool:    # cron_window.nml:64
        """``edit_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_log_button_click(self, event: _Event) -> bool:    # cron_window.nml:75
        """``log_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_run_button_click(self, event: _Event) -> bool:    # cron_window.nml:85
        """``run_button`` raised an event whose handler is ``on_click``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.jobs = CronList(parent=self)    # cron_window.nml:37
        self.status = StaticText(parent=self)    # cron_window.nml:46
        self.new_button = Button(parent=self)    # cron_window.nml:53
        self.edit_button = Button(parent=self)    # cron_window.nml:63
        self.log_button = Button(parent=self)    # cron_window.nml:74
        self.run_button = Button(parent=self)    # cron_window.nml:84
        self.close_button = Button(parent=self)    # cron_window.nml:94
        self.cron_menu = SubMenu(parent=self)    # cron_window.nml:104
        _w1 = MenuItem(parent=self.cron_menu)    # cron_window.nml:106
        _w2 = MenuLine(parent=self.cron_menu)    # cron_window.nml:107
        _w3 = MenuItem(parent=self.cron_menu)    # cron_window.nml:108
        _w4 = MenuItem(parent=self.cron_menu)    # cron_window.nml:109
        _w5 = MenuItem(parent=self.cron_menu)    # cron_window.nml:110
        _w6 = MenuItem(parent=self.cron_menu)    # cron_window.nml:111
        _w7 = MenuLine(parent=self.cron_menu)    # cron_window.nml:112
        _w8 = MenuItem(parent=self.cron_menu)    # cron_window.nml:113

        self.help_topic = 'plugin_cron/README.md#the-window'    # cron_window.nml:16
        self.title = _bind(    # cron_window.nml:17
            lambda _o: _tr('Cron Jobs and Timers'),
            yielding=True,
        )
        self.min_width = 70    # cron_window.nml:18
        self.first_focus = _bind(lambda _o: self.jobs)    # cron_window.nml:35

        self.jobs.framed = False    # cron_window.nml:39
        self.jobs.x = 1    # cron_window.nml:41
        self.jobs.width = _bind(lambda _o: max(0, _o.parent.width - 1))    # cron_window.nml:42
        self.jobs.y = 1    # cron_window.nml:43
        self.jobs.height = _bind(lambda _o: max(0, _o.parent.height - 5))    # cron_window.nml:44
        self.jobs.on_chosen = self.on_jobs_chosen    # cron_window.nml:38
        self.jobs.on_sort_chosen = self.on_jobs_sort_chosen    # cron_window.nml:38

        self.status.x = 2    # cron_window.nml:49
        self.status.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # cron_window.nml:50
        self.status.y = _bind(    # cron_window.nml:51
            lambda _o: max(0, _o.parent.height - 3 - _o.height)
        )

        self.new_button.text = _bind(lambda _o: _tr('~N~ew'), yielding=True)    # cron_window.nml:55
        self.new_button.width = _bind(    # cron_window.nml:56
            lambda _o: self.caption_width(_o.text) + 5
        )
        self.new_button.height = 2    # cron_window.nml:57
        self.new_button.command = CronNew    # cron_window.nml:61
        self.new_button.x = _bind(    # cron_window.nml:59
            lambda _o: max(0, self.edit_button.x - 1 - _o.width)
        )
        self.new_button.y = _bind(    # cron_window.nml:60
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.new_button.on_click = self.on_new_button_click    # cron_window.nml:54

        self.edit_button.text = _bind(lambda _o: _tr('~E~dit'), yielding=True)    # cron_window.nml:65
        self.edit_button.default = True    # cron_window.nml:66
        self.edit_button.width = _bind(    # cron_window.nml:67
            lambda _o: self.caption_width(_o.text) + 5
        )
        self.edit_button.height = 2    # cron_window.nml:68
        self.edit_button.command = CronEdit    # cron_window.nml:72
        self.edit_button.x = _bind(    # cron_window.nml:70
            lambda _o: max(0, self.log_button.x - 1 - _o.width)
        )
        self.edit_button.y = _bind(    # cron_window.nml:71
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.edit_button.on_click = self.on_edit_button_click    # cron_window.nml:64

        self.log_button.text = _bind(lambda _o: _tr('~L~og'), yielding=True)    # cron_window.nml:76
        self.log_button.width = _bind(    # cron_window.nml:77
            lambda _o: self.caption_width(_o.text) + 5
        )
        self.log_button.height = 2    # cron_window.nml:78
        self.log_button.command = CronLog    # cron_window.nml:82
        self.log_button.x = _bind(    # cron_window.nml:80
            lambda _o: max(0, self.run_button.x - 1 - _o.width)
        )
        self.log_button.y = _bind(    # cron_window.nml:81
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.log_button.on_click = self.on_log_button_click    # cron_window.nml:75

        self.run_button.text = _bind(    # cron_window.nml:86
            lambda _o: _tr('~R~un now'),
            yielding=True,
        )
        self.run_button.width = _bind(    # cron_window.nml:87
            lambda _o: self.caption_width(_o.text) + 5
        )
        self.run_button.height = 2    # cron_window.nml:88
        self.run_button.command = CronRunNow    # cron_window.nml:92
        self.run_button.x = _bind(    # cron_window.nml:90
            lambda _o: max(0, self.close_button.x - 1 - _o.width)
        )
        self.run_button.y = _bind(    # cron_window.nml:91
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.run_button.on_click = self.on_run_button_click    # cron_window.nml:85

        self.close_button.text = _bind(lambda _o: _tr('Close'), yielding=True)    # cron_window.nml:96
        self.close_button.width = _bind(    # cron_window.nml:97
            lambda _o: self.caption_width(_o.text) + 5
        )
        self.close_button.height = 2    # cron_window.nml:98
        self.close_button.x = _bind(    # cron_window.nml:100
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )
        self.close_button.y = _bind(    # cron_window.nml:101
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        async def _on_click(event):    # cron_window.nml:102
            self.request_close()
            return True
        self.close_button.on_click = _on_click

        self.cron_menu.text = _bind(lambda _o: _tr('~C~ron'), yielding=True)    # cron_window.nml:104
        self.cron_menu.after = 'File'    # cron_window.nml:104

        _w1.text = _bind(lambda _o: _tr('~R~e-read'), yielding=True)    # cron_window.nml:106
        _w1.command = Rescan    # cron_window.nml:106
        _w1.key = 'Ctrl-R'    # cron_window.nml:106

        _w3.text = _bind(lambda _o: _tr('~N~ew job...'), yielding=True)    # cron_window.nml:108
        _w3.command = CronNew    # cron_window.nml:108
        _w3.key = 'Ins'    # cron_window.nml:108

        _w4.text = _bind(lambda _o: _tr('~E~dit job'), yielding=True)    # cron_window.nml:109
        _w4.command = CronEdit    # cron_window.nml:109
        _w4.key = 'F4'    # cron_window.nml:109

        _w5.text = _bind(lambda _o: _tr('~L~og'), yielding=True)    # cron_window.nml:110
        _w5.command = CronLog    # cron_window.nml:110
        _w5.key = 'F3'    # cron_window.nml:110

        _w6.text = _bind(lambda _o: _tr('R~u~n now'), yielding=True)    # cron_window.nml:111
        _w6.command = CronRunNow    # cron_window.nml:111
        _w6.key = 'F5'    # cron_window.nml:111

        _w8.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # cron_window.nml:113
        _w8.command = CloseWindow    # cron_window.nml:113

        self._navml_built(__class__)
