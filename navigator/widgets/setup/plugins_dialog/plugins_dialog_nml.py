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
    Navigator restarts -- *Restart now* does that, keeping the desktop.
    """

    #: The document this class was generated from.
    __navml_source__ = "plugins_dialog.nml"

    #: Whether the first button enables the focused plugin (else it disables it).
    toggle_enables: bool = _reactive(False)    # plugins_dialog.nml:20

    #: Ids, annotated so the hand-written half completes them.
    plugins_caption: Label    # plugins_dialog.nml:25
    plugins: ListViewer    # plugins_dialog.nml:33
    about: StaticText    # plugins_dialog.nml:41
    waiting: StaticText    # plugins_dialog.nml:51
    toggle: Button    # plugins_dialog.nml:59
    uninstall: Button    # plugins_dialog.nml:68
    install: Button    # plugins_dialog.nml:77
    catalogue: Button    # plugins_dialog.nml:86
    configure: Button    # plugins_dialog.nml:95
    restart: Button    # plugins_dialog.nml:104
    done: Button    # plugins_dialog.nml:113

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.plugins_caption = Label(parent=self)    # plugins_dialog.nml:24
        self.plugins = ListViewer(parent=self)    # plugins_dialog.nml:32
        self.about = StaticText(parent=self)    # plugins_dialog.nml:40
        self.waiting = StaticText(parent=self)    # plugins_dialog.nml:50
        self.toggle = Button(parent=self)    # plugins_dialog.nml:58
        self.uninstall = Button(parent=self)    # plugins_dialog.nml:67
        self.install = Button(parent=self)    # plugins_dialog.nml:76
        self.catalogue = Button(parent=self)    # plugins_dialog.nml:85
        self.configure = Button(parent=self)    # plugins_dialog.nml:94
        self.restart = Button(parent=self)    # plugins_dialog.nml:103
        self.done = Button(parent=self)    # plugins_dialog.nml:112

        self.modal_width = 76    # plugins_dialog.nml:13
        self.modal_height = 21    # plugins_dialog.nml:14
        self.title = _bind(lambda _o: _tr('Plugins'), yielding=True)    # plugins_dialog.nml:15
        self.help_topic = 'plugins.md'    # plugins_dialog.nml:16
        self.buttons = 'none'    # plugins_dialog.nml:17
        self.buttons_row = _bind(    # plugins_dialog.nml:22
            lambda _o: (self.toggle, self.uninstall, self.install, self.catalogue, self.configure, self.restart, self.done)
        )

        self.plugins_caption.x = 2    # plugins_dialog.nml:26
        self.plugins_caption.y = 1    # plugins_dialog.nml:27
        self.plugins_caption.width = 12    # plugins_dialog.nml:28
        self.plugins_caption.text = _bind(    # plugins_dialog.nml:29
            lambda _o: _tr('~P~lugins'),
            yielding=True,
        )
        self.plugins_caption.link = _bind(lambda _o: self.plugins)    # plugins_dialog.nml:30

        self.plugins.x = 2    # plugins_dialog.nml:34
        self.plugins.y = 2    # plugins_dialog.nml:35
        self.plugins.width = 56    # plugins_dialog.nml:36
        self.plugins.height = 12    # plugins_dialog.nml:37

        self.about.x = 2    # plugins_dialog.nml:42
        self.about.y = 15    # plugins_dialog.nml:43
        self.about.width = 56    # plugins_dialog.nml:44
        self.about.height = 3    # plugins_dialog.nml:45
        self.about.text = ''    # plugins_dialog.nml:46
        self.about.wrap = True    # plugins_dialog.nml:47

        self.waiting.x = 2    # plugins_dialog.nml:52
        self.waiting.y = 18    # plugins_dialog.nml:53
        self.waiting.width = 56    # plugins_dialog.nml:54
        self.waiting.height = 1    # plugins_dialog.nml:55
        self.waiting.text = ''    # plugins_dialog.nml:56

        self.toggle.text = _bind(    # plugins_dialog.nml:60
            lambda _o: _tr('~E~nable') if self.toggle_enables else _tr('~D~isable'),
            yielding=True,
        )
        self.toggle.x = 60    # plugins_dialog.nml:61
        self.toggle.y = 2    # plugins_dialog.nml:62
        self.toggle.width = 14    # plugins_dialog.nml:63
        self.toggle.height = 2    # plugins_dialog.nml:64

        async def _on_click(event):    # plugins_dialog.nml:65
            self.spawn(self.toggle_plugin())
            return True
        self.toggle.on_click = _on_click

        self.uninstall.text = _bind(    # plugins_dialog.nml:69
            lambda _o: _tr('~R~emove...'),
            yielding=True,
        )
        self.uninstall.x = 60    # plugins_dialog.nml:70
        self.uninstall.y = 4    # plugins_dialog.nml:71
        self.uninstall.width = 14    # plugins_dialog.nml:72
        self.uninstall.height = 2    # plugins_dialog.nml:73

        async def _on_click(event):    # plugins_dialog.nml:74
            self.spawn(self.remove_plugin())
            return True
        self.uninstall.on_click = _on_click

        self.install.text = _bind(    # plugins_dialog.nml:78
            lambda _o: _tr('~I~nstall...'),
            yielding=True,
        )
        self.install.x = 60    # plugins_dialog.nml:79
        self.install.y = 6    # plugins_dialog.nml:80
        self.install.width = 14    # plugins_dialog.nml:81
        self.install.height = 2    # plugins_dialog.nml:82

        async def _on_click(event):    # plugins_dialog.nml:83
            self.spawn(self.install_file())
            return True
        self.install.on_click = _on_click

        self.catalogue.text = _bind(    # plugins_dialog.nml:87
            lambda _o: _tr('Ca~t~alogue...'),
            yielding=True,
        )
        self.catalogue.x = 60    # plugins_dialog.nml:88
        self.catalogue.y = 8    # plugins_dialog.nml:89
        self.catalogue.width = 14    # plugins_dialog.nml:90
        self.catalogue.height = 2    # plugins_dialog.nml:91

        async def _on_click(event):    # plugins_dialog.nml:92
            self.spawn(self.open_catalogue())
            return True
        self.catalogue.on_click = _on_click

        self.configure.text = _bind(    # plugins_dialog.nml:96
            lambda _o: _tr('~S~ettings...'),
            yielding=True,
        )
        self.configure.x = 60    # plugins_dialog.nml:97
        self.configure.y = 10    # plugins_dialog.nml:98
        self.configure.width = 14    # plugins_dialog.nml:99
        self.configure.height = 2    # plugins_dialog.nml:100

        async def _on_click(event):    # plugins_dialog.nml:101
            self.close(('settings', self.current_page()))
            return True
        self.configure.on_click = _on_click

        self.restart.text = _bind(    # plugins_dialog.nml:105
            lambda _o: _tr('Restart ~n~ow'),
            yielding=True,
        )
        self.restart.x = 60    # plugins_dialog.nml:106
        self.restart.y = 13    # plugins_dialog.nml:107
        self.restart.width = 14    # plugins_dialog.nml:108
        self.restart.height = 2    # plugins_dialog.nml:109

        async def _on_click(event):    # plugins_dialog.nml:110
            self.close(('restart',))
            return True
        self.restart.on_click = _on_click

        self.done.text = _bind(lambda _o: _tr('Close'), yielding=True)    # plugins_dialog.nml:114
        self.done.default = True    # plugins_dialog.nml:115
        self.done.x = 60    # plugins_dialog.nml:116
        self.done.y = 16    # plugins_dialog.nml:117
        self.done.width = 14    # plugins_dialog.nml:118
        self.done.height = 2    # plugins_dialog.nml:119

        async def _on_click(event):    # plugins_dialog.nml:120
            self.close(None)
            return True
        self.done.on_click = _on_click

        self._navml_built(__class__)
