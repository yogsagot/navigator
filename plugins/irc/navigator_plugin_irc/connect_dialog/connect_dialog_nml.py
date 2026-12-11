# navml: generated
"""Generated from ``connect_dialog.nml``.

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

from navml.component import Component as _Component
from navml.widgets.dialog.choice_field import ChoiceField    # connect_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # connect_dialog.nml:2
from navml.widgets.dialog.field import Field    # connect_dialog.nml:3
from navml.widgets.dialog.static_text import StaticText    # connect_dialog.nml:4

__navml_component__ = "ConnectDialog"

__all__ = ["ConnectDialog"]


class ConnectDialog(Dialog, _Component):
    """Utilities > Plugins > IRC client > *Connect...*: a network kept, or a

    server typed in (``host``, ``host:6667``, ``host:+6697``) with a nick.
    """

    #: The document this class was generated from.
    __navml_source__ = "connect_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    network: ChoiceField    # connect_dialog.nml:16
    or_note: StaticText    # connect_dialog.nml:25
    server: Field    # connect_dialog.nml:33
    nick: Field    # connect_dialog.nml:43

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.network = ChoiceField(parent=self)    # connect_dialog.nml:15
        self.or_note = StaticText(parent=self)    # connect_dialog.nml:24
        self.server = Field(parent=self)    # connect_dialog.nml:32
        self.nick = Field(parent=self)    # connect_dialog.nml:42

        self.modal_width = 64    # connect_dialog.nml:9
        self.modal_height = 12    # connect_dialog.nml:10
        self.title = _bind(lambda _o: _tr('Connect to IRC'), yielding=True)    # connect_dialog.nml:11
        self.help_topic = 'plugin_irc/README.md'    # connect_dialog.nml:12
        self.buttons = 'ok-cancel'    # connect_dialog.nml:13

        self.network.y = 1    # connect_dialog.nml:17
        self.network.label_text = _bind(    # connect_dialog.nml:21
            lambda _o: _tr('~N~etwork'),
            yielding=True,
        )
        self.network.label_width = 10    # connect_dialog.nml:22
        self.network.x = 2    # connect_dialog.nml:19
        self.network.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # connect_dialog.nml:20

        self.or_note.y = 3    # connect_dialog.nml:26
        self.or_note.text = _bind(    # connect_dialog.nml:30
            lambda _o: _tr('Or a server not kept:'),
            yielding=True,
        )
        self.or_note.x = 2    # connect_dialog.nml:28
        self.or_note.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # connect_dialog.nml:29

        self.server.y = 4    # connect_dialog.nml:34
        self.server.label_text = _bind(    # connect_dialog.nml:38
            lambda _o: _tr('~S~erver'),
            yielding=True,
        )
        self.server.label_width = 10    # connect_dialog.nml:39
        self.server.history_id = 'plugin_irc_server'    # connect_dialog.nml:40
        self.server.x = 2    # connect_dialog.nml:36
        self.server.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # connect_dialog.nml:37

        self.nick.y = 5    # connect_dialog.nml:44
        self.nick.label_text = _bind(lambda _o: _tr('N~i~ck'), yielding=True)    # connect_dialog.nml:48
        self.nick.label_width = 10    # connect_dialog.nml:49
        self.nick.x = 2    # connect_dialog.nml:46
        self.nick.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # connect_dialog.nml:47

        self._navml_built(__class__)
