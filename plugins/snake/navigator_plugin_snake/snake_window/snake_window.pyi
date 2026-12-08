# navml: generated
"""The merged surface of ``navigator_plugin_snake.snake_window.snake_window``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navigator_plugin_snake.commands import NewSnake, PauseSnake, SnakeScores, SnakeSetup
from navigator_plugin_snake.snake_window.field import SnakeField
from navml.commands import CloseWindow
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.timer import Timer
from navml.widgets.window import Window

import time
from typing import Any
from navkit.i18n import tr
from navkit.reactive import effect
from navml.widgets.dialog.dialog import Dialog
from navigator.lib.utilities import scores
from navigator_plugin_snake.game import Game


class SnakeWindow(Window, _Component):
    info: StaticText
    field: SnakeField
    game_menu: SubMenu
    clock: Timer
    def __init__(self, speed: int = ..., walls: bool = ..., game: Game | None = ..., **kwargs: Any) -> None: ...
    async def on_new_snake(self, event: _Any) -> bool: ...
    async def on_pause_snake(self, event: _Any) -> bool: ...
    async def on_snake_scores(self, event: _Any) -> bool: ...
    async def on_snake_setup(self, event: _Any) -> bool: ...
    def mounted(self) -> None: ...
    def _pause_when_left(self) -> None: ...
    def new_game(self, speed: int | None = ..., walls: bool | None = ..., game: Game | None = ...) -> None: ...
    def _show(self) -> None: ...
    def pause(self) -> None: ...
    def tick(self) -> None: ...
    async def _game_over(self) -> None: ...
    async def show_scores(self, highlight: int | None = ...) -> None: ...
    async def setup(self) -> None: ...
    _held: _Any
    _reported: _Any
    _last: _Any
    game: _Any
