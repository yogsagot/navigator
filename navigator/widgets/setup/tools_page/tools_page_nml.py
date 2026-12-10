# navml: generated
"""Generated from ``tools_page.nml``.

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
from navml.widgets.dialog.choice_field import ChoiceField    # tools_page.nml:1
from navml.widgets.dialog.field import Field    # tools_page.nml:2
from navml.widgets.dialog.masked_field import MaskedField    # tools_page.nml:3
from navml.widgets.dialog.static_text import StaticText    # tools_page.nml:4
from navigator.widgets.setup.settings_page import SettingsPage    # tools_page.nml:5

__navml_component__ = "ToolsPage"

__all__ = ["ToolsPage"]


class ToolsPage(SettingsPage, _Component):
    """Options > Settings > *Tools*: how often the Process list, Services and

    the System monitor read again.  Not DN's -- each is a departure's setting
    (``[processes]``, ``[services]``, ``[monitor]``), given a page so that none
    is the ini file's alone (Encryption's identity files are its plugin's page now).  A window open reads its new interval at its next tick.
    """

    #: The document this class was generated from.
    __navml_source__ = "tools_page.nml"

    help_topic = 'settings.md#tools'    # tools_page.nml:12
    section_name = ''    # tools_page.nml:13

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('')    # tools_page.nml:16

    #: Ids, annotated so the hand-written half completes them.
    processes_refresh: MaskedField    # tools_page.nml:19
    processes_unit: StaticText    # tools_page.nml:30
    services_manager: ChoiceField    # tools_page.nml:38
    services_refresh: MaskedField    # tools_page.nml:47
    services_unit: StaticText    # tools_page.nml:58
    journal_lines: MaskedField    # tools_page.nml:66
    monitor_refresh: MaskedField    # tools_page.nml:77
    monitor_unit: StaticText    # tools_page.nml:88

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.processes_refresh = MaskedField(parent=self)    # tools_page.nml:18
        self.processes_unit = StaticText(parent=self)    # tools_page.nml:29
        self.services_manager = ChoiceField(parent=self)    # tools_page.nml:37
        self.services_refresh = MaskedField(parent=self)    # tools_page.nml:46
        self.services_unit = StaticText(parent=self)    # tools_page.nml:57
        self.journal_lines = MaskedField(parent=self)    # tools_page.nml:65
        self.monitor_refresh = MaskedField(parent=self)    # tools_page.nml:76
        self.monitor_unit = StaticText(parent=self)    # tools_page.nml:87

        self.processes_refresh.key = 'processes.refresh'    # tools_page.nml:20
        self.processes_refresh.x = 2    # tools_page.nml:21
        self.processes_refresh.y = 1    # tools_page.nml:22
        self.processes_refresh.width = 34    # tools_page.nml:23
        self.processes_refresh.label_text = _bind(    # tools_page.nml:24
            lambda _o: _tr('~P~rocess list reads every'),
            yielding=True,
        )
        self.processes_refresh.label_width = 30    # tools_page.nml:25
        self.processes_refresh.mask = '99'    # tools_page.nml:26
        self.processes_refresh.page_keys = False    # tools_page.nml:27

        self.processes_unit.y = 1    # tools_page.nml:31
        self.processes_unit.text = _bind(    # tools_page.nml:35
            lambda _o: _tr('seconds (0: on Ctrl+R alone)'),
            yielding=True,
        )
        self.processes_unit.x = 37    # tools_page.nml:33
        self.processes_unit.width = _bind(    # tools_page.nml:34
            lambda _o: max(0, _o.parent.width - 39)
        )

        self.services_manager.y = 3    # tools_page.nml:39
        self.services_manager.label_text = _bind(    # tools_page.nml:43
            lambda _o: _tr('Service ~m~anager'),
            yielding=True,
        )
        self.services_manager.label_width = 30    # tools_page.nml:44
        self.services_manager.x = 2    # tools_page.nml:41
        self.services_manager.width = _bind(    # tools_page.nml:42
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.services_refresh.key = 'services.refresh'    # tools_page.nml:48
        self.services_refresh.x = 2    # tools_page.nml:49
        self.services_refresh.y = 4    # tools_page.nml:50
        self.services_refresh.width = 34    # tools_page.nml:51
        self.services_refresh.label_text = _bind(    # tools_page.nml:52
            lambda _o: _tr('S~e~rvices read every'),
            yielding=True,
        )
        self.services_refresh.label_width = 30    # tools_page.nml:53
        self.services_refresh.mask = '99'    # tools_page.nml:54
        self.services_refresh.page_keys = False    # tools_page.nml:55

        self.services_unit.y = 4    # tools_page.nml:59
        self.services_unit.text = _bind(    # tools_page.nml:63
            lambda _o: _tr('seconds (0: on Ctrl+R alone)'),
            yielding=True,
        )
        self.services_unit.x = 37    # tools_page.nml:61
        self.services_unit.width = _bind(    # tools_page.nml:62
            lambda _o: max(0, _o.parent.width - 39)
        )

        self.journal_lines.key = 'services.journal_lines'    # tools_page.nml:67
        self.journal_lines.x = 2    # tools_page.nml:68
        self.journal_lines.y = 5    # tools_page.nml:69
        self.journal_lines.width = 36    # tools_page.nml:70
        self.journal_lines.label_text = _bind(    # tools_page.nml:71
            lambda _o: _tr('~J~ournal lines F3 shows first'),
            yielding=True,
        )
        self.journal_lines.label_width = 30    # tools_page.nml:72
        self.journal_lines.mask = '9999'    # tools_page.nml:73
        self.journal_lines.page_keys = False    # tools_page.nml:74

        self.monitor_refresh.key = 'monitor.refresh'    # tools_page.nml:78
        self.monitor_refresh.x = 2    # tools_page.nml:79
        self.monitor_refresh.y = 7    # tools_page.nml:80
        self.monitor_refresh.width = 34    # tools_page.nml:81
        self.monitor_refresh.label_text = _bind(    # tools_page.nml:82
            lambda _o: _tr('S~y~stem monitor reads every'),
            yielding=True,
        )
        self.monitor_refresh.label_width = 30    # tools_page.nml:83
        self.monitor_refresh.mask = '99'    # tools_page.nml:84
        self.monitor_refresh.page_keys = False    # tools_page.nml:85

        self.monitor_unit.y = 7    # tools_page.nml:89
        self.monitor_unit.text = _bind(    # tools_page.nml:93
            lambda _o: _tr('seconds (0: on Ctrl+R alone)'),
            yielding=True,
        )
        self.monitor_unit.x = 37    # tools_page.nml:91
        self.monitor_unit.width = _bind(    # tools_page.nml:92
            lambda _o: max(0, _o.parent.width - 39)
        )

        self._navml_built(__class__)
