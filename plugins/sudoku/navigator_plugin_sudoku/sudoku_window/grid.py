"""The Sudoku grid on the screen: three columns a cell, lines between the boxes, the game's own colours.  The
arrows move the cursor, a digit enters it (or notes it, in pencil mode or with Alt), Del clears; a click picks
a cell."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from navkit import glyphs
from navkit.capabilities import GLYPHS_UNICODE
from navkit.events import KeyEvent, MouseClickEvent
from navkit.screen import Surface
from navkit.style import Style
from navkit.widget import Widget

from navigator_plugin_sudoku.game import Game

#: The grid's size: nine cells of three columns and four lines across; nine rows and four lines down.
WIDTH, HEIGHT = 31, 13

#: The game's own colours, the same in every theme (VGA's sixteen).
PAPER = Style(fg=0, bg=7)
LINES = Style(fg=8, bg=7)
GIVEN = Style(fg=0, bg=7, bold=True)
ENTRY = Style(fg=1, bg=7)
NOTE = Style(fg=8, bg=7)
CONFLICT = Style(fg=4, bg=7, bold=True)
SAME = Style(fg=0, bg=3)
WRONG = Style(fg=15, bg=4, bold=True)


#: Pencil notes in small digits, so ``²⁷`` never reads as an entered 27; plain digits (told apart by their
#: colour alone) where the terminal draws ASCII only.
SMALL = str.maketrans("123456789", "\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")


def cell_x(col: int) -> int:
    return 1 + col * 3 + col // 3


def cell_y(row: int) -> int:
    return 1 + row + row // 3


class SudokuGrid(Widget):
    """The grid of :attr:`game`.  ``on_change(index)`` is called after each move that changed a cell."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.can_focus = True
        self.game: Game | None = None
        self.cursor = 40
        self.pencil = False
        #: Cells *Check* found wrong, shown until the next move.
        self.marked: set[int] = set()
        self.on_change: Any = None
        self.on_move: Any = None
        self.width, self.height = WIDTH, HEIGHT

    def _changed(self, changed: bool) -> None:
        if changed:
            self.marked = set()
            if self.on_change is not None:
                self.on_change(self.cursor)

    def _moved(self) -> None:
        self.invalidate()
        if self.on_move is not None:
            self.on_move(self.cursor)

    async def on_key(self, event: KeyEvent) -> bool:
        game = self.game
        if game is None or event.ctrl:
            return False
        row, col = divmod(self.cursor, 9)
        moves = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
        key = event.key
        if key in moves and not event.alt:
            d_row, d_col = moves[key]
            self.cursor = (row + d_row) % 9 * 9 + (col + d_col) % 9
            self._moved()
            return True
        if len(key) == 1 and key in "123456789":
            digit = int(key)
            if self.pencil or event.alt:
                self._changed(game.toggle_note(self.cursor, digit))
            elif not event.alt:
                self._changed(game.enter(self.cursor, digit))
        elif key in ("delete", "backspace", "0") and not event.alt:
            self._changed(game.clear(self.cursor))
        else:
            return False
        self.invalidate()
        return True

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        await super().on_mouse_click(event)
        if self.game is None or event.action != "press" or event.button != "left":
            return False
        col = next((c for c in range(9) if cell_x(c) <= event.x < cell_x(c) + 3), None)
        row = next((r for r in range(9) if cell_y(r) == event.y), None)
        if col is None or row is None:
            return False
        self.focus()
        self.cursor = row * 9 + col
        self._moved()
        return True

    def _lines(self) -> list[str]:
        box = glyphs.charset("single", self.glyphs)  # ┌┐└┘─│
        tee = glyphs.joins("single", self.glyphs)  # ├┤┬┴┼
        across = box[4] * 9

        def rule(left: str, middle: str, right: str) -> str:
            return left + middle.join([across] * 3) + right

        return [rule(box[0], tee[2], box[1]), rule(tee[0], tee[4], tee[1]), rule(box[2], tee[3], box[3])]

    def render(self, surface: Surface) -> None:
        top, middle, bottom = self._lines()
        upright = glyphs.charset("single", self.glyphs)[5]
        for y in range(HEIGHT):
            if y in (0, 4, 8, 12):
                surface.draw_text(0, y, top if y == 0 else bottom if y == 12 else middle, LINES, WIDTH)
            else:
                for x in (0, 10, 20, 30):
                    surface.draw_text(x, y, upright, LINES, 1)
        game = self.game
        if game is None:
            for row in range(9):
                for col in range(9):
                    surface.draw_text(cell_x(col), cell_y(row), "   ", PAPER, 3)
            return
        conflicts = game.conflicts
        here = game.values[self.cursor]
        for index in range(81):
            row, col = divmod(index, 9)
            value = game.values[index]
            if value:
                text = f" {value} "
                style = GIVEN if game.given(index) else ENTRY
                if index in self.marked:
                    style = WRONG
                elif index in conflicts:
                    style = CONFLICT
                elif here and value == here:
                    style = replace(style, bg=SAME.bg)
            elif game.notes[index]:
                noted = "".join(str(d) for d in range(1, 10) if game.notes[index] >> d & 1)
                text = noted if len(noted) <= 3 else noted[:2] + "+"
                if self.glyphs >= GLYPHS_UNICODE:
                    text = text.translate(SMALL)
                text, style = text.center(3), NOTE
            else:
                text, style = "   ", PAPER
            if index == self.cursor and self.focused:
                style = replace(style, reverse=not style.reverse)
            surface.draw_text(cell_x(col), cell_y(row), text, style, 3)
