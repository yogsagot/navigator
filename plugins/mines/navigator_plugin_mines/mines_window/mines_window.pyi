# navml: generated
"""The merged surface of ``navigator_plugin_mines.mines_window.mines_window``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navigator_plugin_mines.commands import MinesScores, MinesSetup, NewMines
from navigator_plugin_mines.mines_window.board import MinesBoard
from navml.commands import CloseWindow
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.timer import Timer
from navml.widgets.window import Window

from typing import Any
from navkit.i18n import tr, tr_n
from navigator.lib.utilities import scores
from navigator_plugin_mines.game import PRESETS, Minefield, Size


class MinesWindow(Window, _Component):
    info: StaticText
    board: MinesBoard
    game_menu: SubMenu
    clock: Timer
    def __init__(self, size: Size | None = ..., questions: bool = ..., game: Minefield | None = ..., **kwargs: Any) -> None: ...
    async def on_new_mines(self, event: _Any) -> bool: ...
    async def on_mines_scores(self, event: _Any) -> bool: ...
    async def on_mines_setup(self, event: _Any) -> bool: ...
    def new_game(self, size: Size | None = ..., game: Minefield | None = ...) -> None: ...
    def _show(self) -> None: ...
    def tick(self) -> None: ...
    def _changed(self) -> None: ...
    async def _won(self) -> None: ...
    async def show_scores(self, highlight: int | None = ...) -> None: ...
    async def setup(self) -> None: ...
    seconds: _Any
    questions: _Any
    _reported: _Any
    game: _Any
