"""A row of tabs, one a document, each with its own close mark -- a component in Python alone.

Not Turbo Vision's or DOS Navigator's, which had neither tabs nor more than a
file a window: what a project's editor window (the projects plugin's ``ProjectWindow``) shows above
its text.  :class:`~navml.widgets.dialog.tab_view.TabView` is a dialog's pages
and owns them; this owns nothing but its captions, and says what the mouse
asked for as events, for the window to act on:

* a left press on a tab makes it current (:class:`TabSelected`), and dragging
  it past half a neighbour swaps the two (:class:`TabMoved`), as long as the
  button is held;
* a click on a tab's close mark (``×``, ``x`` in ASCII) asks to close it
  (:class:`TabClosing`) -- asks, because the window may have a question first;
* a right click opens a menu of *Close*, *Close all* and *Close all but this*,
  which run :class:`CloseTab`, :class:`CloseAllTabs` and :class:`CloseOtherTabs`
  from the strip outward;
* the wheel, and a click on an arrow, scroll a row too long for its width.

A tab is `` name × ``; an unsaved one (:attr:`TabItem.marked`) puts the
editor's ``☼`` (``*`` in ASCII) before the name.  The row is painted in one
:meth:`~navkit.screen.Surface.draw_runs` call, so Hebrew or Arabic in a name
is laid out with the rest, and the whole row mirrors on a mirrored screen.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from navkit.bidi import display_width, fit_cells
from navkit.events import ContextMenuEvent, Event, MouseClickEvent
from navkit.i18n import tr
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget

from navml.widgets.menu.context_menu import ContextMenu, ContextMenuHost
from navml.widgets.tab_strip.commands import CloseAllTabs, CloseOtherTabs, CloseTab


@dataclass(frozen=True, slots=True)
class TabItem:
    """One tab: its caption, whether it is marked unsaved, and its tooltip."""

    caption: str
    marked: bool = False
    tooltip: str = ""


@dataclass(frozen=True, slots=True)
class TabSelected(Event):
    """A tab was clicked: it is to be the current one.  Reaches ``on_tab_selected``."""

    index: int = 0


@dataclass(frozen=True, slots=True)
class TabClosing(Event):
    """A tab's close mark was clicked.  Reaches ``on_tab_closing``."""

    index: int = 0


@dataclass(frozen=True, slots=True)
class TabMoved(Event):
    """A dragged tab moved from *old* to *new*.  Reaches ``on_tab_moved``."""

    old: int = 0
    new: int = 0


#: Cells a tab takes besides its caption: a blank before, then blank, mark, blank.
_PADDING = 4


