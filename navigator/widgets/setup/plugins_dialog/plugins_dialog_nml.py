# navml: generated
"""Generated from ``plugins_dialog.nml``.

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
from navml.widgets.dialog.button import Button    # plugins_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # plugins_dialog.nml:2
from navml.widgets.dialog.label import Label    # plugins_dialog.nml:3
from navml.widgets.dialog.list_viewer import ListViewer    # plugins_dialog.nml:4
from navml.widgets.dialog.static_text import StaticText    # plugins_dialog.nml:5

__navml_component__ = "PluginsDialog"

__all__ = ["PluginsDialog"]


class PluginsDialog(Dialog, _Component):
    """Options > Plugins: every plugin, as this run has it and as the next start

    will, and what can be done to each.  Not DN's, which had no plugins; laid
    out as *Saved links* is, the list on the left and the buttons down the
    right.  What a button does is written at once and takes effect when
    Navigator restarts -- *Restart now* does that, keeping the desktop.  As
    large as the screen allows; under the list, a failed plugin's reason
    first, and *Why...* shows it whole, with the report errors.log has.
    """

    #: The document this class was generated from.
    __navml_source__ = "plugins_dialog.nml"

    #: Whether the first button enables the focused plugin (else it disables it).
    toggle_enables: bool = _reactive(False)    # plugins_dialog.nml:22

    #: Ids, annotated so the hand-written half completes them.
    plugins_caption: Label    # plugins_dialog.nml:27
    plugins: ListViewer    # plugins_dialog.nml:35
    about: StaticText    # plugins_dialog.nml:44
    waiting: StaticText    # plugins_dialog.nml:55
    toggle: Button    # plugins_dialog.nml:64
    uninstall: Button    # plugins_dialog.nml:74
    install: Button    # plugins_dialog.nml:84
    catalogue: Button    # plugins_dialog.nml:94
    configure: Button    # plugins_dialog.nml:104
    why: Button    # plugins_dialog.nml:115
    restart: Button    # plugins_dialog.nml:125
    done: Button    # plugins_dialog.nml:135

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.plugins_caption = Label(parent=self)    # plugins_dialog.nml:26
        self.plugins = ListViewer(parent=self)    # plugins_dialog.nml:34
        self.about = StaticText(parent=self)    # plugins_dialog.nml:43
        self.waiting = StaticText(parent=self)    # plugins_dialog.nml:54
        self.toggle = Button(parent=self)    # plugins_dialog.nml:63
        self.uninstall = Button(parent=self)    # plugins_dialog.nml:73
        self.install = Button(parent=self)    # plugins_dialog.nml:83
        self.catalogue = Button(parent=self)    # plugins_dialog.nml:93
        self.configure = Button(parent=self)    # plugins_dialog.nml:103
        self.why = Button(parent=self)    # plugins_dialog.nml:114
        self.restart = Button(parent=self)    # plugins_dialog.nml:124
        self.done = Button(parent=self)    # plugins_dialog.nml:134

        self.modal_width = _bind(    # plugins_dialog.nml:15
            lambda _o: max(76, min(_o.parent.width - 4, 120)) if _o.parent is not None else 76
        )
        self.modal_height = _bind(    # plugins_dialog.nml:16
            lambda _o: max(21, min(_o.parent.height - 2, 36)) if _o.parent is not None else 21
        )
        self.title = _bind(lambda _o: _tr('Plugins'), yielding=True)    # plugins_dialog.nml:17
        self.help_topic = 'plugins.md'    # plugins_dialog.nml:18
        self.buttons = 'none'    # plugins_dialog.nml:19
        self.buttons_row = _bind(    # plugins_dialog.nml:24
            lambda _o: (self.toggle, self.uninstall, self.install, self.catalogue, self.configure, self.why, self.restart, self.done)
        )

        self.plugins_caption.x = 2    # plugins_dialog.nml:28
        self.plugins_caption.y = 1    # plugins_dialog.nml:29
        self.plugins_caption.width = 40    # plugins_dialog.nml:30
        self.plugins_caption.text = _bind(    # plugins_dialog.nml:31
            lambda _o: _tr('~P~lugins'),
            yielding=True,
        )
        self.plugins_caption.link = _bind(lambda _o: self.plugins)    # plugins_dialog.nml:32

        self.plugins.x = 2    # plugins_dialog.nml:37
        self.plugins.width = _bind(lambda _o: max(0, _o.parent.width - 20))    # plugins_dialog.nml:38
        self.plugins.y = 2    # plugins_dialog.nml:39
        self.plugins.height = _bind(lambda _o: max(0, _o.parent.height - 11))    # plugins_dialog.nml:40

        self.about.height = 6    # plugins_dialog.nml:45
        self.about.text = ''    # plugins_dialog.nml:46
        self.about.wrap = True    # plugins_dialog.nml:47
        self.about.x = 2    # plugins_dialog.nml:49
        self.about.width = _bind(lambda _o: max(0, _o.parent.width - 20))    # plugins_dialog.nml:50
        self.about.y = _bind(    # plugins_dialog.nml:51
            lambda _o: max(0, _o.parent.height - 2 - _o.height)
        )

        self.waiting.height = 1    # plugins_dialog.nml:56
        self.waiting.text = ''    # plugins_dialog.nml:57
        self.waiting.x = 2    # plugins_dialog.nml:59
        self.waiting.width = _bind(lambda _o: max(0, _o.parent.width - 20))    # plugins_dialog.nml:60
        self.waiting.y = _bind(    # plugins_dialog.nml:61
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        self.toggle.text = _bind(    # plugins_dialog.nml:65
            lambda _o: _tr('~E~nable') if self.toggle_enables else _tr('~D~isable'),
            yielding=True,
        )
        self.toggle.y = 2    # plugins_dialog.nml:66
        self.toggle.width = 14    # plugins_dialog.nml:67
        self.toggle.height = 2    # plugins_dialog.nml:68
        self.toggle.x = _bind(    # plugins_dialog.nml:70
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # plugins_dialog.nml:71
            self.spawn(self.toggle_plugin())
            return True
        self.toggle.on_click = _on_click

        self.uninstall.text = _bind(    # plugins_dialog.nml:75
            lambda _o: _tr('~R~emove...'),
            yielding=True,
        )
        self.uninstall.y = 4    # plugins_dialog.nml:76
        self.uninstall.width = 14    # plugins_dialog.nml:77
        self.uninstall.height = 2    # plugins_dialog.nml:78
        self.uninstall.x = _bind(    # plugins_dialog.nml:80
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # plugins_dialog.nml:81
            self.spawn(self.remove_plugin())
            return True
        self.uninstall.on_click = _on_click

        self.install.text = _bind(    # plugins_dialog.nml:85
            lambda _o: _tr('~I~nstall...'),
            yielding=True,
        )
        self.install.y = 6    # plugins_dialog.nml:86
        self.install.width = 14    # plugins_dialog.nml:87
        self.install.height = 2    # plugins_dialog.nml:88
        self.install.x = _bind(    # plugins_dialog.nml:90
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # plugins_dialog.nml:91
            self.spawn(self.install_file())
            return True
        self.install.on_click = _on_click

        self.catalogue.text = _bind(    # plugins_dialog.nml:95
            lambda _o: _tr('Ca~t~alogue...'),
            yielding=True,
        )
        self.catalogue.y = 8    # plugins_dialog.nml:96
        self.catalogue.width = 14    # plugins_dialog.nml:97
        self.catalogue.height = 2    # plugins_dialog.nml:98
        self.catalogue.x = _bind(    # plugins_dialog.nml:100
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # plugins_dialog.nml:101
            self.spawn(self.open_catalogue())
            return True
        self.catalogue.on_click = _on_click

        self.configure.text = _bind(    # plugins_dialog.nml:105
            lambda _o: _tr('~S~ettings...'),
            yielding=True,
        )
        self.configure.y = 10    # plugins_dialog.nml:106
        self.configure.width = 14    # plugins_dialog.nml:107
        self.configure.height = 2    # plugins_dialog.nml:108
        self.configure.x = _bind(    # plugins_dialog.nml:110
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # plugins_dialog.nml:111
            self.close(('settings', self.current_page()))
            return True
        self.configure.on_click = _on_click

        self.why.text = _bind(lambda _o: _tr('~W~hy...'), yielding=True)    # plugins_dialog.nml:116
        self.why.y = 12    # plugins_dialog.nml:117
        self.why.width = 14    # plugins_dialog.nml:118
        self.why.height = 2    # plugins_dialog.nml:119
        self.why.x = _bind(lambda _o: max(0, _o.parent.width - 2 - _o.width))    # plugins_dialog.nml:121

        async def _on_click(event):    # plugins_dialog.nml:122
            self.spawn(self.why_failed())
            return True
        self.why.on_click = _on_click

        self.restart.text = _bind(    # plugins_dialog.nml:126
            lambda _o: _tr('Restart ~n~ow'),
            yielding=True,
        )
        self.restart.width = 14    # plugins_dialog.nml:127
        self.restart.height = 2    # plugins_dialog.nml:128
        self.restart.x = _bind(    # plugins_dialog.nml:130
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )
        self.restart.y = _bind(    # plugins_dialog.nml:131
            lambda _o: max(0, _o.parent.height - 4 - _o.height)
        )

        async def _on_click(event):    # plugins_dialog.nml:132
            self.close(('restart',))
            return True
        self.restart.on_click = _on_click

        self.done.text = _bind(lambda _o: _tr('Close'), yielding=True)    # plugins_dialog.nml:136
        self.done.default = True    # plugins_dialog.nml:137
        self.done.width = 14    # plugins_dialog.nml:138
        self.done.height = 2    # plugins_dialog.nml:139
        self.done.x = _bind(lambda _o: max(0, _o.parent.width - 2 - _o.width))    # plugins_dialog.nml:141
        self.done.y = _bind(    # plugins_dialog.nml:142
            lambda _o: max(0, _o.parent.height - 2 - _o.height)
        )

        async def _on_click(event):    # plugins_dialog.nml:143
            self.close(None)
            return True
        self.done.on_click = _on_click

        self._navml_built(__class__)
