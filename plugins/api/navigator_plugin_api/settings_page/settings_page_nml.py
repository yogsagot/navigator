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
from navml.widgets.dialog.masked_field import MaskedField    # settings_page.nml:2
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:3

__navml_component__ = "ApiSettingsPage"

__all__ = ["ApiSettingsPage"]


class ApiSettingsPage(SettingsPage, _Component):
    """Options > Settings > API client: ``[plugin_api]`` -- how requests are sent

    and what is kept of them.  A page a plugin adds
    (``host.register_settings_page``); each control says what it edits.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_api/README.md'    # settings_page.nml:9
    section_name = 'plugin_api'    # settings_page.nml:10

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('API client')    # settings_page.nml:13

    #: Ids, annotated so the hand-written half completes them.
    switches: CheckBoxes    # settings_page.nml:16
    timeout: MaskedField    # settings_page.nml:25
    max_body: MaskedField    # settings_page.nml:36
    history_limit: MaskedField    # settings_page.nml:47

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.switches = CheckBoxes(parent=self)    # settings_page.nml:15
        self.timeout = MaskedField(parent=self)    # settings_page.nml:24
        self.max_body = MaskedField(parent=self)    # settings_page.nml:35
        self.history_limit = MaskedField(parent=self)    # settings_page.nml:46

        self.switches.key = 'OPTIONS'    # settings_page.nml:17
        self.switches.x = 2    # settings_page.nml:18
        self.switches.y = 1    # settings_page.nml:19
        self.switches.width = 50    # settings_page.nml:20
        self.switches.height = 3    # settings_page.nml:21
        self.switches.items = _bind(    # settings_page.nml:22
            lambda _o: [_tr('~F~ollow redirects'), _tr('~C~heck certificates'), _tr('~E~nter on a .bru file opens it')],
            yielding=True,
        )

        self.timeout.key = 'timeout'    # settings_page.nml:26
        self.timeout.x = 2    # settings_page.nml:27
        self.timeout.y = 5    # settings_page.nml:28
        self.timeout.width = 36    # settings_page.nml:29
        self.timeout.label_text = _bind(    # settings_page.nml:30
            lambda _o: _tr('~T~imeout, seconds'),
            yielding=True,
        )
        self.timeout.label_width = 26    # settings_page.nml:31
        self.timeout.mask = '9999'    # settings_page.nml:32
        self.timeout.page_keys = False    # settings_page.nml:33

        self.max_body.key = 'max_body'    # settings_page.nml:37
        self.max_body.x = 2    # settings_page.nml:38
        self.max_body.y = 6    # settings_page.nml:39
        self.max_body.width = 40    # settings_page.nml:40
        self.max_body.label_text = _bind(    # settings_page.nml:41
            lambda _o: _tr('Largest ~b~ody read, bytes'),
            yielding=True,
        )
        self.max_body.label_width = 26    # settings_page.nml:42
        self.max_body.mask = '999999999'    # settings_page.nml:43
        self.max_body.page_keys = False    # settings_page.nml:44

        self.history_limit.key = 'history_limit'    # settings_page.nml:48
        self.history_limit.x = 2    # settings_page.nml:49
        self.history_limit.y = 7    # settings_page.nml:50
        self.history_limit.width = 36    # settings_page.nml:51
        self.history_limit.label_text = _bind(    # settings_page.nml:52
            lambda _o: _tr('~H~istory keeps'),
            yielding=True,
        )
        self.history_limit.label_width = 26    # settings_page.nml:53
        self.history_limit.mask = '99999'    # settings_page.nml:54
        self.history_limit.page_keys = False    # settings_page.nml:55

        self._navml_built(__class__)
