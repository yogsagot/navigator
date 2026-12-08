# navml: generated
"""Generated from ``fifteen_window.nml``.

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
from navigator_plugin_fifteen.commands import FifteenScores, FifteenSetup, NewFifteen    # fifteen_window.nml:1
from navigator_plugin_fifteen.fifteen_window.tile_board import TileBoard    # fifteen_window.nml:2
from navml.commands import CloseWindow    # fifteen_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # fifteen_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # fifteen_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # fifteen_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # fifteen_window.nml:7
from navml.widgets.timer import Timer    # fifteen_window.nml:8
from navml.widgets.window import Window    # fifteen_window.nml:9

__navml_component__ = "FifteenWindow"

__all__ = ["FifteenWindow"]


class FifteenWindow(Window, _Component):
    """≡ > Fifteen puzzle: the tiles to slide into order, the moves and the time

    over them.  One at a time; it sizes itself to the board.
    """

    #: The document this class was generated from.
    __navml_source__ = "fifteen_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # fifteen_window.nml:19
        'escape': CloseWindow,    # fifteen_window.nml:20
        'f2': NewFifteen,    # fifteen_window.nml:21
        'f4': FifteenScores,    # fifteen_window.nml:22
        'f5': FifteenSetup,    # fifteen_window.nml:23
    }

    #: Ids, annotated so the hand-written half completes them.
    info: StaticText    # fifteen_window.nml:35
    board: TileBoard    # fifteen_window.nml:45
    game_menu: SubMenu    # fifteen_window.nml:50
    clock: Timer    # fifteen_window.nml:59

    #: The commands this component handles.
    async def on_new_fifteen(self, event: _Any) -> bool:    # fifteen_window.nml:26
        """``NewFifteen``."""
        self.new_game()
        return True

    async def on_fifteen_scores(self, event: _Any) -> bool:    # fifteen_window.nml:27
        """``FifteenScores``."""
        self.spawn(self.show_scores())
        return True

    async def on_fifteen_setup(self, event: _Any) -> bool:    # fifteen_window.nml:28
        """``FifteenSetup``."""
        self.spawn(self.setup())
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.info = StaticText(parent=self)    # fifteen_window.nml:34
        self.board = TileBoard(parent=self)    # fifteen_window.nml:44
        self.game_menu = SubMenu(parent=self)    # fifteen_window.nml:49
        _w1 = MenuItem(parent=self.game_menu)    # fifteen_window.nml:51
        _w2 = MenuItem(parent=self.game_menu)    # fifteen_window.nml:52
        _w3 = MenuItem(parent=self.game_menu)    # fifteen_window.nml:53
        _w4 = MenuLine(parent=self.game_menu)    # fifteen_window.nml:54
        _w5 = MenuItem(parent=self.game_menu)    # fifteen_window.nml:55
        self.clock = Timer(parent=self)    # fifteen_window.nml:58

        self.title = _bind(lambda _o: _tr('Fifteen Puzzle'), yielding=True)    # fifteen_window.nml:14
        self.help_topic = 'plugin_fifteen/README.md'    # fifteen_window.nml:15
        self.zoomable = False    # fifteen_window.nml:16
        self.resizable = False    # fifteen_window.nml:17
        self.local_menu = _bind(lambda _o: self.game_menu)    # fifteen_window.nml:30
        self.first_focus = _bind(lambda _o: self.board)    # fifteen_window.nml:31

        self.info.wrap = False    # fifteen_window.nml:36
        self.info.align = 'center'    # fifteen_window.nml:37
        self.info.height = 1    # fifteen_window.nml:38
        self.info.x = 2    # fifteen_window.nml:40
        self.info.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # fifteen_window.nml:41
        self.info.y = 1    # fifteen_window.nml:42

        self.board.x = 2    # fifteen_window.nml:46
        self.board.y = 3    # fifteen_window.nml:47

        self.game_menu.text = _bind(lambda _o: _tr('~G~ame'), yielding=True)    # fifteen_window.nml:49
        self.game_menu.after = 'File'    # fifteen_window.nml:49

        _w1.text = _bind(lambda _o: _tr('~N~ew'), yielding=True)    # fifteen_window.nml:51
        _w1.command = NewFifteen    # fifteen_window.nml:51
        _w1.key = 'F2'    # fifteen_window.nml:51

        _w2.text = _bind(lambda _o: _tr('~B~est scores'), yielding=True)    # fifteen_window.nml:52
        _w2.command = FifteenScores    # fifteen_window.nml:52
        _w2.key = 'F4'    # fifteen_window.nml:52

        _w3.text = _bind(lambda _o: _tr('~S~etup'), yielding=True)    # fifteen_window.nml:53
        _w3.command = FifteenSetup    # fifteen_window.nml:53
        _w3.key = 'F5'    # fifteen_window.nml:53

        _w5.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # fifteen_window.nml:55
        _w5.command = CloseWindow    # fifteen_window.nml:55

        self.clock.interval = 1000    # fifteen_window.nml:60

        async def _on_timer(event):    # fifteen_window.nml:61
            self.tick()
            return True
        self.clock.on_timer = _on_timer

        self._navml_built(__class__)
