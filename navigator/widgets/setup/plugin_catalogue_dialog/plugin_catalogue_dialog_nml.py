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

from navkit.events import Event as _Event
from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind

from navml.component import Component as _Component
from navigator.widgets.setup.plugin_catalogue_dialog.catalogue_list import CatalogueList    # plugin_catalogue_dialog.nml:1
from navml.widgets.dialog.button import Button    # plugin_catalogue_dialog.nml:2
from navml.widgets.dialog.choice_field import ChoiceField    # plugin_catalogue_dialog.nml:3
from navml.widgets.dialog.dialog import Dialog    # plugin_catalogue_dialog.nml:4
from navml.widgets.dialog.field import Field    # plugin_catalogue_dialog.nml:5
from navml.widgets.dialog.label import Label    # plugin_catalogue_dialog.nml:6
from navml.widgets.dialog.static_text import StaticText    # plugin_catalogue_dialog.nml:7

__navml_component__ = "PluginCatalogueDialog"

__all__ = ["PluginCatalogueDialog"]


class PluginCatalogueDialog(Dialog, _Component):
    """Options > Plugins > *Catalogue*: the plugin index's plugins in a grid --

    what each is here (installed, an update, not installed, none for this
    Navigator), its id, name, category, latest release, installed version and
    description -- the ones of the *Category* chosen with every word typed in
    *Find* (in the id, name, description or tags), to install or update one
    -- or, with *Update all*, every one with an update -- for the next start,
    the box staying open.  As wide and tall as the screen allows.  Its answer
    is the records (``store.Installed``) of what it installed, the last one
    last, or None when it installed nothing.
    """

    #: The document this class was generated from.
    __navml_source__ = "plugin_catalogue_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    find_caption: Label    # plugin_catalogue_dialog.nml:28
    find: Field    # plugin_catalogue_dialog.nml:37
    update_all_button: Button    # plugin_catalogue_dialog.nml:47
    category: ChoiceField    # plugin_catalogue_dialog.nml:58
    counts: StaticText    # plugin_catalogue_dialog.nml:67
    entries: CatalogueList    # plugin_catalogue_dialog.nml:78
    about: StaticText    # plugin_catalogue_dialog.nml:87
    note: StaticText    # plugin_catalogue_dialog.nml:98
    pick: Button    # plugin_catalogue_dialog.nml:107
    done: Button    # plugin_catalogue_dialog.nml:118

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_entries_chosen(self, event: _Event) -> bool:    # plugin_catalogue_dialog.nml:78
        """``entries`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_entries_sort_chosen(self, event: _Event) -> bool:    # plugin_catalogue_dialog.nml:78
        """``entries`` raised an event whose handler is ``on_sort_chosen``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.find_caption = Label(parent=self)    # plugin_catalogue_dialog.nml:27
        self.find = Field(parent=self)    # plugin_catalogue_dialog.nml:36
        self.update_all_button = Button(parent=self)    # plugin_catalogue_dialog.nml:46
        self.category = ChoiceField(parent=self)    # plugin_catalogue_dialog.nml:57
        self.counts = StaticText(parent=self)    # plugin_catalogue_dialog.nml:66
        self.entries = CatalogueList(parent=self)    # plugin_catalogue_dialog.nml:77
        self.about = StaticText(parent=self)    # plugin_catalogue_dialog.nml:86
        self.note = StaticText(parent=self)    # plugin_catalogue_dialog.nml:97
        self.pick = Button(parent=self)    # plugin_catalogue_dialog.nml:106
        self.done = Button(parent=self)    # plugin_catalogue_dialog.nml:117

        self.modal_width = _bind(    # plugin_catalogue_dialog.nml:19
            lambda _o: max(76, min(_o.parent.width - 4, 150)) if _o.parent is not None else 76
        )
        self.modal_height = _bind(    # plugin_catalogue_dialog.nml:20
            lambda _o: max(21, min(_o.parent.height - 2, 40)) if _o.parent is not None else 21
        )
        self.title = _bind(lambda _o: _tr('Plugin catalogue'), yielding=True)    # plugin_catalogue_dialog.nml:21
        self.help_topic = 'plugins.md#the-catalogue'    # plugin_catalogue_dialog.nml:22
        self.buttons = 'none'    # plugin_catalogue_dialog.nml:23
        self.buttons_row = _bind(lambda _o: (self.pick, self.done))    # plugin_catalogue_dialog.nml:25

        self.find_caption.x = 2    # plugin_catalogue_dialog.nml:29
        self.find_caption.y = 1    # plugin_catalogue_dialog.nml:30
        self.find_caption.width = 12    # plugin_catalogue_dialog.nml:31
        self.find_caption.text = _bind(lambda _o: _tr('~F~ind'), yielding=True)    # plugin_catalogue_dialog.nml:32
        self.find_caption.link = _bind(lambda _o: self.find.entry)    # plugin_catalogue_dialog.nml:33

        self.find.x = 14    # plugin_catalogue_dialog.nml:38
        self.find.y = 1    # plugin_catalogue_dialog.nml:39
        self.find.width = _bind(    # plugin_catalogue_dialog.nml:40
            lambda _o: max(10, self.width - 14 - 2 - self.update_all_button.width - 2)
        )
        self.find.label_text = ''    # plugin_catalogue_dialog.nml:41
        self.find.label_width = 0    # plugin_catalogue_dialog.nml:42
        self.find.history_id = 'plugin_find'    # plugin_catalogue_dialog.nml:43

        self.update_all_button.text = _bind(    # plugin_catalogue_dialog.nml:48
            lambda _o: _tr('Update ~a~ll'),
            yielding=True,
        )
        self.update_all_button.y = 1    # plugin_catalogue_dialog.nml:49
        self.update_all_button.width = _bind(    # plugin_catalogue_dialog.nml:50
            lambda _o: max(14, self.caption_width(_o.text) + 5)
        )
        self.update_all_button.height = 2    # plugin_catalogue_dialog.nml:51
        self.update_all_button.x = _bind(    # plugin_catalogue_dialog.nml:53
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # plugin_catalogue_dialog.nml:54
            self.spawn(self.update_all())
            return True
        self.update_all_button.on_click = _on_click

        self.category.x = 2    # plugin_catalogue_dialog.nml:59
        self.category.y = 2    # plugin_catalogue_dialog.nml:60
        self.category.width = 44    # plugin_catalogue_dialog.nml:61
        self.category.label_text = _bind(    # plugin_catalogue_dialog.nml:62
            lambda _o: _tr('~C~ategory'),
            yielding=True,
        )
        self.category.label_width = 12    # plugin_catalogue_dialog.nml:63

        self.counts.y = 3    # plugin_catalogue_dialog.nml:68
        self.counts.height = 1    # plugin_catalogue_dialog.nml:69
        self.counts.wrap = False    # plugin_catalogue_dialog.nml:70
        self.counts.text = ''    # plugin_catalogue_dialog.nml:71
        self.counts.x = 2    # plugin_catalogue_dialog.nml:73
        self.counts.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # plugin_catalogue_dialog.nml:74

        self.entries.x = 2    # plugin_catalogue_dialog.nml:80
        self.entries.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # plugin_catalogue_dialog.nml:81
        self.entries.y = 4    # plugin_catalogue_dialog.nml:82
        self.entries.height = _bind(lambda _o: max(0, _o.parent.height - 10))    # plugin_catalogue_dialog.nml:83
        self.entries.on_chosen = self.on_entries_chosen    # plugin_catalogue_dialog.nml:78
        self.entries.on_sort_chosen = self.on_entries_sort_chosen    # plugin_catalogue_dialog.nml:78

        self.about.height = 4    # plugin_catalogue_dialog.nml:88
        self.about.text = ''    # plugin_catalogue_dialog.nml:89
        self.about.wrap = True    # plugin_catalogue_dialog.nml:90
        self.about.x = 2    # plugin_catalogue_dialog.nml:92
        self.about.width = _bind(lambda _o: max(0, _o.parent.width - 20))    # plugin_catalogue_dialog.nml:93
        self.about.y = _bind(    # plugin_catalogue_dialog.nml:94
            lambda _o: max(0, _o.parent.height - 2 - _o.height)
        )

        self.note.height = 1    # plugin_catalogue_dialog.nml:99
        self.note.text = ''    # plugin_catalogue_dialog.nml:100
        self.note.x = 2    # plugin_catalogue_dialog.nml:102
        self.note.width = _bind(lambda _o: max(0, _o.parent.width - 20))    # plugin_catalogue_dialog.nml:103
        self.note.y = _bind(    # plugin_catalogue_dialog.nml:104
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        self.pick.text = _bind(lambda _o: _tr('~I~nstall'), yielding=True)    # plugin_catalogue_dialog.nml:108
        self.pick.default = True    # plugin_catalogue_dialog.nml:109
        self.pick.width = 14    # plugin_catalogue_dialog.nml:110
        self.pick.height = 2    # plugin_catalogue_dialog.nml:111
        self.pick.x = _bind(lambda _o: max(0, _o.parent.width - 2 - _o.width))    # plugin_catalogue_dialog.nml:113
        self.pick.y = _bind(    # plugin_catalogue_dialog.nml:114
            lambda _o: max(0, _o.parent.height - 3 - _o.height)
        )

        async def _on_click(event):    # plugin_catalogue_dialog.nml:115
            self.spawn(self.install_current())
            return True
        self.pick.on_click = _on_click

        self.done.text = _bind(lambda _o: _tr('Close'), yielding=True)    # plugin_catalogue_dialog.nml:119
        self.done.width = 14    # plugin_catalogue_dialog.nml:120
        self.done.height = 2    # plugin_catalogue_dialog.nml:121
        self.done.x = _bind(lambda _o: max(0, _o.parent.width - 2 - _o.width))    # plugin_catalogue_dialog.nml:123
        self.done.y = _bind(    # plugin_catalogue_dialog.nml:124
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        async def _on_click(event):    # plugin_catalogue_dialog.nml:125
            self.close(self.installed or None)
            return True
        self.done.on_click = _on_click

        self._navml_built(__class__)
