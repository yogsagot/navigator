# navml: generated
"""Generated from ``command_history_dialog.nml``.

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
from navigator.widgets.shell.command_history_dialog.history_list import HistoryList    # command_history_dialog.nml:1
from navigator.widgets.shell.process_list import ProcessFilter    # command_history_dialog.nml:2
from navkit.i18n import verbatim    # command_history_dialog.nml:3
from navml.widgets.dialog.button import Button    # command_history_dialog.nml:4
from navml.widgets.dialog.button_row import ButtonRow    # command_history_dialog.nml:5
from navml.widgets.dialog.dialog import Dialog    # command_history_dialog.nml:6
from navml.widgets.dialog.label import Label    # command_history_dialog.nml:7

__navml_component__ = "CommandHistoryDialog"

__all__ = ["CommandHistoryDialog"]


class CommandHistoryDialog(Dialog, _Component):
    """Alt+F8, Utilities > Commands History: DOS Navigator's ``dlgCommandsHistory``.

    The commands typed, the newest at the foot and the cursor on it, over
    *Run*, *Drop*, *Edit*, *Kill* and *Cancel* where ``DN.DNR`` put them.

    Over the list, a *Filter* line as Utilities > Process list has: a
    departure, asked for -- DN's box had only its rows.  Typing on the list
    goes to it (Space still marks), and the list shows only the commands that
    hold what is typed, in any case; Esc empties it, then cancels.  Opened at
    three quarters of the desktop, as Process list is, where DN's was 59 by 17.
    """

    #: The document this class was generated from.
    __navml_source__ = "command_history_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    filter_caption: Label    # command_history_dialog.nml:34
    filter: ProcessFilter    # command_history_dialog.nml:42
    clear_filter: Button    # command_history_dialog.nml:50
    commands: HistoryList    # command_history_dialog.nml:63
    run: Button    # command_history_dialog.nml:85
    drop: Button    # command_history_dialog.nml:92
    edit: Button    # command_history_dialog.nml:98
    kill: Button    # command_history_dialog.nml:104
    abandon: Button    # command_history_dialog.nml:109

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_abandon_click(self, event: _Event) -> bool:    # command_history_dialog.nml:109
        """``abandon`` raised an event whose handler is ``on_click``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.filter_caption = Label(parent=self)    # command_history_dialog.nml:33
        self.filter = ProcessFilter(parent=self)    # command_history_dialog.nml:41
        self.clear_filter = Button(parent=self)    # command_history_dialog.nml:49
        self.commands = HistoryList(parent=self)    # command_history_dialog.nml:62
        _w1 = ButtonRow(parent=self)    # command_history_dialog.nml:74
        self.run = Button(parent=_w1)    # command_history_dialog.nml:84
        self.drop = Button(parent=_w1)    # command_history_dialog.nml:91
        self.edit = Button(parent=_w1)    # command_history_dialog.nml:97
        self.kill = Button(parent=_w1)    # command_history_dialog.nml:103
        self.abandon = Button(parent=_w1)    # command_history_dialog.nml:108

        self.modal_width = _bind(    # command_history_dialog.nml:23
            lambda _o: max(59, min(_o.parent.width, _o.parent.width * 3 // 4)) if _o.parent is not None else 59
        )
        self.modal_height = _bind(    # command_history_dialog.nml:24
            lambda _o: max(17, min(_o.parent.height, (_o.parent.height - 3) * 3 // 4)) if _o.parent is not None else 17
        )
        self.title = _bind(lambda _o: _tr('Commands history'), yielding=True)    # command_history_dialog.nml:25
        self.help_topic = 'console.md#commands-history'    # command_history_dialog.nml:26
        self.buttons = 'none'    # command_history_dialog.nml:27
        self.first_focus = _bind(lambda _o: self.commands)    # command_history_dialog.nml:28
        self.buttons_row = _bind(    # command_history_dialog.nml:30
            lambda _o: (self.run, self.drop, self.edit, self.kill, self.abandon)
        )

        self.filter_caption.x = 2    # command_history_dialog.nml:35
        self.filter_caption.y = 1    # command_history_dialog.nml:36
        self.filter_caption.width = _bind(    # command_history_dialog.nml:37
            lambda _o: self.caption_width(_o.text) + 1
        )
        self.filter_caption.text = _bind(    # command_history_dialog.nml:38
            lambda _o: _tr('~F~ilter'),
            yielding=True,
        )
        self.filter_caption.link = _bind(lambda _o: self.filter)    # command_history_dialog.nml:39

        self.filter.y = 1    # command_history_dialog.nml:43
        self.filter.width = _bind(    # command_history_dialog.nml:44
            lambda _o: max(1, _o.parent.width - 6 - _o.x)
        )
        self.filter.x = _bind(    # command_history_dialog.nml:46
            lambda _o: self.filter_caption.x + self.filter_caption.width
        )

        self.clear_filter.text = verbatim('X')    # command_history_dialog.nml:52
        self.clear_filter.flat = True    # command_history_dialog.nml:53
        self.clear_filter.y = 1    # command_history_dialog.nml:54
        self.clear_filter.width = 3    # command_history_dialog.nml:55
        self.clear_filter.height = 1    # command_history_dialog.nml:56
        self.clear_filter.tooltip = _bind(    # command_history_dialog.nml:59
            lambda _o: _tr('Clear the filter'),
            yielding=True,
        )
        self.clear_filter.x = _bind(    # command_history_dialog.nml:58
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )

        async def _on_click(event):    # command_history_dialog.nml:60
            self.clear_filter()
            return True
        self.clear_filter.on_click = _on_click

        self.commands.framed = False    # command_history_dialog.nml:64
        self.commands.x = 2    # command_history_dialog.nml:66
        self.commands.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # command_history_dialog.nml:67
        self.commands.y = 2    # command_history_dialog.nml:68
        self.commands.height = _bind(lambda _o: max(0, _o.parent.height - 6))    # command_history_dialog.nml:69

        async def _on_killed(event):    # command_history_dialog.nml:70
            self.kill_selected()
            return True
        self.commands.on_killed = _on_killed

        async def _on_chosen(event):    # command_history_dialog.nml:71
            self._answer('run')
            return True
        self.commands.on_chosen = _on_chosen

        _w1.justify = 'start'    # command_history_dialog.nml:75
        _w1.button_width = 10    # command_history_dialog.nml:76
        _w1.spacing = 1    # command_history_dialog.nml:77
        _w1.height = 2    # command_history_dialog.nml:78
        _w1.x = 3# command_history_dialog.nml:80
        _w1.width = _bind(lambda _o: max(0, _o.parent.width - 3))    # command_history_dialog.nml:81
        _w1.y = _bind(lambda _o: max(0, _o.parent.height - 1 - _o.height))    # command_history_dialog.nml:82

        self.run.text = _bind(lambda _o: _tr('~R~un'), yielding=True)    # command_history_dialog.nml:86
        self.run.default = True    # command_history_dialog.nml:87

        async def _on_click(event):    # command_history_dialog.nml:88
            self._answer('run')
            return True
        self.run.on_click = _on_click

        self.drop.text = _bind(lambda _o: _tr('~D~rop'), yielding=True)    # command_history_dialog.nml:93

        async def _on_click(event):    # command_history_dialog.nml:94
            self._answer('drop')
            return True
        self.drop.on_click = _on_click

        self.edit.text = _bind(lambda _o: _tr('~E~dit'), yielding=True)    # command_history_dialog.nml:99

        async def _on_click(event):    # command_history_dialog.nml:100
            self.spawn(self.edit_selected())
            return True
        self.edit.on_click = _on_click

        self.kill.text = _bind(lambda _o: _tr('~K~ill'), yielding=True)    # command_history_dialog.nml:105

        async def _on_click(event):    # command_history_dialog.nml:106
            self.kill_selected()
            return True
        self.kill.on_click = _on_click

        self.abandon.text = _bind(lambda _o: _tr('Cancel'), yielding=True)    # command_history_dialog.nml:110
        self.abandon.on_click = self.on_abandon_click    # command_history_dialog.nml:109

        self._navml_built(__class__)
