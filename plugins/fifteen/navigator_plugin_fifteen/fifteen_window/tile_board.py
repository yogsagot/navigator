"""The tiles: a box six columns by three rows each, the gap blank; the arrows and a click slide them."""

from __future__ import annotations

from typing import Any

from navkit import glyphs
from navkit.events import KeyEvent, MouseClickEvent
from navkit.screen import Surface
from navkit.widget import Widget

from navigator_plugin_fifteen.puzzle import Puzzle

#: One tile's size on the screen.
TILE_WIDTH, TILE_HEIGHT = 6, 3


class TileBoard(Widget):
    """The board of :attr:`puzzle`; ``on_move`` is called after each slide (the window counts and checks)."""

    #: ``tile`` a tile; ``home`` one already where it belongs.
    parts = ("tile", "home")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.can_focus = True
        self.puzzle: Puzzle | None = None
        self.on_move: Any = None

    async def on_key(self, event: KeyEvent) -> bool:
        if self.puzzle is None or event.ctrl or event.alt or event.key not in ("up", "down", "left", "right"):
            return False
        if self.puzzle.slide(event.key):
            self._moved()
        return True

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        await super().on_mouse_click(event)
        if self.puzzle is None or event.button != "left" or event.action != "press":
            return False
        self.focus()
        if self.puzzle.slide_from(event.y // TILE_HEIGHT, event.x // TILE_WIDTH):
            self._moved()
        return True

    def _moved(self) -> None:
        self.invalidate()
        if self.on_move is not None:
            self.on_move()

    def render(self, surface: Surface) -> None:
        puzzle = self.puzzle
        if puzzle is None:
            return
        charset = glyphs.charset("single", self.glyphs)
        tile_style, home_style = self.part_style("tile"), self.part_style("home")
        for row in range(puzzle.size):
            for col in range(puzzle.size):
                number = puzzle.at(row, col)
                if not number:
                    continue
                style = home_style if number == row * puzzle.size + col + 1 else tile_style
                x, y = col * TILE_WIDTH, row * TILE_HEIGHT
                surface.draw_box(x, y, TILE_WIDTH, TILE_HEIGHT, style, charset=charset)
                surface.draw_text(x + 1, y + 1, str(number).center(TILE_WIDTH - 2), style, TILE_WIDTH - 2)
