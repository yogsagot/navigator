# navml: generated
"""The merged surface of ``navigator_plugin_fifteen.fifteen_window.fifteen_window``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navigator_plugin_fifteen.commands import FifteenScores, FifteenSetup, NewFifteen
from navigator_plugin_fifteen.fifteen_window.tile_board import TileBoard
from navml.commands import CloseWindow
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.timer import Timer
from navml.widgets.window import Window

from typing import Any
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog
from navigator.lib.utilities import scores
from navigator_plugin_fifteen.fifteen_window.tile_board import TILE_HEIGHT, TILE_WIDTH
from navigator_plugin_fifteen.puzzle import Puzzle


class FifteenWindow(Window, _Component):
    info: StaticText
    board: TileBoard
    game_menu: SubMenu
    clock: Timer
    def __init__(self, size: int = ..., puzzle: Puzzle | None = ..., **kwargs: Any) -> None: ...
    async def on_new_fifteen(self, event: _Any) -> bool: ...
    async def on_fifteen_scores(self, event: _Any) -> bool: ...
    async def on_fifteen_setup(self, event: _Any) -> bool: ...
    @property
    def kind(self) -> str: ...
    def new_game(self, size: int | None = ..., puzzle: Puzzle | None = ...) -> None: ...
    def _show(self) -> None: ...
    def tick(self) -> None: ...
    def _moved(self) -> None: ...
    async def _won(self) -> None: ...
    async def show_scores(self, highlight: int | None = ...) -> None: ...
    async def setup(self) -> None: ...
    seconds: _Any
    _ending: _Any
    puzzle: _Any
