"""A rendered text, painted as F3's *Markup view* paints it: :class:`LayoutView`.

A :class:`~navigator.lib.viewer.layout.Layout` -- what
:func:`navigator.lib.viewer.markup.render` makes of Markdown, HTML, ANSI art or a
plugin's format -- in the viewer's colours: each cell's classes looked up under
``LayoutView::md`` (``::md.heading``, ``::md.link``...), a code block's tokens
under ``::token`` over their block's, a link the terminal's to open (OSC 8).
Scrolled by its keys and the wheel, or by whoever holds it (:attr:`top`,
:meth:`scroll_by`).  It reads nothing itself: the editor's split preview and
a plugin's window set :attr:`page`, and :attr:`problem` when there is none.
"""

from __future__ import annotations

from typing import Any

from navkit.events import KeyEvent, MouseClickEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget

from navigator.lib.viewer.markup import laid_row


class LayoutView(Widget):
    """A rendered text, scrolled and painted."""

    can_focus = True

    #: The rendered text (a ``Layout``), or None while there is none.  Not
    #: ``layout``, which is how a widget is given its size.
    page: Any = reactive(None)
    #: The first row and column shown.
    top: int = reactive(0)
    left: int = reactive(0)
    #: What is shown when there is no layout: why (a reason, translated), or "".
    problem: str = reactive("")

    parts = ("md", "token")

    # -- scrolling ---------------------------------------------------------------

    @property
    def total(self) -> int:
        """The number of rows the layout has, 0 without one."""
        layout = self.page
        return len(layout.rows) if layout is not None else 0

    def clamp(self, top: int) -> int:
        """*top* held so the last page is the last row's."""
        return max(0, min(top, max(0, self.total - self.height)))

    def scroll_by(self, rows: int) -> None:
        """The view scrolled by *rows*, kept within the layout."""
        self.top = self.clamp(self.top + rows)

    def show_offset(self, offset: int) -> None:
        """The first row the block holding byte *offset* of the source begins (``Layout.row_for``)."""
        layout = self.page
        if layout is not None and layout.rows:
            self.top = self.clamp(layout.row_for(offset))

    # -- keys and the mouse ----------------------------------------------------

    async def on_key(self, event: KeyEvent) -> bool:
        steps = {"up": -1, "down": 1, "pageup": -max(1, self.height - 1), "pagedown": max(1, self.height - 1)}
        for key, step in steps.items():
            if event.matches(key):
                self.scroll_by(step)
                return True
        if event.matches("home"):
            self.top = 0
            return True
        if event.matches("end"):
            self.top = self.clamp(self.total)
            return True
        return False

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        if event.is_wheel:
            if event.button in ("wheel_up", "wheel_down"):
                self.scroll_by(-3 if event.button == "wheel_up" else 3)
            return True
        if event.action == "press" and event.button == "left":
            self.focus()
            return True
        return False

    # -- painting ----------------------------------------------------------------

    def render(self, surface: Surface) -> None:
        base = self.style
        surface.fill(0, 0, self.width, self.height, " ", base)
        layout = self.page
        if layout is None:
            if self.problem:
                surface.draw_text(1, 0, self.problem, base, max(0, self.width - 1))
            return
        looks: dict[Any, Any] = {}
        width, left = self.width, self.left
        for y in range(self.height):
            index = self.top + y
            if index >= len(layout.rows):
                break
            cells, _columns = laid_row(layout.rows[index], width)
            for column in range(left, min(len(cells), left + width)):
                char, classes, link = cells[column]
                x = column - left
                look = looks.get((classes, link))
                if look is None:
                    look = looks[classes, link] = self.look(classes, link)
                if char == "":
                    if x == 0:
                        surface.set_cell(x, y, " ", look)
                    continue
                if x == width - 1 and column + 1 < len(cells) and cells[column + 1][0] == "":
                    surface.set_cell(x, y, " ", look)
                    continue
                surface.set_cell(x, y, char, look)

    def look(self, classes: tuple[str, ...], link: str | None) -> Any:
        """A cell's look: its classes' under ``::md``, a code token's colour
        over its block's, a link the terminal's to open (OSC 8)."""
        if "token" in classes:
            cut = classes.index("token")
            look = self.part_style("md", classes=classes[:cut])
            token = self.part_style("token", classes=classes[cut + 1:])
            if token.fg is not None:
                look = look.derive(fg=token.fg)
        elif classes:
            look = self.part_style("md", classes=classes)
        else:
            look = self.style
        return look.derive(link=link) if link else look


__all__ = ["LayoutView"]
