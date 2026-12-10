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
from navml.widgets.dialog.masked_field import MaskedField    # settings_page.nml:1
from navml.widgets.dialog.static_text import StaticText    # settings_page.nml:2
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:3

__navml_component__ = "ProcessesSettingsPage"

__all__ = ["ProcessesSettingsPage"]


class ProcessesSettingsPage(SettingsPage, _Component):
    """Options > Settings > Processes: ``[plugin_processes]`` -- how often the

    Process list and the System monitor read again.  Navigator's *Tools* page
    had these until both became this plugin.  A page a plugin adds
    (``host.register_settings_page``); each field says what it edits.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_processes/README.md'    # settings_page.nml:10
    section_name = 'plugin_processes'    # settings_page.nml:11

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Processes')    # settings_page.nml:14

    #: Ids, annotated so the hand-written half completes them.
    processes_refresh: MaskedField    # settings_page.nml:17
    processes_unit: StaticText    # settings_page.nml:28
    monitor_refresh: MaskedField    # settings_page.nml:36
    monitor_unit: StaticText    # settings_page.nml:47

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.processes_refresh = MaskedField(parent=self)    # settings_page.nml:16
        self.processes_unit = StaticText(parent=self)    # settings_page.nml:27
        self.monitor_refresh = MaskedField(parent=self)    # settings_page.nml:35
        self.monitor_unit = StaticText(parent=self)    # settings_page.nml:46

        self.processes_refresh.key = 'refresh'    # settings_page.nml:18
        self.processes_refresh.x = 2    # settings_page.nml:19
        self.processes_refresh.y = 1    # settings_page.nml:20
        self.processes_refresh.width = 34    # settings_page.nml:21
        self.processes_refresh.label_text = _bind(    # settings_page.nml:22
            lambda _o: _tr('~P~rocess list reads every'),
            yielding=True,
        )
        self.processes_refresh.label_width = 30    # settings_page.nml:23
        self.processes_refresh.mask = '99'    # settings_page.nml:24
        self.processes_refresh.page_keys = False    # settings_page.nml:25

        self.processes_unit.y = 1    # settings_page.nml:29
        self.processes_unit.text = _bind(    # settings_page.nml:33
            lambda _o: _tr('seconds (0: on Ctrl+R alone)'),
            yielding=True,
        )
        self.processes_unit.x = 37    # settings_page.nml:31
        self.processes_unit.width = _bind(    # settings_page.nml:32
            lambda _o: max(0, _o.parent.width - 39)
        )

        self.monitor_refresh.key = 'monitor_refresh'    # settings_page.nml:37
        self.monitor_refresh.x = 2    # settings_page.nml:38
        self.monitor_refresh.y = 2    # settings_page.nml:39
        self.monitor_refresh.width = 34    # settings_page.nml:40
        self.monitor_refresh.label_text = _bind(    # settings_page.nml:41
            lambda _o: _tr('S~y~stem monitor reads every'),
            yielding=True,
        )
        self.monitor_refresh.label_width = 30    # settings_page.nml:42
        self.monitor_refresh.mask = '99'    # settings_page.nml:43
        self.monitor_refresh.page_keys = False    # settings_page.nml:44

        self.monitor_unit.y = 2    # settings_page.nml:48
        self.monitor_unit.text = _bind(    # settings_page.nml:52
            lambda _o: _tr('seconds (0: on Ctrl+R alone)'),
            yielding=True,
        )
        self.monitor_unit.x = 37    # settings_page.nml:50
        self.monitor_unit.width = _bind(    # settings_page.nml:51
            lambda _o: max(0, _o.parent.width - 39)
        )

        self._navml_built(__class__)
