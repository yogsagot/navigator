# navml: generated
"""Generated from ``transfers_window.nml``.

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
from navml.commands import CloseWindow    # transfers_window.nml:1
from navml.widgets.dialog.static_text import StaticText    # transfers_window.nml:2
from navml.widgets.window import Window    # transfers_window.nml:3
from navigator_plugin_irc.transfer_list import TransferList    # transfers_window.nml:4

__navml_component__ = "TransfersWindow"

__all__ = ["TransfersWindow"]


class TransfersWindow(Window, _Component):
    """Utilities > Plugins > IRC client > *Transfers*: every DCC file received

    and sent this session, how far each is, how fast, or how it ended.
    Del cancels the one under the cursor.
    """

    #: The document this class was generated from.
    __navml_source__ = "transfers_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # transfers_window.nml:13
        'escape': CloseWindow,    # transfers_window.nml:14
    }

    #: Ids, annotated so the hand-written half completes them.
    entries: TransferList    # transfers_window.nml:17
    status: StaticText    # transfers_window.nml:26

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.entries = TransferList(parent=self)    # transfers_window.nml:16
        self.status = StaticText(parent=self)    # transfers_window.nml:25

        self.help_topic = 'plugin_irc/README.md'    # transfers_window.nml:10
        self.title = _bind(lambda _o: _tr('DCC transfers'), yielding=True)    # transfers_window.nml:11

        self.entries.framed = False    # transfers_window.nml:18
        self.entries.x = 1    # transfers_window.nml:19
        self.entries.y = 1    # transfers_window.nml:20
        self.entries.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # transfers_window.nml:21
        self.entries.height = _bind(lambda _o: max(0, _o.parent.height - 3))    # transfers_window.nml:22

        self.status.x = 1    # transfers_window.nml:27
        self.status.y = _bind(lambda _o: _o.parent.height - 2)    # transfers_window.nml:28
        self.status.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # transfers_window.nml:29

        self._navml_built(__class__)
