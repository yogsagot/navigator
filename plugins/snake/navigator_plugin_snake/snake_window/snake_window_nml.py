# navml: generated
"""Generated from ``snake_window.nml``.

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
from navigator_plugin_snake.commands import NewSnake, PauseSnake, SnakeScores, SnakeSetup    # snake_window.nml:1
from navigator_plugin_snake.snake_window.field import SnakeField    # snake_window.nml:2
from navml.commands import CloseWindow    # snake_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # snake_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # snake_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # snake_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # snake_window.nml:7
from navml.widgets.timer import Timer    # snake_window.nml:8
from navml.widgets.window import Window    # snake_window.nml:9

__navml_component__ = "SnakeWindow"

__all__ = ["SnakeWindow"]


class SnakeWindow(Window, _Component):
    """≡ > Snake: the field, and the score, length and speed over it.  One at a

    time; the game pauses when the window loses the keyboard.
    """

    #: The document this class was generated from.
    __navml_source__ = "snake_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # snake_window.nml:21
        'escape': CloseWindow,    # snake_window.nml:22
        'f2': NewSnake,    # snake_window.nml:23
        'f3': PauseSnake,    # snake_window.nml:24
        'f4': SnakeScores,    # snake_window.nml:25
        'f5': SnakeSetup,    # snake_window.nml:26
    }

    #: Ids, annotated so the hand-written half completes them.
    info: StaticText    # snake_window.nml:39
    field: SnakeField    # snake_window.nml:48
    game_menu: SubMenu    # snake_window.nml:53
    clock: Timer    # snake_window.nml:63

    #: The commands this component handles.
    async def on_new_snake(self, event: _Any) -> bool:    # snake_window.nml:29
        """``NewSnake``."""
        self.new_game()
        return True

    async def on_pause_snake(self, event: _Any) -> bool:    # snake_window.nml:30
        """``PauseSnake``."""
        self.pause()
        return True

    async def on_snake_scores(self, event: _Any) -> bool:    # snake_window.nml:31
        """``SnakeScores``."""
        self.spawn(self.show_scores())
        return True

    async def on_snake_setup(self, event: _Any) -> bool:    # snake_window.nml:32
        """``SnakeSetup``."""
        self.spawn(self.setup())
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.info = StaticText(parent=self)    # snake_window.nml:38
        self.field = SnakeField(parent=self)    # snake_window.nml:47
        self.game_menu = SubMenu(parent=self)    # snake_window.nml:52
        _w1 = MenuItem(parent=self.game_menu)    # snake_window.nml:54
        _w2 = MenuItem(parent=self.game_menu)    # snake_window.nml:55
        _w3 = MenuItem(parent=self.game_menu)    # snake_window.nml:56
        _w4 = MenuItem(parent=self.game_menu)    # snake_window.nml:57
        _w5 = MenuLine(parent=self.game_menu)    # snake_window.nml:58
        _w6 = MenuItem(parent=self.game_menu)    # snake_window.nml:59
        self.clock = Timer(parent=self)    # snake_window.nml:62

        self.title = _bind(lambda _o: _tr('Snake'), yielding=True)    # snake_window.nml:14
        self.help_topic = 'plugin_snake/README.md'    # snake_window.nml:15
        self.zoomable = False    # snake_window.nml:16
        self.resizable = False    # snake_window.nml:17
        self.width = 66    # snake_window.nml:18
        self.height = 22    # snake_window.nml:19
        self.local_menu = _bind(lambda _o: self.game_menu)    # snake_window.nml:34
        self.first_focus = _bind(lambda _o: self.field)    # snake_window.nml:35

        self.info.wrap = False    # snake_window.nml:40
        self.info.height = 1    # snake_window.nml:41
        self.info.x = 2    # snake_window.nml:43
        self.info.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # snake_window.nml:44
        self.info.y = 1    # snake_window.nml:45

        self.field.x = 2    # snake_window.nml:49
        self.field.y = 2    # snake_window.nml:50

        self.game_menu.text = _bind(lambda _o: _tr('~G~ame'), yielding=True)    # snake_window.nml:52
        self.game_menu.after = 'File'    # snake_window.nml:52

        _w1.text = _bind(lambda _o: _tr('~N~ew'), yielding=True)    # snake_window.nml:54
        _w1.command = NewSnake    # snake_window.nml:54
        _w1.key = 'F2'    # snake_window.nml:54

        _w2.text = _bind(lambda _o: _tr('~P~ause'), yielding=True)    # snake_window.nml:55
        _w2.command = PauseSnake    # snake_window.nml:55
        _w2.key = 'F3'    # snake_window.nml:55

        _w3.text = _bind(lambda _o: _tr('~B~est scores'), yielding=True)    # snake_window.nml:56
        _w3.command = SnakeScores    # snake_window.nml:56
        _w3.key = 'F4'    # snake_window.nml:56

        _w4.text = _bind(lambda _o: _tr('~S~etup'), yielding=True)    # snake_window.nml:57
        _w4.command = SnakeSetup    # snake_window.nml:57
        _w4.key = 'F5'    # snake_window.nml:57

        _w6.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # snake_window.nml:59
        _w6.command = CloseWindow    # snake_window.nml:59

        self.clock.interval = 25    # snake_window.nml:64

        async def _on_timer(event):    # snake_window.nml:65
            self.tick()
            return True
        self.clock.on_timer = _on_timer

        self._navml_built(__class__)