class TabStrip(ContextMenuHost, Widget):
    """The tabs of a window's documents; the current one ``:selected``."""

    emits = (TabSelected, TabClosing, TabMoved)

    #: Opening the menu leaves the keyboard where it was: the text's.
    context_focus = False

    #: The tabs, left to right.  Replace the list to change it.
    items: tuple[TabItem, ...] = reactive(())

    #: The current tab's index, -1 with none.
    current: int = reactive(-1)

    #: The first tab in view, for a row too long for the width.
    first: int = reactive(0)

    #: A tab, ``:selected`` for the current one; its close mark, its unsaved
    #: mark, and the scrolling arrows.
    parts = ("tab", "close", "mark", "arrow")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        #: The tab held by the left button, and where in it the press was.
        self._held: int | None = None
        #: The tab the menu was opened over.
        self._menu_tab: int | None = None

    # -- glyphs -------------------------------------------------------------------

    def close_mark(self) -> str:
        """The close mark on a tab: ``×``, or ``x`` on an ASCII glyphs."""
        return "×" if self.glyphs > 1 else "x"

    def unsaved_mark(self) -> str:
        """The mark before an unsaved tab's caption: ``☼``, or ``*`` on an ASCII glyphs."""
        return "☼" if self.glyphs > 1 else "*"

    # -- geometry -----------------------------------------------------------------

    def _text(self, item: TabItem) -> str:
        """The caption as the tab shows it, with its unsaved mark."""
        return (self.unsaved_mark() + item.caption) if item.marked else item.caption

    def _size(self, item: TabItem) -> int:
        return display_width(self._text(item)) + _PADDING

    def scrolls(self) -> bool:
        """Whether the tabs are more than the strip holds."""
        return sum(self._size(item) for item in self.items) > self.width

    def _start(self) -> int:
        """:attr:`first`, but never so far on that the row would end short
        with tabs before it out of sight."""
        if not self.scrolls():
            return 0
        sizes = [self._size(item) for item in self.items]
        room, start = self.width - 2, len(sizes)
        while start > 0 and sum(sizes[start - 1:]) <= room:
            start -= 1
        return max(0, min(self.first, start))

    def tabs(self) -> list[tuple[int, int, str]]:
        """``(at, index, text)`` for every tab in view, left to right.

        Only whole tabs, after the first arrow while the row scrolls -- but a
        tab wider than all the room there is is shown cut rather than not at
        all.
        """
        scrolls = self.scrolls()
        at = 1 if scrolls else 0
        end = self.width - 1 if scrolls else self.width
        placed: list[tuple[int, int, str]] = []
        for index in range(self._start(), len(self.items)):
            item = self.items[index]
            size = self._size(item)
            if placed and at + size > end:
                break
            text = self._text(item)
            if at + size > end:
                text = fit_cells(text, max(0, end - at - _PADDING))
                size = display_width(text) + _PADDING
            placed.append((at, index, text))
            at += size
        return placed

    def can_scroll(self) -> tuple[bool, bool]:
        """Whether there are tabs out of sight before, and after."""
        placed = self.tabs()
        if not placed or not self.scrolls():
            return False, False
        return placed[0][1] > 0, placed[-1][1] < len(self.items) - 1

    def scroll(self, delta: int) -> None:
        """Move the row *delta* tabs along, as a click on an arrow does."""
        self.first = max(0, min(len(self.items) - 1, self._start() + delta))

    def reveal(self, index: int) -> None:
        """Scroll so tab *index* is in view."""
        if not 0 <= index < len(self.items) or not self.scrolls():
            return
        sizes = [self._size(item) for item in self.items]
        first = min(self._start(), index)
        while first < index and sum(sizes[first:index + 1]) > self.width - 2:
            first += 1
        if first != self.first:
            self.first = first

    def tab_at(self, x: int) -> int | None:
        """The tab under column *x*, or None."""
        for at, index, text in self.tabs():
            if at <= x < at + display_width(text) + _PADDING:
                return index
        return None

    def close_mark_at(self, x: int) -> int | None:
        """The tab whose close mark is under column *x*, or None."""
        for at, index, text in self.tabs():
            if x == at + display_width(text) + 2:
                return index
        return None

    def _on_arrow(self, x: int) -> int:
        """-1 over the arrow back, 1 over the one on, 0 elsewhere."""
        earlier, later = self.can_scroll()
        if x == 0 and earlier:
            return -1
        if x == self.width - 1 and later:
            return 1
        return 0

    def tooltip_at(self, x: int, y: int) -> str:
        arrow = self._on_arrow(x)
        if arrow:
            return tr("Earlier tabs") if arrow < 0 else tr("Later tabs")
        if self.close_mark_at(x) is not None:
            return tr("Close")
        index = self.tab_at(x)
        if index is not None:
            return self.items[index].tooltip or self.items[index].caption
        return super().tooltip_at(x, y)

    # -- painting -----------------------------------------------------------------

    def render(self, surface: Surface) -> None:
        if self.width <= 0 or self.height <= 0:
            return
        plain = self.style
        runs: list[tuple[str, Any]] = []
        used = 0
        earlier, later = self.can_scroll()
        if self.scrolls():
            runs.append(("◄" if earlier and self.glyphs > 1 else "<" if earlier else " ",
                         self.part_style("arrow")))
            used = 1
        for at, index, text in self.tabs():
            if at > used:
                runs.append((" " * (at - used), plain))
            item = self.items[index]
            selected = index == self.current
            tab = self.part_style("tab", selected=selected)
            runs.append((" ", tab))
            if item.marked:
                runs.append((text[:1], self.part_style("mark", selected=selected)))
                runs.append((text[1:], tab))
            else:
                runs.append((text, tab))
            runs.append((" ", tab))
            runs.append((self.close_mark(), self.part_style("close", selected=selected)))
            runs.append((" ", tab))
            used = at + display_width(text) + _PADDING
        end = self.width - 1 if self.scrolls() else self.width
        if end > used:
            runs.append((" " * (end - used), plain))
        if self.scrolls():
            runs.append(("►" if later and self.glyphs > 1 else ">" if later else " ",
                         self.part_style("arrow")))
        surface.draw_runs(0, 0, runs, self.width)

    # -- the mouse ----------------------------------------------------------------

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        if event.is_wheel:
            if self.scrolls():
                self.scroll(-1 if event.button in ("wheel_up", "wheel_left") else 1)
            return True
        if event.button != "left":
            return False
        if event.action == "press":
            arrow = self._on_arrow(event.x)
            if arrow:
                self.scroll(arrow)
                return True
            closing = self.close_mark_at(event.x)
            if closing is not None:
                await self.emit(TabClosing(closing))
                return True
            index = self.tab_at(event.x)
            if index is None:
                return False
            self._held = index
            app = self.application
            if app is not None:
                app.capture_mouse(self)
            if index != self.current:
                await self.emit(TabSelected(index))
            return True
        if event.action == "move" and self._held is not None:
            await self._drag_to(event.x)
            return True
        if event.action == "release":
            self._held = None
            return True
        return False

    async def _drag_to(self, x: int) -> None:
        """The held tab, dragged to column *x*: past half a neighbour, the two swap."""
        held = self._held
        if held is None:
            return
        for at, index, text in self.tabs():
            if index == held:
                continue
            middle = at + (display_width(text) + _PADDING) // 2
            if (index == held + 1 and x >= middle) or (index == held - 1 and x < middle):
                self._held = index
                await self.emit(TabMoved(held, index))
                return
        if self.scrolls() and (x <= 0 or x >= self.width - 1):
            self.scroll(-1 if x <= 0 else 1)

    # -- the menu -----------------------------------------------------------------

    def prepare_context(self, x: int, y: int) -> None:
        self._menu_tab = self.tab_at(x)

    def context_point(self) -> tuple[int, int]:
        for at, index, _text in self.tabs():
            if index == self.current:
                return at, 1
        return 0, 1

    async def on_context_menu(self, event: ContextMenuEvent) -> bool:
        if event.button != "right":
            return False
        self.prepare_context(event.x, event.y)
        if self._menu_tab is None:
            return False
        return await super().on_context_menu(event)

    def context_menu(self) -> ContextMenu | None:
        """*Close*, *Close all*, *Close all but this*, for the tab clicked
        (the current one, from the keyboard)."""
        index = self._menu_tab if self._menu_tab is not None else self.current
        self._menu_tab = None
        if not 0 <= index < len(self.items):
            return None
        menu = ContextMenu()
        menu.add_item(tr("~C~lose"), CloseTab(index))
        menu.add_item(tr("Close ~a~ll"), CloseAllTabs())
        other = menu.add_item(tr("Close all ~b~ut this"), CloseOtherTabs(index))
        if len(self.items) < 2:
            other.disabled = True
        return menu


__all__ = ["TabClosing", "TabItem", "TabMoved", "TabSelected", "TabStrip"]
