# navml: generated
"""Generated from ``plugin_report_dialog.nml``.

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
from navml.widgets.dialog.button import Button    # plugin_report_dialog.nml:1
from navml.widgets.dialog.button_row import ButtonRow    # plugin_report_dialog.nml:2
from navml.widgets.dialog.dialog import Dialog    # plugin_report_dialog.nml:3
from navml.widgets.dialog.static_text import StaticText    # plugin_report_dialog.nml:4
from navigator.widgets.shell.error_dialog.trace_list import TraceList    # plugin_report_dialog.nml:5

__navml_component__ = "PluginReportDialog"

__all__ = ["PluginReportDialog"]


class PluginReportDialog(Dialog, _Component):
    """Options > Plugins > *Why...*: why a plugin failed or was left out -- the

    reason the loader gave, and its whole report from ``errors.log`` when it
    wrote one (a failure while importing, registering or starting it: the
    traceback).  *Copy* puts all of it on the clipboard.  As the unexpected
    failure's box shows a traceback, but nothing here ends Navigator.
    """

    #: The document this class was generated from.
    __navml_source__ = "plugin_report_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    summary: StaticText    # plugin_report_dialog.nml:23
    trace: TraceList    # plugin_report_dialog.nml:33
    logged: StaticText    # plugin_report_dialog.nml:42
    copy: Button    # plugin_report_dialog.nml:58
    close_button: Button    # plugin_report_dialog.nml:62

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_copy_click(self, event: _Event) -> bool:    # plugin_report_dialog.nml:58
        """``copy`` raised an event whose handler is ``on_click``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.summary = StaticText(parent=self)    # plugin_report_dialog.nml:22
        self.trace = TraceList(parent=self)    # plugin_report_dialog.nml:32
        self.logged = StaticText(parent=self)    # plugin_report_dialog.nml:41
        _w1 = ButtonRow(parent=self)    # plugin_report_dialog.nml:49
        self.copy = Button(parent=_w1)    # plugin_report_dialog.nml:57
        self.close_button = Button(parent=_w1)    # plugin_report_dialog.nml:61

        self.modal_width = _bind(    # plugin_report_dialog.nml:13
            lambda _o: max(60, min(_o.parent.width - 4, 140)) if _o.parent is not None else 76
        )
        self.modal_height = _bind(    # plugin_report_dialog.nml:14
            lambda _o: max(16, _o.parent.height - 2) if _o.parent is not None else 20
        )
        self.title = _bind(    # plugin_report_dialog.nml:15
            lambda _o: _tr('Why the plugin failed'),
            yielding=True,
        )
        self.help_topic = 'plugins.md#when-a-plugin-fails'    # plugin_report_dialog.nml:16
        self.buttons = 'none'    # plugin_report_dialog.nml:17
        self.first_focus = _bind(lambda _o: self.close_button)    # plugin_report_dialog.nml:18
        self.buttons_row = _bind(lambda _o: (self.copy, self.close_button))    # plugin_report_dialog.nml:19

        self.summary.y = 1    # plugin_report_dialog.nml:24
        self.summary.height = 2    # plugin_report_dialog.nml:25
        self.summary.wrap = True    # plugin_report_dialog.nml:29
        self.summary.x = 2    # plugin_report_dialog.nml:27
        self.summary.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # plugin_report_dialog.nml:28

        self.trace.y = 3    # plugin_report_dialog.nml:34
        self.trace.height = _bind(lambda _o: max(1, _o.parent.height - 9))    # plugin_report_dialog.nml:35
        self.trace.x = 2    # plugin_report_dialog.nml:37
        self.trace.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # plugin_report_dialog.nml:38

        self.logged.height = 1    # plugin_report_dialog.nml:43
        self.logged.x = 2    # plugin_report_dialog.nml:45
        self.logged.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # plugin_report_dialog.nml:46
        self.logged.y = _bind(    # plugin_report_dialog.nml:47
            lambda _o: max(0, _o.parent.height - 5 - _o.height)
        )

        _w1.button_width = 14    # plugin_report_dialog.nml:50
        _w1.spacing = 1    # plugin_report_dialog.nml:51
        _w1.x = 0# plugin_report_dialog.nml:53
        _w1.width = _bind(lambda _o: max(0, _o.parent.width))    # plugin_report_dialog.nml:54
        _w1.y = _bind(lambda _o: max(0, _o.parent.height - 2 - _o.height))    # plugin_report_dialog.nml:55

        self.copy.text = _bind(lambda _o: _tr('~C~opy'), yielding=True)    # plugin_report_dialog.nml:59
        self.copy.on_click = self.on_copy_click    # plugin_report_dialog.nml:58

        self.close_button.text = _bind(lambda _o: _tr('Close'), yielding=True)    # plugin_report_dialog.nml:63
        self.close_button.default = True    # plugin_report_dialog.nml:64

        async def _on_click(event):    # plugin_report_dialog.nml:65
            self.close(None)
            return True
        self.close_button.on_click = _on_click

        self._navml_built(__class__)
