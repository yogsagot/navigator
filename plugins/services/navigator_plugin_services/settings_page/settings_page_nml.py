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
from navml.widgets.dialog.choice_field import ChoiceField    # settings_page.nml:1
from navml.widgets.dialog.masked_field import MaskedField    # settings_page.nml:2
from navml.widgets.dialog.static_text import StaticText    # settings_page.nml:3
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:4

__navml_component__ = "ServicesSettingsPage"

__all__ = ["ServicesSettingsPage"]


class ServicesSettingsPage(SettingsPage, _Component):
    """Options > Settings > Services: ``[plugin_services]`` -- the service

    manager, how often the window reads again, and how much of a journal F3
    shows first.  Navigator's *Tools* page had these until Services became
    this plugin.  A page a plugin adds (``host.register_settings_page``).
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_services/README.md'    # settings_page.nml:11
    section_name = 'plugin_services'    # settings_page.nml:12

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Services')    # settings_page.nml:15

    #: Ids, annotated so the hand-written half completes them.
    services_manager: ChoiceField    # settings_page.nml:18
    services_refresh: MaskedField    # settings_page.nml:27
    services_unit: StaticText    # settings_page.nml:38
    journal_lines: MaskedField    # settings_page.nml:46

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.services_manager = ChoiceField(parent=self)    # settings_page.nml:17
        self.services_refresh = MaskedField(parent=self)    # settings_page.nml:26
        self.services_unit = StaticText(parent=self)    # settings_page.nml:37
        self.journal_lines = MaskedField(parent=self)    # settings_page.nml:45

        self.services_manager.y = 1    # settings_page.nml:19
        self.services_manager.label_text = _bind(    # settings_page.nml:23
            lambda _o: _tr('Service ~m~anager'),
            yielding=True,
        )
        self.services_manager.label_width = 30    # settings_page.nml:24
        self.services_manager.x = 2    # settings_page.nml:21
        self.services_manager.width = _bind(    # settings_page.nml:22
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.services_refresh.key = 'refresh'    # settings_page.nml:28
        self.services_refresh.x = 2    # settings_page.nml:29
        self.services_refresh.y = 2    # settings_page.nml:30
        self.services_refresh.width = 34    # settings_page.nml:31
        self.services_refresh.label_text = _bind(    # settings_page.nml:32
            lambda _o: _tr('S~e~rvices read every'),
            yielding=True,
        )
        self.services_refresh.label_width = 30    # settings_page.nml:33
        self.services_refresh.mask = '99'    # settings_page.nml:34
        self.services_refresh.page_keys = False    # settings_page.nml:35

        self.services_unit.y = 2    # settings_page.nml:39
        self.services_unit.text = _bind(    # settings_page.nml:43
            lambda _o: _tr('seconds (0: on Ctrl+R alone)'),
            yielding=True,
        )
        self.services_unit.x = 37    # settings_page.nml:41
        self.services_unit.width = _bind(    # settings_page.nml:42
            lambda _o: max(0, _o.parent.width - 39)
        )

        self.journal_lines.key = 'journal_lines'    # settings_page.nml:47
        self.journal_lines.x = 2    # settings_page.nml:48
        self.journal_lines.y = 3    # settings_page.nml:49
        self.journal_lines.width = 36    # settings_page.nml:50
        self.journal_lines.label_text = _bind(    # settings_page.nml:51
            lambda _o: _tr('~J~ournal lines F3 shows first'),
            yielding=True,
        )
        self.journal_lines.label_width = 30    # settings_page.nml:52
        self.journal_lines.mask = '9999'    # settings_page.nml:53
        self.journal_lines.page_keys = False    # settings_page.nml:54

        self._navml_built(__class__)
