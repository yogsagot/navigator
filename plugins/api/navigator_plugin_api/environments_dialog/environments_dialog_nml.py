# navml: generated
"""Generated from ``environments_dialog.nml``.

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
from navml.widgets.dialog.button import Button    # environments_dialog.nml:1
from navml.widgets.dialog.dialog import Dialog    # environments_dialog.nml:2
from navml.widgets.dialog.label import Label    # environments_dialog.nml:3
from navml.widgets.dialog.list_viewer import ListViewer    # environments_dialog.nml:4
from navml.widgets.dialog.static_text import StaticText    # environments_dialog.nml:5
from navigator_plugin_api.entry_pane import EntryPane    # environments_dialog.nml:6

__navml_component__ = "EnvironmentsDialog"

__all__ = ["EnvironmentsDialog"]


class EnvironmentsDialog(Dialog, _Component):
    """A collection's environments (``environments/NAME.bru``) and each one's

    variables -- Bruno's environment settings.  A variable marked *Secret*
    has its value kept in the desktop's keyring, never in the file, which is
    meant for git: the file only names it under ``vars:secret``.
    """

    #: The document this class was generated from.
    __navml_source__ = "environments_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    list_caption: Label    # environments_dialog.nml:20
    names: ListViewer    # environments_dialog.nml:28
    new_button: Button    # environments_dialog.nml:35
    rename_button: Button    # environments_dialog.nml:44
    delete_button: Button    # environments_dialog.nml:53
    vars_caption: Label    # environments_dialog.nml:62
    variables: EntryPane    # environments_dialog.nml:70
    note: StaticText    # environments_dialog.nml:79

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_variables_entries_changed(self, event: _Event) -> bool:    # environments_dialog.nml:70
        """``variables`` raised an event whose handler is ``on_entries_changed``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.list_caption = Label(parent=self)    # environments_dialog.nml:19
        self.names = ListViewer(parent=self)    # environments_dialog.nml:27
        self.new_button = Button(parent=self)    # environments_dialog.nml:34
        self.rename_button = Button(parent=self)    # environments_dialog.nml:43
        self.delete_button = Button(parent=self)    # environments_dialog.nml:52
        self.vars_caption = Label(parent=self)    # environments_dialog.nml:61
        self.variables = EntryPane(parent=self)    # environments_dialog.nml:69
        self.note = StaticText(parent=self)    # environments_dialog.nml:78

        self.modal_width = 86    # environments_dialog.nml:13
        self.modal_height = 21    # environments_dialog.nml:14
        self.title = _bind(lambda _o: _tr('Environments'), yielding=True)    # environments_dialog.nml:15
        self.help_topic = 'plugin_api/README.md'    # environments_dialog.nml:16
        self.buttons = 'ok-cancel'    # environments_dialog.nml:17

        self.list_caption.x = 2    # environments_dialog.nml:21
        self.list_caption.y = 1    # environments_dialog.nml:22
        self.list_caption.width = 20    # environments_dialog.nml:23
        self.list_caption.text = _bind(    # environments_dialog.nml:24
            lambda _o: _tr('~E~nvironments'),
            yielding=True,
        )
        self.list_caption.link = _bind(lambda _o: self.names)    # environments_dialog.nml:25

        self.names.x = 2    # environments_dialog.nml:29
        self.names.y = 2    # environments_dialog.nml:30
        self.names.width = 24    # environments_dialog.nml:31
        self.names.height = 10    # environments_dialog.nml:32

        self.new_button.text = _bind(lambda _o: _tr('Ne~w~'), yielding=True)    # environments_dialog.nml:36
        self.new_button.x = 2    # environments_dialog.nml:37
        self.new_button.y = 12    # environments_dialog.nml:38
        self.new_button.width = 11    # environments_dialog.nml:39
        self.new_button.height = 2    # environments_dialog.nml:40

        async def _on_click(event):    # environments_dialog.nml:41
            self.spawn(self.new_environment())
            return True
        self.new_button.on_click = _on_click

        self.rename_button.text = _bind(    # environments_dialog.nml:45
            lambda _o: _tr('Rena~m~e'),
            yielding=True,
        )
        self.rename_button.x = 14    # environments_dialog.nml:46
        self.rename_button.y = 12    # environments_dialog.nml:47
        self.rename_button.width = 12    # environments_dialog.nml:48
        self.rename_button.height = 2    # environments_dialog.nml:49

        async def _on_click(event):    # environments_dialog.nml:50
            self.spawn(self.rename_environment())
            return True
        self.rename_button.on_click = _on_click

        self.delete_button.text = _bind(    # environments_dialog.nml:54
            lambda _o: _tr('Remo~v~e'),
            yielding=True,
        )
        self.delete_button.x = 2    # environments_dialog.nml:55
        self.delete_button.y = 14    # environments_dialog.nml:56
        self.delete_button.width = 12    # environments_dialog.nml:57
        self.delete_button.height = 2    # environments_dialog.nml:58

        async def _on_click(event):    # environments_dialog.nml:59
            self.remove_environment()
            return True
        self.delete_button.on_click = _on_click

        self.vars_caption.x = 28    # environments_dialog.nml:63
        self.vars_caption.y = 1    # environments_dialog.nml:64
        self.vars_caption.width = 30    # environments_dialog.nml:65
        self.vars_caption.text = _bind(    # environments_dialog.nml:66
            lambda _o: _tr('Va~r~iables'),
            yielding=True,
        )
        self.vars_caption.link = _bind(lambda _o: self.variables)    # environments_dialog.nml:67

        self.variables.x = 28    # environments_dialog.nml:71
        self.variables.y = 2    # environments_dialog.nml:72
        self.variables.height = 12    # environments_dialog.nml:73
        self.variables.width = _bind(    # environments_dialog.nml:75
            lambda _o: max(0, _o.parent.width - 2 - _o.x)
        )
        self.variables.on_entries_changed = self.on_variables_entries_changed    # environments_dialog.nml:70

        self.note.y = 16    # environments_dialog.nml:80
        self.note.x = 2    # environments_dialog.nml:82
        self.note.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # environments_dialog.nml:83

        self._navml_built(__class__)
