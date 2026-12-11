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
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:2

__navml_component__ = "LspSettingsPage"

__all__ = ["LspSettingsPage"]


class LspSettingsPage(SettingsPage, _Component):
    """Options > Settings > Language server: ``[plugin_lsp] enabled``, whether a

    new editor opens its text on the server ``lsp.ini`` names for it.  The
    Editor/Viewer page had this box until the language servers became this
    plugin.  A page a plugin adds (``host.register_settings_page``).
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_lsp/README.md'    # settings_page.nml:9
    section_name = 'plugin_lsp'    # settings_page.nml:10

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Language server')    # settings_page.nml:13

    #: Ids, annotated so the hand-written half completes them.
    enabled: CheckBoxes    # settings_page.nml:16

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.enabled = CheckBoxes(parent=self)    # settings_page.nml:15

        self.enabled.key = 'enabled'    # settings_page.nml:17
        self.enabled.x = 2    # settings_page.nml:18
        self.enabled.y = 1    # settings_page.nml:19
        self.enabled.width = 30    # settings_page.nml:20
        self.enabled.height = 1    # settings_page.nml:21
        self.enabled.items = _bind(    # settings_page.nml:22
            lambda _o: [_tr('Language server')],
            yielding=True,
        )

        self._navml_built(__class__)
