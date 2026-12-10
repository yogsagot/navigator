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
from navml.widgets.dialog.field import Field    # settings_page.nml:1
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:2

__navml_component__ = "EncryptionSettingsPage"

__all__ = ["EncryptionSettingsPage"]


class EncryptionSettingsPage(SettingsPage, _Component):
    """Options > Settings > Encryption: ``[plugin_encryption] age_identities``,

    the key files Decrypt gives ``age``, by spaces.  Navigator's Tools page had
    it until encryption became this plugin.  A page a plugin adds
    (``host.register_settings_page``); the field says the setting it edits.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_encryption/README.md'    # settings_page.nml:9
    section_name = 'plugin_encryption'    # settings_page.nml:10

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Encryption')    # settings_page.nml:13

    #: Ids, annotated so the hand-written half completes them.
    age_identities: Field    # settings_page.nml:16

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.age_identities = Field(parent=self)    # settings_page.nml:15

        self.age_identities.key = 'age_identities'    # settings_page.nml:17
        self.age_identities.y = 1    # settings_page.nml:18
        self.age_identities.label_text = _bind(    # settings_page.nml:22
            lambda _o: _tr('~A~ge identity files'),
            yielding=True,
        )
        self.age_identities.label_width = 30    # settings_page.nml:23
        self.age_identities.history_id = 'age_identities'    # settings_page.nml:24
        self.age_identities.x = 2    # settings_page.nml:20
        self.age_identities.width = _bind(    # settings_page.nml:21
            lambda _o: max(0, _o.parent.width - 4)
        )

        self._navml_built(__class__)
