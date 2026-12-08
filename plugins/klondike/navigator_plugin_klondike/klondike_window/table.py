"""The card table: the stock, the waste (fanned when three are drawn) and the four foundations along the top, the
seven columns under them -- a card a row, the face-down cards of a column folded into one.  Picking up and putting
down: a click (or Enter on the cursor's card) picks a card and those on it; the next one puts them on a pile.  A
double click sends a card up to its foundation; Space draws."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from navkit.capabilities import GLYPHS_UNICODE
from navkit.events import DoubleClickEvent, KeyEvent, MouseClickEvent
from navkit.screen import Surface
from navkit.style import Style
from navkit.widget import Widget

from navigator_plugin_klondike.game import ASCII_SUITS, SUITS, STOCK, WASTE, Game, Where, column, foundation, rank_text, red

#: A slot is five columns; piles are eight apart.
CARD, STEP = 5, 8
WIDTH, HEIGHT = 7 * STEP - 3, 16
FOUNDATION_X = 3 * STEP
TABLEAU_Y = 2

#: The game's own colours: a green table in every theme.
FELT = Style(fg=10, bg=2)
FACE = {False: Style(fg=0, bg=15), True: Style(fg=4, bg=15)}
BACK = Style(fg=9, bg=1)
HELD_BG = 14

#: The piles in the order Left and Right go through them.
ORDER = [STOCK, WASTE] + [foundation(i) for i in range(4)] + [column(i) for i in range(7)]


class KlondikeTable(Widget):
    """The table of :attr:`game`.  ``on_change`` is called after each move."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.can_focus = True
        self.game: Game | None = None
        #: The pile picked up from and how many cards, or None.
        self.held: tuple[Where, int] | None = None
        #: The keyboard's pile, and in a column how many cards from the top it is on.
        self.cursor: Where = column(0)
        self.depth = 1
        self.on_change: Any = None
        self.width, self.height = WIDTH, HEIGHT

    # -- what to show ----------------------------------------------------------------------------

    def _suit(self, suit: int) -> str:
        return SUITS[suit] if self.glyphs >= GLYPHS_UNICODE else ASCII_SUITS[suit]

    def _card(self, card: tuple[int, int]) -> tuple[str, Style]:
        return f" {rank_text(card[0]):>2}{self._suit(card[1])} ", FACE[red(card)]

    def _back(self, count: int = 0) -> str:
        shade = "▒" if self.glyphs >= GLYPHS_UNICODE else "#"
        return (shade + str(count).center(CARD - 2, shade) + shade) if count > 1 else shade * CARD

    def _face_up(self, index: int) -> list[tuple[int, int]]:
        return [card[:2] for card in self.game.state.tableau[index] if card[2]] if self.game else []

    # -- the keys and the mouse ------------------------------------------------------------------

    def _changed(self, changed: bool) -> None:
        if changed and self.on_change is not None:
            self.on_change()

    def choose(self, where: Where, count: int = 1) -> None:
        """A click on *where*'s card *count* from the top: pick up, put down, or draw."""
        game = self.game
        if game is None:
            return
        if self.held is None:
            if where == STOCK:
                self._changed(game.draw())
            elif game.run(where, count) is not None:  # a foundation's top card may come back down too
                self.held = (where, count)
        elif self.held[0] == where:
            self.held = None
        else:
            source, held = self.held
            if game.move(source, held, where):
                self.held = None
                self._changed(True)
            elif where != STOCK and game.run(where, count) is not None:
                self.held = (where, count)
            else:
                self.held = None
        self.invalidate()

    def send_up(self, where: Where) -> None:
        """A double click: *where*'s top card to its foundation."""
        if self.game is not None and self.game.to_foundation(where):
            self.held = None
            self._changed(True)
        self.invalidate()

    async def on_key(self, event: KeyEvent) -> bool:
        game = self.game
        if game is None or event.ctrl or event.alt:
            return False
        key = event.key
        if key in ("left", "right"):
            at = ORDER.index(self.cursor) + (1 if key == "right" else -1)
            self.cursor, self.depth = ORDER[at % len(ORDER)], 1
        elif key in ("up", "down") and self.cursor.kind == "tableau":
            up = len(self._face_up(self.cursor.index))
            self.depth = max(1, min(up, self.depth + (1 if key == "up" else -1))) if up else 1
        elif key in ("up", "down"):
            # From the top row down to the column under it, and back.
            x = self._x(self.cursor)
            if key == "down":
                self.cursor, self.depth = column(min(6, x // STEP)), 1
        elif len(key) == 1 and key in "1234567":
            self.cursor, self.depth = column(int(key) - 1), 1
        elif key == "enter":
            self.choose(self.cursor, self.depth if self.cursor.kind == "tableau" else 1)
            self.depth = 1 if self.held is None else self.depth
        elif key == "space":
            self.held = None
            self._changed(game.draw())
        elif key in ("f", "insert"):
            self.send_up(self.cursor)
        elif key == "escape" and self.held is not None:
            self.held = None
        else:
            return False
        self.invalidate()
        return True

    def _at(self, x: int, y: int) -> tuple[Where, int] | None:
        """The pile and card count from the top under a point, or None."""
        if self.game is None:
            return None
        if y == 0:
            if x < STEP:
                return STOCK, 1
            if x < FOUNDATION_X:
                return WASTE, 1
            index = (x - FOUNDATION_X) // STEP
            return (foundation(index), 1) if 0 <= index < 4 else None
        if y < TABLEAU_Y:
            return None
        index = x // STEP
        if not 0 <= index < 7 or x % STEP >= CARD:
            return None
        pile = self.game.state.tableau[index]
        up = len(self._face_up(index))
        folded = 1 if len(pile) > up else 0
        row = y - TABLEAU_Y - folded
        if not pile:
            return column(index), 1
        if row < 0 or up == 0:
            return None
        return column(index), max(1, up - min(row, up - 1))

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        await super().on_mouse_click(event)
        if event.action != "press" or event.button != "left":
            return False
        found = self._at(event.x, event.y)
        if found is None:
            return False
        self.focus()
        self.cursor, self.depth = found
        self.choose(*found)
        return True

    async def on_double_click(self, event: DoubleClickEvent) -> bool:
        if event.button != "left":
            return False
        found = self._at(event.x, event.y)
        if found is None:
            return False
        self.held = None
        self.send_up(found[0])
        return True

    # -- painting --------------------------------------------------------------------------------

    def _x(self, where: Where) -> int:
        if where.kind == "stock":
            return 0
        if where.kind == "waste":
            return STEP
        if where.kind == "foundation":
            return FOUNDATION_X + where.index * STEP
        return where.index * STEP

    def _mark(self, style: Style, where: Where, from_top: int) -> Style:
        """*style* for a card *from_top* down from *where*'s top: held, or under the cursor."""
        if self.held is not None and self.held[0] == where and from_top <= self.held[1]:
            style = replace(style, bg=HELD_BG)
        if self.focused and self.cursor == where and from_top == (self.depth if where.kind == "tableau" else 1):
            style = replace(style, reverse=not style.reverse)
        return style

    def render(self, surface: Surface) -> None:
        for y in range(self.height):
            surface.draw_text(0, y, " " * self.width, FELT, self.width)
        game = self.game
        if game is None:
            return
        state = game.state
        # The stock.
        stock = self._back(len(state.stock)) if state.stock else "[ ↺ ]" if self.glyphs >= GLYPHS_UNICODE else "[ O ]"
        surface.draw_text(0, 0, stock, self._mark(BACK if state.stock else FELT, STOCK, 1), CARD)
        # The waste: its top card, and with three drawn the two under it peeking out on its left.
        shown = state.waste[-game.draw_count:] if game.draw_count == 3 else state.waste[-1:]
        x = STEP
        if not shown:
            surface.draw_text(x, 0, "[   ]", self._mark(FELT, WASTE, 1), CARD)
        for number, card in enumerate(shown):
            text, style = self._card(card)
            last = number == len(shown) - 1
            if last:
                surface.draw_text(x, 0, text, self._mark(style, WASTE, 1), CARD)
            else:
                surface.draw_text(x, 0, text[:4], style, 4)
                x += 4
        for index, pile in enumerate(state.foundations):
            where = foundation(index)
            if pile:
                text, style = self._card(pile[-1])
            else:
                text, style = "[ A ]", FELT
            surface.draw_text(self._x(where), 0, text, self._mark(style, where, 1), CARD)
        for index, pile in enumerate(state.tableau):
            where, x, y = column(index), index * STEP, TABLEAU_Y
            if not pile:
                surface.draw_text(x, y, "[ K ]", self._mark(FELT, where, 1), CARD)
                continue
            down = sum(1 for card in pile if not card[2])
            if down:
                surface.draw_text(x, y, self._back(down), BACK, CARD)
                y += 1
            up = [card[:2] for card in pile if card[2]]
            for number, card in enumerate(up):
                text, style = self._card(card)
                surface.draw_text(x, y + number, text, self._mark(style, where, len(up) - number), CARD)
