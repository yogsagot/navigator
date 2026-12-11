# navml: generated
"""Generated from ``network_dialog.nml``.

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
from navml.widgets.dialog.check_boxes import CheckBoxes    # network_dialog.nml:1
from navml.widgets.dialog.choice_field import ChoiceField    # network_dialog.nml:2
from navml.widgets.dialog.dialog import Dialog    # network_dialog.nml:3
from navml.widgets.dialog.field import Field    # network_dialog.nml:4
from navml.widgets.dialog.static_text import StaticText    # network_dialog.nml:5

__navml_component__ = "NetworkDialog"

__all__ = ["NetworkDialog"]


class NetworkDialog(Dialog, _Component):
    """One network as the user sets it up: where to connect, as whom, how to log

    in, what to join.  The passwords go to the keyring, never to the file.
    """

    #: The document this class was generated from.
    __navml_source__ = "network_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    network_name: Field    # network_dialog.nml:17
    servers: Field    # network_dialog.nml:26
    nick: Field    # network_dialog.nml:35
    alternates: Field    # network_dialog.nml:44
    user: Field    # network_dialog.nml:53
    realname: Field    # network_dialog.nml:62
    sasl: ChoiceField    # network_dialog.nml:71
    account: Field    # network_dialog.nml:79
    certificate: Field    # network_dialog.nml:88
    server_password: Field    # network_dialog.nml:97
    sasl_password: Field    # network_dialog.nml:106
    nickserv_password: Field    # network_dialog.nml:115
    autojoin: Field    # network_dialog.nml:124
    connect_commands: Field    # network_dialog.nml:133
    switches: CheckBoxes    # network_dialog.nml:142
    keyring_note: StaticText    # network_dialog.nml:151

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.network_name = Field(parent=self)    # network_dialog.nml:16
        self.servers = Field(parent=self)    # network_dialog.nml:25
        self.nick = Field(parent=self)    # network_dialog.nml:34
        self.alternates = Field(parent=self)    # network_dialog.nml:43
        self.user = Field(parent=self)    # network_dialog.nml:52
        self.realname = Field(parent=self)    # network_dialog.nml:61
        self.sasl = ChoiceField(parent=self)    # network_dialog.nml:70
        self.account = Field(parent=self)    # network_dialog.nml:78
        self.certificate = Field(parent=self)    # network_dialog.nml:87
        self.server_password = Field(parent=self)    # network_dialog.nml:96
        self.sasl_password = Field(parent=self)    # network_dialog.nml:105
        self.nickserv_password = Field(parent=self)    # network_dialog.nml:114
        self.autojoin = Field(parent=self)    # network_dialog.nml:123
        self.connect_commands = Field(parent=self)    # network_dialog.nml:132
        self.switches = CheckBoxes(parent=self)    # network_dialog.nml:141
        self.keyring_note = StaticText(parent=self)    # network_dialog.nml:150

        self.modal_width = 74    # network_dialog.nml:10
        self.modal_height = 21    # network_dialog.nml:11
        self.title = _bind(lambda _o: _tr('Network'), yielding=True)    # network_dialog.nml:12
        self.help_topic = 'plugin_irc/README.md'    # network_dialog.nml:13
        self.buttons = 'ok-cancel'    # network_dialog.nml:14

        self.network_name.y = 1    # network_dialog.nml:18
        self.network_name.label_text = _bind(    # network_dialog.nml:22
            lambda _o: _tr('Network ~n~ame'),
            yielding=True,
        )
        self.network_name.label_width = 18    # network_dialog.nml:23
        self.network_name.x = 2    # network_dialog.nml:20
        self.network_name.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:21

        self.servers.y = 2    # network_dialog.nml:27
        self.servers.label_text = _bind(    # network_dialog.nml:31
            lambda _o: _tr('~S~ervers'),
            yielding=True,
        )
        self.servers.label_width = 18    # network_dialog.nml:32
        self.servers.x = 2    # network_dialog.nml:29
        self.servers.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:30

        self.nick.y = 3    # network_dialog.nml:36
        self.nick.label_text = _bind(lambda _o: _tr('N~i~ck'), yielding=True)    # network_dialog.nml:40
        self.nick.label_width = 18    # network_dialog.nml:41
        self.nick.x = 2    # network_dialog.nml:38
        self.nick.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:39

        self.alternates.y = 4    # network_dialog.nml:45
        self.alternates.label_text = _bind(    # network_dialog.nml:49
            lambda _o: _tr('~A~lternate nicks'),
            yielding=True,
        )
        self.alternates.label_width = 18    # network_dialog.nml:50
        self.alternates.x = 2    # network_dialog.nml:47
        self.alternates.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:48

        self.user.y = 5    # network_dialog.nml:54
        self.user.label_text = _bind(    # network_dialog.nml:58
            lambda _o: _tr('~U~ser name'),
            yielding=True,
        )
        self.user.label_width = 18    # network_dialog.nml:59
        self.user.x = 2    # network_dialog.nml:56
        self.user.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:57

        self.realname.y = 6    # network_dialog.nml:63
        self.realname.label_text = _bind(    # network_dialog.nml:67
            lambda _o: _tr('~R~eal name'),
            yielding=True,
        )
        self.realname.label_width = 18    # network_dialog.nml:68
        self.realname.x = 2    # network_dialog.nml:65
        self.realname.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:66

        self.sasl.x = 2    # network_dialog.nml:72
        self.sasl.y = 7    # network_dialog.nml:73
        self.sasl.width = 34    # network_dialog.nml:74
        self.sasl.label_text = _bind(lambda _o: _tr('SAS~L~'), yielding=True)    # network_dialog.nml:75
        self.sasl.label_width = 18    # network_dialog.nml:76

        self.account.x = 37    # network_dialog.nml:80
        self.account.y = 7    # network_dialog.nml:81
        self.account.label_text = _bind(    # network_dialog.nml:84
            lambda _o: _tr('Acc~o~unt'),
            yielding=True,
        )
        self.account.label_width = 9    # network_dialog.nml:85
        self.account.width = _bind(    # network_dialog.nml:83
            lambda _o: max(0, _o.parent.width - 2 - _o.x)
        )

        self.certificate.y = 8    # network_dialog.nml:89
        self.certificate.label_text = _bind(    # network_dialog.nml:93
            lambda _o: _tr('~C~ertificate'),
            yielding=True,
        )
        self.certificate.label_width = 18    # network_dialog.nml:94
        self.certificate.x = 2    # network_dialog.nml:91
        self.certificate.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:92

        self.server_password.y = 9    # network_dialog.nml:98
        self.server_password.label_text = _bind(    # network_dialog.nml:102
            lambda _o: _tr('Server ~p~assword'),
            yielding=True,
        )
        self.server_password.label_width = 18    # network_dialog.nml:103
        self.server_password.x = 2    # network_dialog.nml:100
        self.server_password.width = _bind(    # network_dialog.nml:101
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.sasl_password.y = 10    # network_dialog.nml:107
        self.sasl_password.label_text = _bind(    # network_dialog.nml:111
            lambda _o: _tr('SASL pass~w~ord'),
            yielding=True,
        )
        self.sasl_password.label_width = 18    # network_dialog.nml:112
        self.sasl_password.x = 2    # network_dialog.nml:109
        self.sasl_password.width = _bind(    # network_dialog.nml:110
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.nickserv_password.y = 11    # network_dialog.nml:116
        self.nickserv_password.label_text = _bind(    # network_dialog.nml:120
            lambda _o: _tr('NickSer~v~ password'),
            yielding=True,
        )
        self.nickserv_password.label_width = 18    # network_dialog.nml:121
        self.nickserv_password.x = 2    # network_dialog.nml:118
        self.nickserv_password.width = _bind(    # network_dialog.nml:119
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.autojoin.y = 12    # network_dialog.nml:125
        self.autojoin.label_text = _bind(    # network_dialog.nml:129
            lambda _o: _tr('Auto-~j~oin'),
            yielding=True,
        )
        self.autojoin.label_width = 18    # network_dialog.nml:130
        self.autojoin.x = 2    # network_dialog.nml:127
        self.autojoin.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:128

        self.connect_commands.y = 13    # network_dialog.nml:134
        self.connect_commands.label_text = _bind(    # network_dialog.nml:138
            lambda _o: _tr('Co~m~mands'),
            yielding=True,
        )
        self.connect_commands.label_width = 18    # network_dialog.nml:139
        self.connect_commands.x = 2    # network_dialog.nml:136
        self.connect_commands.width = _bind(    # network_dialog.nml:137
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.switches.x = 20    # network_dialog.nml:143
        self.switches.y = 14    # network_dialog.nml:144
        self.switches.width = 50    # network_dialog.nml:145
        self.switches.height = 2    # network_dialog.nml:146
        self.switches.items = _bind(    # network_dialog.nml:147
            lambda _o: [_tr('I~d~entify to NickServ'), _tr('Connect at s~t~art')],
            yielding=True,
        )

        self.keyring_note.y = 16    # network_dialog.nml:152
        self.keyring_note.x = 2    # network_dialog.nml:154
        self.keyring_note.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # network_dialog.nml:155

        self._navml_built(__class__)
