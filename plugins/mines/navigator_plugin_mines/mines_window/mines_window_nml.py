# navml: generated
"""Generated from ``mines_window.nml``.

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
from navigator_plugin_mines.commands import MinesScores, MinesSetup, NewMines    # mines_window.nml:1
from navigator_plugin_mines.mines_window.board import MinesBoard    # mines_window.nml:2
from navml.commands import CloseWindow    # mines_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # mines_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # mines_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # mines_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # mines_window.nml:7
from navml.widgets.timer import Timer    # mines_window.nml:8
from navml.widgets.window import Window    # mines_window.nml:9

__navml_component__ = "MinesWindow"

__all__ = ["MinesWindow"]


class MinesWindow(Window, _Component):
    """≡ > Mines: the field, and the mines left and the time over it.  One at a

    time; it sizes itself to the field.
    """

    #: The document this class was generated from.
    __navml_source__ = "mines_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # mines_window.nml:19
        'escape': CloseWindow,    # mines_window.nml:20
        'f2': NewMines,    # mines_window.nml:21
        'f4': MinesScores,    # mines_window.nml:22
        'f5': MinesSetup,    # mines_window.nml:23
    }

    #: Ids, annotated so the hand-written half completes them.
    info: StaticText    # mines_window.nml:35
    board: MinesBoard    # mines_window.nml:44
    game_menu: SubMenu    # mines_window.nml:48
    clock: Timer    # mines_window.nml:57

    #: The commands this component handles.
    async def on_new_mines(self, event: _Any) -> bool:    # mines_window.nml:26
        """``NewMines``."""
        self.new_game()
        return True

    async def on_mines_scores(self, event: _Any) -> bool:    # mines_window.nml:27
        """``MinesScores``."""
        self.spawn(self.show_scores())
        return True

    async def on_mines_setup(self, event: _Any) -> bool:    # mines_window.nml:28
        """``MinesSetup``."""
        self.spawn(self.setup())
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.info = StaticText(parent=self)    # mines_window.nml:34
        self.board = MinesBoard(parent=self)    # mines_window.nml:43
        self.game_menu = SubMenu(parent=self)    # mines_window.nml:47
        _w1 = MenuItem(parent=self.game_menu)    # mines_window.nml:49
        _w2 = MenuItem(parent=self.game_menu)    # mines_window.nml:50
        _w3 = MenuItem(parent=self.game_menu)    # mines_window.nml:51
        _w4 = MenuLine(parent=self.game_menu)    # mines_window.nml:52
        _w5 = MenuItem(parent=self.game_menu)    # mines_window.nml:53
        self.clock = Timer(parent=self)    # mines_window.nml:56

        self.title = _bind(lambda _o: _tr('Mines'), yielding=True)    # mines_window.nml:14
        self.help_topic = 'plugin_mines/README.md'    # mines_window.nml:15
        self.zoomable = False    # mines_window.nml:16
        self.resizable = False    # mines_window.nml:17
        self.local_menu = _bind(lambda _o: self.game_menu)    # mines_window.nml:30
        self.first_focus = _bind(lambda _o: self.board)    # mines_window.nml:31

        self.info.wrap = False    # mines_window.nml:36
        self.info.height = 1    # mines_window.nml:37
        self.info.x = 2    # mines_window.nml:39
        self.info.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # mines_window.nml:40
        self.info.y = 1    # mines_window.nml:41

        self.board.y = 2    # mines_window.nml:45

        self.game_menu.text = _bind(lambda _o: _tr('~G~ame'), yielding=True)    # mines_window.nml:47
        self.game_menu.after = 'File'    # mines_window.nml:47

        _w1.text = _bind(lambda _o: _tr('~N~ew'), yielding=True)    # mines_window.nml:49
        _w1.command = NewMines    # mines_window.nml:49
        _w1.key = 'F2'    # mines_window.nml:49

        _w2.text = _bind(lambda _o: _tr('~B~est times'), yielding=True)    # mines_window.nml:50
        _w2.command = MinesScores    # mines_window.nml:50
        _w2.key = 'F4'    # mines_window.nml:50

        _w3.text = _bind(lambda _o: _tr('~S~etup'), yielding=True)    # mines_window.nml:51
        _w3.command = MinesSetup    # mines_window.nml:51
        _w3.key = 'F5'    # mines_window.nml:51

        _w5.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # mines_window.nml:53
        _w5.command = CloseWindow    # mines_window.nml:53

        self.clock.interval = 1000    # mines_window.nml:58

        async def _on_timer(event):    # mines_window.nml:59
            self.tick()
            return True
        self.clock.on_timer = _on_timer

        self._navml_built(__class__)
