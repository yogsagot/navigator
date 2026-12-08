"""The field: the snake, its food, and the wall round them -- two columns a cell, on black, as the built-in
game's glass is drawn; what the game is waiting for is said on the frame's bottom line, hiding nothing."""

from __future__ import annotations

from typing import Any

from navkit import glyphs
from navkit.events import KeyEvent
from navkit.i18n import tr
from navkit.screen import Surface
from navkit.style import Style
from navkit.widget import Widget

from navigator_plugin_snake.game import HEIGHT, WIDTH, Game

BLOCK = "██"
#: The game's own colours, as the built-in game's figures have theirs: a field is black in every theme.
EMPTY = Style(fg=0, bg=0)
BODY = Style(fg=2, bg=0)
HEAD = Style(fg=10, bg=0)
FOOD = Style(fg=9, bg=0)
SAY = Style(fg=15, bg=0, bold=True)


class SnakeField(Widget):
    """The field of :attr:`game`, framed: ``WIDTH`` cells by ``HEIGHT``; the arrows turn the snake, Space
    pauses."""

    #: The frame: ``wall`` when running into it ends the game, ``wrap`` when the snake comes out the far side.
    parts = ("wall", "wrap")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.can_focus = True
        self.game: Game | None = None
        self.width, self.height = WIDTH * 2 + 2, HEIGHT + 2

    async def on_key(self, event: KeyEvent) -> bool:
        game = self.game
        if game is None or event.ctrl or event.alt:
            return False
        if event.key in ("up", "down", "left", "right"):
            game.turn(event.key)
        elif event.key == "space":
            game.toggle_pause()
        else:
            return False
        self.invalidate()
        return True

    def render(self, surface: Surface) -> None:
        game = self.game
        frame = self.part_style("wall" if game is None or game.walls else "wrap")
        surface.draw_box(0, 0, self.width, self.height, frame,
                         charset=glyphs.charset("single" if game is None or game.walls else "double", self.glyphs))
        if game is None:
            return
        snake = list(game.snake)
        body = set(snake[1:])
        for row in range(game.height):
            for col in range(game.width):
                cell = (row, col)
                if cell == snake[0]:
                    style = HEAD
                elif cell in body:
                    style = BODY
                elif cell == game.food:
                    style = FOOD
                else:
                    surface.draw_text(1 + col * 2, 1 + row, "  ", EMPTY, 2)
                    continue
                surface.draw_text(1 + col * 2, 1 + row, BLOCK, style, 2)
        said = self.message()
        if said:
            text = f" {said} "[: self.width - 4]
            surface.draw_text(max(2, (self.width - len(text)) // 2), self.height - 1, text, SAY, self.width - 4)

    def message(self) -> str:
        game = self.game
        if game is None:
            return ""
        if game.won:
            return tr("The field is full: you win!  F2 plays again")
        if game.over:
            return tr("Game over.  F2 plays again")
        if not game.started:
            return tr("An arrow key starts")
        if game.paused:
            return tr("Paused: Space or an arrow goes on")
        return ""
