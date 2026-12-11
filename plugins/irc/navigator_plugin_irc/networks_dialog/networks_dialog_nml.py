# navml: generated
"""Generated from ``networks_dialog.nml``.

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
from navml.widgets.dialog.button import Button    # networks_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # networks_dialog.nml:2
from navml.widgets.dialog.label import Label    # networks_dialog.nml:3
from navml.widgets.dialog.list_viewer import ListViewer    # networks_dialog.nml:4
from navml.widgets.dialog.static_text import StaticText    # networks_dialog.nml:5

__navml_component__ = "NetworksDialog"

__all__ = ["NetworksDialog"]


class NetworksDialog(Dialog, _Component):
    """Utilities > Plugins > IRC client > *Networks...*: the networks kept in

    ``networks.toml``, each one's servers, nick and channels; their passwords
    in the desktop's keyring.  Nothing is written until OK.
    """

    #: The document this class was generated from.
    __navml_source__ = "networks_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    list_caption: Label    # networks_dialog.nml:18
    names: ListViewer    # networks_dialog.nml:26
    add_button: Button    # networks_dialog.nml:33
    edit_button: Button    # networks_dialog.nml:42
    remove_button: Button    # networks_dialog.nml:51
    summary: StaticText    # networks_dialog.nml:61

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.list_caption = Label(parent=self)    # networks_dialog.nml:17
        self.names = ListViewer(parent=self)    # networks_dialog.nml:25
        self.add_button = Button(parent=self)    # networks_dialog.nml:32
        self.edit_button = Button(parent=self)    # networks_dialog.nml:41
        self.remove_button = Button(parent=self)    # networks_dialog.nml:50
        self.summary = StaticText(parent=self)    # networks_dialog.nml:60

        self.modal_width = 60    # networks_dialog.nml:11
        self.modal_height = 18    # networks_dialog.nml:12
        self.title = _bind(lambda _o: _tr('IRC networks'), yielding=True)    # networks_dialog.nml:13
        self.help_topic = 'plugin_irc/README.md'    # networks_dialog.nml:14
        self.buttons = 'ok-cancel'    # networks_dialog.nml:15

        self.list_caption.x = 2    # networks_dialog.nml:19
        self.list_caption.y = 1    # networks_dialog.nml:20
        self.list_caption.width = 30    # networks_dialog.nml:21
        self.list_caption.text = _bind(    # networks_dialog.nml:22
            lambda _o: _tr('~N~etworks'),
            yielding=True,
        )
        self.list_caption.link = _bind(lambda _o: self.names)    # networks_dialog.nml:23

        self.names.x = 2    # networks_dialog.nml:27
        self.names.y = 2    # networks_dialog.nml:28
        self.names.width = 38    # networks_dialog.nml:29
        self.names.height = 11    # networks_dialog.nml:30

        self.add_button.text = _bind(lambda _o: _tr('~A~dd...'), yielding=True)    # networks_dialog.nml:34
        self.add_button.x = 42    # networks_dialog.nml:35
        self.add_button.y = 2    # networks_dialog.nml:36
        self.add_button.width = 14    # networks_dialog.nml:37
        self.add_button.height = 2    # networks_dialog.nml:38

        async def _on_click(event):    # networks_dialog.nml:39
            self.spawn(self.add_network())
            return True
        self.add_button.on_click = _on_click

        self.edit_button.text = _bind(    # networks_dialog.nml:43
            lambda _o: _tr('~E~dit...'),
            yielding=True,
        )
        self.edit_button.x = 42    # networks_dialog.nml:44
        self.edit_button.y = 4    # networks_dialog.nml:45
        self.edit_button.width = 14    # networks_dialog.nml:46
        self.edit_button.height = 2    # networks_dialog.nml:47

        async def _on_click(event):    # networks_dialog.nml:48
            self.spawn(self.edit_network())
            return True
        self.edit_button.on_click = _on_click

        self.remove_button.text = _bind(    # networks_dialog.nml:52
            lambda _o: _tr('~R~emove'),
            yielding=True,
        )
        self.remove_button.x = 42    # networks_dialog.nml:53
        self.remove_button.y = 6    # networks_dialog.nml:54
        self.remove_button.width = 14    # networks_dialog.nml:55
        self.remove_button.height = 2    # networks_dialog.nml:56

        async def _on_click(event):    # networks_dialog.nml:57
            self.remove_network()
            return True
        self.remove_button.on_click = _on_click

        self.summary.x = 2    # networks_dialog.nml:62
        self.summary.y = 13    # networks_dialog.nml:63
        self.summary.width = 54    # networks_dialog.nml:64

        self._navml_built(__class__)
