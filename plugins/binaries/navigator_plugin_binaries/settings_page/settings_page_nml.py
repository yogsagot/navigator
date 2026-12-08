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

__navml_component__ = "BinariesSettingsPage"

__all__ = ["BinariesSettingsPage"]


class BinariesSettingsPage(SettingsPage, _Component):
    """Options > Settings > Binaries: ``[plugin_binaries]`` -- whether F3 opens a

    binary's information, and how its strings are gathered.  Each control says
    the setting it edits (``key:``), and ``SettingsPage`` does the rest.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_binaries/README.md#settings'    # settings_page.nml:9
    section_name = 'plugin_binaries'    # settings_page.nml:10

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Binaries')    # settings_page.nml:13

    #: Ids, annotated so the hand-written half completes them.
    f3_opens: CheckBoxes    # settings_page.nml:16
    min_string: MaskedField    # settings_page.nml:25
    max_strings: MaskedField    # settings_page.nml:36

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.f3_opens = CheckBoxes(parent=self)    # settings_page.nml:15
        self.min_string = MaskedField(parent=self)    # settings_page.nml:24
        self.max_strings = MaskedField(parent=self)    # settings_page.nml:35

        self.f3_opens.key = 'f3_opens'    # settings_page.nml:17
        self.f3_opens.x = 2    # settings_page.nml:18
        self.f3_opens.y = 1    # settings_page.nml:19
        self.f3_opens.width = 50    # settings_page.nml:20
        self.f3_opens.height = 1    # settings_page.nml:21
        self.f3_opens.items = _bind(    # settings_page.nml:22
            lambda _o: [_tr("~F~3 opens an executable's information")],
            yielding=True,
        )

        self.min_string.key = 'min_string'    # settings_page.nml:26
        self.min_string.x = 3    # settings_page.nml:27
        self.min_string.y = 3    # settings_page.nml:28
        self.min_string.width = 40    # settings_page.nml:29
        self.min_string.label_text = _bind(    # settings_page.nml:30
            lambda _o: _tr('~S~hortest string'),
            yielding=True,
        )
        self.min_string.label_width = 32    # settings_page.nml:31
        self.min_string.mask = '99'    # settings_page.nml:32
        self.min_string.page_keys = False    # settings_page.nml:33

        self.max_strings.key = 'max_strings'    # settings_page.nml:37
        self.max_strings.x = 3    # settings_page.nml:38
        self.max_strings.y = 4    # settings_page.nml:39
        self.max_strings.width = 40    # settings_page.nml:40
        self.max_strings.label_text = _bind(    # settings_page.nml:41
            lambda _o: _tr('~M~ost strings listed'),
            yielding=True,
        )
        self.max_strings.label_width = 32    # settings_page.nml:42
        self.max_strings.mask = '999999'    # settings_page.nml:43
        self.max_strings.page_keys = False    # settings_page.nml:44

        self._navml_built(__class__)
