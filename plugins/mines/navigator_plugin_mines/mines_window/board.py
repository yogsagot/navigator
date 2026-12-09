"""The minefield on the screen: two columns a cell in the game's own colours, a cursor for the keyboard, the
mouse's buttons; what the game says is written on the frame's bottom line."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from navkit import glyphs
from navkit.capabilities import GLYPHS_UNICODE
from navkit.events import KeyEvent, MouseClickEvent
from navkit.screen import Surface
from navkit.style import Style
from navkit.widget import Widget

from navigator_plugin_mines.game import FLAGGED, HIDDEN, QUESTIONED, Minefield

#: The game's own colours (a minefield looks the same in every theme), on VGA's sixteen.
COVER = Style(fg=7, bg=8)
OPEN = Style(fg=0, bg=7)
NUMBERS = {1: 9, 2: 2, 3: 12, 4: 1, 5: 4, 6: 3, 7: 0, 8: 8}
FLAG = Style(fg=12, bg=8, bold=True)
QUESTION = Style(fg=15, bg=8, bold=True)
MINE = Style(fg=0, bg=7)
EXPLODED = Style(fg=15, bg=4, bold=True)
WRONG = Style(fg=4, bg=7, bold=True)
SAY = Style(fg=15, bg=0, bold=True)

#: (Unicode, ASCII) of each picture, two columns wide.
SHAPES = {"cover": ("▒▒", "##"), "flag": (" ⚑", " F"), "question": (" ?", " ?"),
          "mine": (" ✱", " *"), "wrong": (" ✗", " x")}


class MinesBoard(Widget):
    """The field of :attr:`game`, framed.  ``on_change`` is called after each move that changed it."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.can_focus = True
        self.game: Minefield | None = None
        self.cursor = (0, 0)
        self.message = ""
        self.on_change: Any = None

    def fit(self) -> None:
        """Its size to the game's field and the frame round it."""
        if self.game is not None:
            self.width, self.height = self.game.width * 2 + 2, self.game.height + 2
            self.cursor = (self.game.height // 2, self.game.width // 2)

    def _shape(self, name: str) -> str:
        unicode, ascii_ = SHAPES[name]
        return unicode if self.glyphs >= GLYPHS_UNICODE else ascii_

    async def on_key(self, event: KeyEvent) -> bool:
        game = self.game
        if game is None or event.ctrl or event.alt:
            return False
        row, col = self.cursor
        moves = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
        if event.key in moves:
            d_row, d_col = moves[event.key]
            self.cursor = (max(0, min(game.height - 1, row + d_row)), max(0, min(game.width - 1, col + d_col)))
            self.invalidate()
            return True
        if event.key == "home":
            self.cursor = (row, 0)
        elif event.key == "end":
            self.cursor = (row, game.width - 1)
        elif event.key == "pageup":
            self.cursor = (0, col)
        elif event.key == "pagedown":
            self.cursor = (game.height - 1, col)
        elif event.key in ("space", "enter"):
            self._changed(game.reveal(row, col))
        elif event.key in ("f", "insert"):
            self._changed(game.mark(row, col))
        else:
            return False
        self.invalidate()
        return True

    def square_at(self, x: int, y: int) -> tuple[int, int] | None:
        """The square at *x*, *y* (the board's own cells), or None outside the field."""
        game = self.game
        row, col = y - 1, (x - 1) // 2
        if game is None or x < 1 or not (0 <= row < game.height and 0 <= col < game.width):
            return None
        return row, col

    async def on_context_menu(self, event: MouseClickEvent) -> bool:
        """A right press on a square flagged it (:meth:`on_mouse_click`): the window's right-click menu does not open
        over it as well.  Off the field, beside it, the menu is the window's as anywhere else."""
        return self.square_at(event.x, event.y) is not None

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        await super().on_mouse_click(event)
        game = self.game
        if game is None or event.action != "press" or event.is_wheel:
            return False
        square = self.square_at(event.x, event.y)
        if square is None:
            return False
        row, col = square
        self.focus()
        self.cursor = (row, col)
        if event.button == "left":
            self._changed(game.reveal(row, col))
        elif event.button == "right":
            self._changed(game.mark(row, col))
        elif event.button == "middle":
            self._changed(game.chord(row, col))
        self.invalidate()
        return True

    def _changed(self, changed: bool) -> None:
        if changed and self.on_change is not None:
            self.on_change()

    def _cell(self, row: int, col: int) -> tuple[str, Style]:
        game = self.game
        assert game is not None
        cell = (row, col)
        state = game.state[cell]
        if game.lost:
            if cell == game.exploded:
                return self._shape("mine"), EXPLODED
            if cell in game.mines and state != FLAGGED:
                return self._shape("mine"), MINE
            if state == FLAGGED and cell not in game.mines:
                return self._shape("wrong"), WRONG
        if state == HIDDEN:
            return self._shape("cover"), COVER
        if state == FLAGGED:
            return self._shape("flag"), FLAG
        if state == QUESTIONED:
            return self._shape("question"), QUESTION
        number = game.count(row, col)
        if not number:
            return "  ", OPEN
        return f" {number}", Style(fg=NUMBERS[number], bg=7, bold=number in (1, 3))

    def render(self, surface: Surface) -> None:
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=glyphs.charset("single", self.glyphs))
        game = self.game
        if game is None:
            return
        for row in range(game.height):
            for col in range(game.width):
                text, style = self._cell(row, col)
                if (row, col) == self.cursor and self.focused and not game.over:
                    style = replace(style, reverse=not style.reverse)
                surface.draw_text(1 + col * 2, 1 + row, text, style, 2)
        if self.message:
            text = f" {self.message} "[: self.width - 4]
            surface.draw_text(max(2, (self.width - len(text)) // 2), self.height - 1, text, SAY, self.width - 4)
