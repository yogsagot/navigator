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
from navml.widgets.dialog.button import Button    # settings_page.nml:1
from navml.widgets.dialog.check_boxes import CheckBoxes    # settings_page.nml:2
from navml.widgets.dialog.label import Label    # settings_page.nml:3
from navml.widgets.dialog.masked_field import MaskedField    # settings_page.nml:4
from navml.widgets.dialog.radio_buttons import RadioButtons    # settings_page.nml:5
from navml.widgets.dialog.static_text import StaticText    # settings_page.nml:6
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:7

__navml_component__ = "AssistantSettingsPage"

__all__ = ["AssistantSettingsPage"]


class AssistantSettingsPage(SettingsPage, _Component):
    """Options > Settings > Assistant: ``[plugin_assistant]`` -- the model, how

    much it thinks, how much of a file is sent, whether the first request of a
    session asks -- and the API key, kept in the keyring (or, plainly, here).
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_assistant/README.md#settings'    # settings_page.nml:13
    section_name = 'plugin_assistant'    # settings_page.nml:14

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Assistant')    # settings_page.nml:17

    #: Ids, annotated so the hand-written half completes them.
    model: RadioButtons    # settings_page.nml:27
    effort: RadioButtons    # settings_page.nml:43
    max_file_kib: MaskedField    # settings_page.nml:52
    confirm: CheckBoxes    # settings_page.nml:63
    key_button: Button    # settings_page.nml:72
    key_place: StaticText    # settings_page.nml:80

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        _w1 = Label(parent=self)    # settings_page.nml:19
        self.model = RadioButtons(parent=self)    # settings_page.nml:26
        _w2 = Label(parent=self)    # settings_page.nml:35
        self.effort = RadioButtons(parent=self)    # settings_page.nml:42
        self.max_file_kib = MaskedField(parent=self)    # settings_page.nml:51
        self.confirm = CheckBoxes(parent=self)    # settings_page.nml:62
        self.key_button = Button(parent=self)    # settings_page.nml:71
        self.key_place = StaticText(parent=self)    # settings_page.nml:79

        _w1.x = 2# settings_page.nml:20
        _w1.y = 1# settings_page.nml:21
        _w1.width = 20    # settings_page.nml:22
        _w1.text = _bind(lambda _o: _tr('~M~odel'), yielding=True)    # settings_page.nml:23
        _w1.link = _bind(lambda _o: self.model)    # settings_page.nml:24

        self.model.key = 'model'    # settings_page.nml:28
        self.model.x = 2    # settings_page.nml:29
        self.model.y = 2    # settings_page.nml:30
        self.model.width = 30    # settings_page.nml:31
        self.model.height = 3    # settings_page.nml:32
        self.model.items = _bind(    # settings_page.nml:33
            lambda _o: [_tr('Claude ~O~pus 5.5'), _tr('Claude ~S~onnet 5.5'), _tr('Claude ~H~aiku 5.5')],
            yielding=True,
        )

        _w2.x = 34# settings_page.nml:36
        _w2.y = 1# settings_page.nml:37
        _w2.width = 20    # settings_page.nml:38
        _w2.text = _bind(lambda _o: _tr('~E~ffort'), yielding=True)    # settings_page.nml:39
        _w2.link = _bind(lambda _o: self.effort)    # settings_page.nml:40

        self.effort.key = 'effort'    # settings_page.nml:44
        self.effort.x = 34    # settings_page.nml:45
        self.effort.y = 2    # settings_page.nml:46
        self.effort.width = 20    # settings_page.nml:47
        self.effort.height = 3    # settings_page.nml:48
        self.effort.items = _bind(    # settings_page.nml:49
            lambda _o: [_tr('~L~ow'), _tr('Me~d~ium'), _tr('Hi~g~h')],
            yielding=True,
        )

        self.max_file_kib.key = 'max_file_kib'    # settings_page.nml:53
        self.max_file_kib.x = 3    # settings_page.nml:54
        self.max_file_kib.y = 6    # settings_page.nml:55
        self.max_file_kib.width = 46    # settings_page.nml:56
        self.max_file_kib.label_text = _bind(    # settings_page.nml:57
            lambda _o: _tr('Most of a file ~s~ent, KiB'),
            yielding=True,
        )
        self.max_file_kib.label_width = 32    # settings_page.nml:58
        self.max_file_kib.mask = '99999'    # settings_page.nml:59
        self.max_file_kib.page_keys = False    # settings_page.nml:60

        self.confirm.key = 'confirm'    # settings_page.nml:64
        self.confirm.x = 2    # settings_page.nml:65
        self.confirm.y = 8    # settings_page.nml:66
        self.confirm.width = 52    # settings_page.nml:67
        self.confirm.height = 1    # settings_page.nml:68
        self.confirm.items = _bind(    # settings_page.nml:69
            lambda _o: [_tr("~A~sk before a session's first request")],
            yielding=True,
        )

        self.key_button.x = 2    # settings_page.nml:73
        self.key_button.y = 10    # settings_page.nml:74
        self.key_button.width = 16    # settings_page.nml:75
        self.key_button.text = _bind(    # settings_page.nml:76
            lambda _o: _tr('API ~k~ey...'),
            yielding=True,
        )

        async def _on_click(event):    # settings_page.nml:77
            self.spawn(self.set_key())
            return True
        self.key_button.on_click = _on_click

        self.key_place.x = 20    # settings_page.nml:81
        self.key_place.y = 10    # settings_page.nml:82
        self.key_place.width = 36    # settings_page.nml:83
        self.key_place.height = 2    # settings_page.nml:84

        self._navml_built(__class__)
