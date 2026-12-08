# navml: generated
"""The merged surface of ``navigator_plugin_reversi.reversi_window.reversi_window``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navigator_plugin_reversi.commands import NewReversi, ReversiRecordShow, ReversiSetup, ReversiUndo
from navigator_plugin_reversi.reversi_window.board import ReversiBoard
from navml.commands import CloseWindow
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

import asyncio
from types import SimpleNamespace
from typing import Any
from navkit.i18n import tr
from navigator.lib.utilities import scores
from navigator_plugin_reversi import ai
from navigator_plugin_reversi.game import DARK, LIGHT, Game
from navigator_plugin_reversi.reversi_window.board import square_name


class ReversiWindow(Window, _Component):
    info: StaticText
    board: ReversiBoard
    said: StaticText
    game_menu: SubMenu
    def __init__(self, computer: int | None = ..., strength: str = ..., game: Game | None = ..., **kwargs: Any) -> None: ...
    async def on_new_reversi(self, event: _Any) -> bool: ...
    async def on_reversi_undo(self, event: _Any) -> bool: ...
    async def on_reversi_record_show(self, event: _Any) -> bool: ...
    async def on_reversi_setup(self, event: _Any) -> bool: ...
    def new_game(self, computer: Any = ..., strength: str | None = ..., game: Game | None = ...) -> None: ...
    def _name(self, side: int) -> str: ...
    def _turn(self) -> None: ...
    def play_at(self, index: int) -> None: ...
    async def _computer_moves(self, generation: int) -> None: ...
    def undo(self) -> None: ...
    def _end(self) -> None: ...
    async def show_record(self) -> None: ...
    async def setup(self) -> None: ...
    generation: _Any
    thinking: _Any
    computer: _Any
    strength: _Any
    game: _Any
    _recorded: _Any
