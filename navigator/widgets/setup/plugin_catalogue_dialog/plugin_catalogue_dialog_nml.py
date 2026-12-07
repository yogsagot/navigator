# navml: generated
"""Generated from ``plugin_catalogue_dialog.nml``.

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
from navml.widgets.dialog.button import Button    # plugin_catalogue_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # plugin_catalogue_dialog.nml:2
from navml.widgets.dialog.field import Field    # plugin_catalogue_dialog.nml:3
from navml.widgets.dialog.label import Label    # plugin_catalogue_dialog.nml:4
from navml.widgets.dialog.list_viewer import ListViewer    # plugin_catalogue_dialog.nml:5
from navml.widgets.dialog.static_text import StaticText    # plugin_catalogue_dialog.nml:6

__navml_component__ = "PluginCatalogueDialog"

__all__ = ["PluginCatalogueDialog"]


class PluginCatalogueDialog(Dialog, _Component):
    """Options > Plugins > *Catalogue*: the plugin index's plugins, the ones with

    every word typed in *Find*, to install one.  Its answer is
    ``("install", id, version)`` -- the newest release for this Navigator,
    Python and machine -- or None.
    """

    #: The document this class was generated from.
    __navml_source__ = "plugin_catalogue_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    find_caption: Label    # plugin_catalogue_dialog.nml:22
    find: Field    # plugin_catalogue_dialog.nml:30
    entries: ListViewer    # plugin_catalogue_dialog.nml:39
    about: StaticText    # plugin_catalogue_dialog.nml:47
    note: StaticText    # plugin_catalogue_dialog.nml:57
    pick: Button    # plugin_catalogue_dialog.nml:65
    done: Button    # plugin_catalogue_dialog.nml:75

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.find_caption = Label(parent=self)    # plugin_catalogue_dialog.nml:21
        self.find = Field(parent=self)    # plugin_catalogue_dialog.nml:29
        self.entries = ListViewer(parent=self)    # plugin_catalogue_dialog.nml:38
        self.about = StaticText(parent=self)    # plugin_catalogue_dialog.nml:46
        self.note = StaticText(parent=self)    # plugin_catalogue_dialog.nml:56
        self.pick = Button(parent=self)    # plugin_catalogue_dialog.nml:64
        self.done = Button(parent=self)    # plugin_catalogue_dialog.nml:74

        self.modal_width = 76    # plugin_catalogue_dialog.nml:13
        self.modal_height = 21    # plugin_catalogue_dialog.nml:14
        self.title = _bind(lambda _o: _tr('Plugin catalogue'), yielding=True)    # plugin_catalogue_dialog.nml:15
        self.help_topic = 'plugins.md#the-catalogue'    # plugin_catalogue_dialog.nml:16
        self.buttons = 'none'    # plugin_catalogue_dialog.nml:17
        self.buttons_row = _bind(lambda _o: (self.pick, self.done))    # plugin_catalogue_dialog.nml:19

        self.find_caption.x = 2    # plugin_catalogue_dialog.nml:23
        self.find_caption.y = 1    # plugin_catalogue_dialog.nml:24
        self.find_caption.width = 14    # plugin_catalogue_dialog.nml:25
        self.find_caption.text = _bind(lambda _o: _tr('~F~ind'), yielding=True)    # plugin_catalogue_dialog.nml:26
        self.find_caption.link = _bind(lambda _o: self.find.entry)    # plugin_catalogue_dialog.nml:27

        self.find.x = 16    # plugin_catalogue_dialog.nml:31
        self.find.y = 1    # plugin_catalogue_dialog.nml:32
        self.find.width = 42    # plugin_catalogue_dialog.nml:33
        self.find.label_text = ''    # plugin_catalogue_dialog.nml:34
        self.find.label_width = 0    # plugin_catalogue_dialog.nml:35
        self.find.history_id = 'plugin_find'    # plugin_catalogue_dialog.nml:36

        self.entries.x = 2    # plugin_catalogue_dialog.nml:40
        self.entries.y = 3    # plugin_catalogue_dialog.nml:41
        self.entries.width = 56    # plugin_catalogue_dialog.nml:42
        self.entries.height = 11    # plugin_catalogue_dialog.nml:43

        self.about.x = 2    # plugin_catalogue_dialog.nml:48
        self.about.y = 15    # plugin_catalogue_dialog.nml:49
        self.about.width = 56    # plugin_catalogue_dialog.nml:50
        self.about.height = 3    # plugin_catalogue_dialog.nml:51
        self.about.text = ''    # plugin_catalogue_dialog.nml:52
        self.about.wrap = True    # plugin_catalogue_dialog.nml:53

        self.note.x = 2    # plugin_catalogue_dialog.nml:58
        self.note.y = 18    # plugin_catalogue_dialog.nml:59
        self.note.width = 72    # plugin_catalogue_dialog.nml:60
        self.note.height = 1    # plugin_catalogue_dialog.nml:61
        self.note.text = ''    # plugin_catalogue_dialog.nml:62

        self.pick.text = _bind(lambda _o: _tr('~I~nstall'), yielding=True)    # plugin_catalogue_dialog.nml:66
        self.pick.default = True    # plugin_catalogue_dialog.nml:67
        self.pick.x = 60    # plugin_catalogue_dialog.nml:68
        self.pick.y = 3    # plugin_catalogue_dialog.nml:69
        self.pick.width = 14    # plugin_catalogue_dialog.nml:70
        self.pick.height = 2    # plugin_catalogue_dialog.nml:71

        async def _on_click(event):    # plugin_catalogue_dialog.nml:72
            self.close(self.accept())
            return True
        self.pick.on_click = _on_click

        self.done.text = _bind(lambda _o: _tr('Close'), yielding=True)    # plugin_catalogue_dialog.nml:76
        self.done.x = 60    # plugin_catalogue_dialog.nml:77
        self.done.y = 5    # plugin_catalogue_dialog.nml:78
        self.done.width = 14    # plugin_catalogue_dialog.nml:79
        self.done.height = 2    # plugin_catalogue_dialog.nml:80

        async def _on_click(event):    # plugin_catalogue_dialog.nml:81
            self.close(None)
            return True
        self.done.on_click = _on_click

        self._navml_built(__class__)
