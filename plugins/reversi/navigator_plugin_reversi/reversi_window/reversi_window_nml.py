# navml: generated
"""Generated from ``reversi_window.nml``.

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
from navigator_plugin_reversi.commands import NewReversi, ReversiRecordShow, ReversiSetup, ReversiUndo    # reversi_window.nml:1
from navigator_plugin_reversi.reversi_window.board import ReversiBoard    # reversi_window.nml:2
from navml.commands import CloseWindow    # reversi_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # reversi_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # reversi_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # reversi_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # reversi_window.nml:7
from navml.widgets.window import Window    # reversi_window.nml:8

__navml_component__ = "ReversiWindow"

__all__ = ["ReversiWindow"]


class ReversiWindow(Window, _Component):
    """≡ > Reversi: the board, the discs counted over it, whose move it is (or

    who won) under it.  One at a time.
    """

    #: The document this class was generated from.
    __navml_source__ = "reversi_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # reversi_window.nml:20
        'escape': CloseWindow,    # reversi_window.nml:21
        'f2': NewReversi,    # reversi_window.nml:22
        'f4': ReversiRecordShow,    # reversi_window.nml:23
        'f5': ReversiSetup,    # reversi_window.nml:24
        'ctrl+z': ReversiUndo,    # reversi_window.nml:25
        'alt+backspace': ReversiUndo,    # reversi_window.nml:26
    }

    #: Ids, annotated so the hand-written half completes them.
    info: StaticText    # reversi_window.nml:39
    board: ReversiBoard    # reversi_window.nml:49
    said: StaticText    # reversi_window.nml:55
    game_menu: SubMenu    # reversi_window.nml:65

    #: The commands this component handles.
    async def on_new_reversi(self, event: _Any) -> bool:    # reversi_window.nml:29
        """``NewReversi``."""
        self.new_game()
        return True

    async def on_reversi_undo(self, event: _Any) -> bool:    # reversi_window.nml:30
        """``ReversiUndo``."""
        self.undo()
        return True

    async def on_reversi_record_show(self, event: _Any) -> bool:    # reversi_window.nml:31
        """``ReversiRecordShow``."""
        self.spawn(self.show_record())
        return True

    async def on_reversi_setup(self, event: _Any) -> bool:    # reversi_window.nml:32
        """``ReversiSetup``."""
        self.spawn(self.setup())
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.info = StaticText(parent=self)    # reversi_window.nml:38
        self.board = ReversiBoard(parent=self)    # reversi_window.nml:48
        self.said = StaticText(parent=self)    # reversi_window.nml:54
        self.game_menu = SubMenu(parent=self)    # reversi_window.nml:64
        _w1 = MenuItem(parent=self.game_menu)    # reversi_window.nml:66
        _w2 = MenuItem(parent=self.game_menu)    # reversi_window.nml:67
        _w3 = MenuLine(parent=self.game_menu)    # reversi_window.nml:68
        _w4 = MenuItem(parent=self.game_menu)    # reversi_window.nml:69
        _w5 = MenuItem(parent=self.game_menu)    # reversi_window.nml:70
        _w6 = MenuLine(parent=self.game_menu)    # reversi_window.nml:71
        _w7 = MenuItem(parent=self.game_menu)    # reversi_window.nml:72

        self.title = _bind(lambda _o: _tr('Reversi'), yielding=True)    # reversi_window.nml:13
        self.help_topic = 'plugin_reversi/README.md'    # reversi_window.nml:14
        self.zoomable = False    # reversi_window.nml:15
        self.resizable = False    # reversi_window.nml:16
        self.width = 38    # reversi_window.nml:17
        self.height = 22    # reversi_window.nml:18
        self.local_menu = _bind(lambda _o: self.game_menu)    # reversi_window.nml:34
        self.first_focus = _bind(lambda _o: self.board)    # reversi_window.nml:35

        self.info.wrap = False    # reversi_window.nml:40
        self.info.align = 'center'    # reversi_window.nml:41
        self.info.height = 1    # reversi_window.nml:42
        self.info.x = 2    # reversi_window.nml:44
        self.info.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # reversi_window.nml:45
        self.info.y = 1    # reversi_window.nml:46

        self.board.x = 3    # reversi_window.nml:50
        self.board.y = 3    # reversi_window.nml:51

        self.said.wrap = False    # reversi_window.nml:56
        self.said.align = 'center'    # reversi_window.nml:57
        self.said.height = 1    # reversi_window.nml:58
        self.said.x = 1    # reversi_window.nml:60
        self.said.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # reversi_window.nml:61
        self.said.y = _bind(    # reversi_window.nml:62
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        self.game_menu.text = _bind(lambda _o: _tr('~G~ame'), yielding=True)    # reversi_window.nml:64
        self.game_menu.after = 'File'    # reversi_window.nml:64

        _w1.text = _bind(lambda _o: _tr('~N~ew'), yielding=True)    # reversi_window.nml:66
        _w1.command = NewReversi    # reversi_window.nml:66
        _w1.key = 'F2'    # reversi_window.nml:66

        _w2.text = _bind(lambda _o: _tr('~U~ndo move'), yielding=True)    # reversi_window.nml:67
        _w2.command = ReversiUndo    # reversi_window.nml:67
        _w2.key = 'Ctrl-Z'    # reversi_window.nml:67

        _w4.text = _bind(lambda _o: _tr('~R~ecord'), yielding=True)    # reversi_window.nml:69
        _w4.command = ReversiRecordShow    # reversi_window.nml:69
        _w4.key = 'F4'    # reversi_window.nml:69

        _w5.text = _bind(lambda _o: _tr('~S~etup'), yielding=True)    # reversi_window.nml:70
        _w5.command = ReversiSetup    # reversi_window.nml:70
        _w5.key = 'F5'    # reversi_window.nml:70

        _w7.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # reversi_window.nml:72
        _w7.command = CloseWindow    # reversi_window.nml:72

        self._navml_built(__class__)
