"""The Reversi board on the screen: green, a cell four columns by two rows, a disc a square of half blocks in its
middle, the moves open to the side to play marked small; the arrows and Enter, or a click, play."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from navkit.capabilities import GLYPHS_UNICODE
from navkit.events import KeyEvent, MouseClickEvent
from navkit.screen import Surface
from navkit.style import Style
from navkit.widget import Widget

from navigator_plugin_reversi.game import DARK, EMPTY, Game

CELL_WIDTH, CELL_HEIGHT = 4, 2
WIDTH, HEIGHT = 8 * CELL_WIDTH, 8 * CELL_HEIGHT

#: The game's own colours: a green table in every theme.
FELT = Style(fg=10, bg=2)
DISCS = {DARK: Style(fg=0, bg=2), 2: Style(fg=15, bg=2)}
CURSOR_BG = 10
LAST_BG = 3

#: (top, bottom) of each picture: (Unicode, ASCII).
SHAPES = {DARK: ((" ▄▄ ", " ▀▀ "), (" XX ", " XX ")),
          2: ((" ▄▄ ", " ▀▀ "), (" OO ", " OO ")),
          "move": (("  · ", "    "), ("  . ", "    ")),
          EMPTY: (("    ", "    "), ("    ", "    "))}


def square_name(index: int) -> str:
    """``a1`` (top left) to ``h8``."""
    row, col = divmod(index, 8)
    return f"{'abcdefgh'[col]}{row + 1}"


class ReversiBoard(Widget):
    """The board of :attr:`game`.  ``on_play(index)`` is asked to play a square chosen (the window knows whose
    turn it is, and whether a person may move)."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.can_focus = True
        self.game: Game | None = None
        self.cursor = 19
        self.show_moves = True
        self.on_play: Any = None
        self.width, self.height = WIDTH, HEIGHT

    async def on_key(self, event: KeyEvent) -> bool:
        if self.game is None or event.ctrl or event.alt:
            return False
        row, col = divmod(self.cursor, 8)
        steps = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
        if event.key in steps:
            d_row, d_col = steps[event.key]
            self.cursor = (row + d_row) % 8 * 8 + (col + d_col) % 8
        elif event.key in ("enter", "space"):
            if self.on_play is not None:
                self.on_play(self.cursor)
        else:
            return False
        self.invalidate()
        return True

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        await super().on_mouse_click(event)
        if self.game is None or event.action != "press" or event.button != "left":
            return False
        row, col = event.y // CELL_HEIGHT, event.x // CELL_WIDTH
        if not (0 <= row < 8 and 0 <= col < 8):
            return False
        self.focus()
        self.cursor = row * 8 + col
        self.invalidate()
        if self.on_play is not None:
            self.on_play(self.cursor)
        return True

    def render(self, surface: Surface) -> None:
        game = self.game
        unicode = self.glyphs >= GLYPHS_UNICODE
        legal = game.legal if game is not None and self.show_moves else {}
        for index in range(64):
            row, col = divmod(index, 8)
            disc = game.board[index] if game is not None else EMPTY
            if disc != EMPTY:
                shape, style = SHAPES[disc][0 if unicode else 1], DISCS[disc]
            elif index in legal:
                shape, style = SHAPES["move"][0 if unicode else 1], FELT
            else:
                shape, style = SHAPES[EMPTY][0], FELT
            if index == self.cursor and self.focused:
                style = replace(style, bg=CURSOR_BG)
            elif game is not None and index == game.last:
                style = replace(style, bg=LAST_BG)
            for line, text in enumerate(shape):
                surface.draw_text(col * CELL_WIDTH, row * CELL_HEIGHT + line, text, style, CELL_WIDTH)
