# navml: generated
"""Generated from ``entry_pane.nml``.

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
from navml.widgets.dialog.button import Button    # entry_pane.nml:1
from navml.widgets.dialog.tab_page import TabPage    # entry_pane.nml:2
from navml.widgets.dialog.list_viewer import ListViewer    # entry_pane.nml:3

__navml_component__ = "EntryPane"

__all__ = ["EntryPane"]


class EntryPane(TabPage, _Component):
    """A request's ``name: value`` lines on a page of their own -- the query,

    the headers, the variables, a form's fields, an auth's fields -- as
    Alt+E's *Xattrs* page lists attributes: the lines on the left, a line
    not sent marked, and *Add*, *Edit*, *Delete* and *Toggle* (sent or not) two
    by two on the right, so a short page has room for all four.  Enter edits, Ins adds, Del deletes, Space switches.
    """

    #: The document this class was generated from.
    __navml_source__ = "entry_pane.nml"

    #: Ids, annotated so the hand-written half completes them.
    lines: ListViewer    # entry_pane.nml:12
    add_button: Button    # entry_pane.nml:20
    edit_button: Button    # entry_pane.nml:30
    delete_button: Button    # entry_pane.nml:40
    toggle_button: Button    # entry_pane.nml:50

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.lines = ListViewer(parent=self)    # entry_pane.nml:11
        self.add_button = Button(parent=self)    # entry_pane.nml:19
        self.edit_button = Button(parent=self)    # entry_pane.nml:29
        self.delete_button = Button(parent=self)    # entry_pane.nml:39
        self.toggle_button = Button(parent=self)    # entry_pane.nml:49

        self.lines.y = 0    # entry_pane.nml:13
        self.lines.x = 0    # entry_pane.nml:15
        self.lines.width = _bind(lambda _o: max(0, _o.parent.width - 24))    # entry_pane.nml:16
        self.lines.height = _bind(lambda _o: max(0, _o.parent.height - _o.y))    # entry_pane.nml:17

        self.add_button.text = _bind(lambda _o: _tr('~A~dd'), yielding=True)    # entry_pane.nml:21
        self.add_button.y = 0    # entry_pane.nml:22
        self.add_button.width = 11    # entry_pane.nml:23
        self.add_button.height = 2    # entry_pane.nml:24
        self.add_button.x = _bind(    # entry_pane.nml:26
            lambda _o: max(0, _o.parent.width - 12 - _o.width)
        )

        async def _on_click(event):    # entry_pane.nml:27
            self.spawn(self.add_entry())
            return True
        self.add_button.on_click = _on_click

        self.edit_button.text = _bind(lambda _o: _tr('~E~dit'), yielding=True)    # entry_pane.nml:31
        self.edit_button.y = 0    # entry_pane.nml:32
        self.edit_button.width = 11    # entry_pane.nml:33
        self.edit_button.height = 2    # entry_pane.nml:34
        self.edit_button.x = _bind(    # entry_pane.nml:36
            lambda _o: max(0, _o.parent.width - _o.width)
        )

        async def _on_click(event):    # entry_pane.nml:37
            self.spawn(self.edit_entry())
            return True
        self.edit_button.on_click = _on_click

        self.delete_button.text = _bind(    # entry_pane.nml:41
            lambda _o: _tr('~D~elete'),
            yielding=True,
        )
        self.delete_button.y = 2    # entry_pane.nml:42
        self.delete_button.width = 11    # entry_pane.nml:43
        self.delete_button.height = 2    # entry_pane.nml:44
        self.delete_button.x = _bind(    # entry_pane.nml:46
            lambda _o: max(0, _o.parent.width - 12 - _o.width)
        )

        async def _on_click(event):    # entry_pane.nml:47
            self.delete_entry()
            return True
        self.delete_button.on_click = _on_click

        self.toggle_button.text = _bind(    # entry_pane.nml:51
            lambda _o: _tr('Tog~g~le'),
            yielding=True,
        )
        self.toggle_button.y = 2    # entry_pane.nml:52
        self.toggle_button.width = 11    # entry_pane.nml:53
        self.toggle_button.height = 2    # entry_pane.nml:54
        self.toggle_button.x = _bind(    # entry_pane.nml:56
            lambda _o: max(0, _o.parent.width - _o.width)
        )

        async def _on_click(event):    # entry_pane.nml:57
            self.toggle_entry()
            return True
        self.toggle_button.on_click = _on_click

        self._navml_built(__class__)
