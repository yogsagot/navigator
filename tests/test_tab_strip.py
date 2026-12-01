"""navml's ``TabStrip``: a row of document tabs, each with a close mark."""

from __future__ import annotations

import asyncio

from navkit.events import MouseClickEvent
from navkit.screen import ScreenBuffer
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected, TabStrip
from navml.widgets.tab_strip.commands import CloseAllTabs, CloseOtherTabs, CloseTab


def strip(width: int = 40) -> TabStrip:
    widget = TabStrip(x=0, y=0, width=width, height=1)
    widget.items = (TabItem("main.py"), TabItem("README.md", marked=True), TabItem("setup.cfg"))
    widget.current = 0
    return widget


def row(widget: TabStrip) -> str:
    buffer = ScreenBuffer(widget.width, 1)
    widget.render_tree(buffer)
    return "".join(buffer.get(x, 0)[0] or " " for x in range(widget.width))


def emitted(widget: TabStrip, event: MouseClickEvent) -> list:
    seen = []

    async def emit(e):
        seen.append(e)

    widget.emit = emit  # type: ignore[method-assign]
    asyncio.run(widget.on_mouse_click(event))
    return seen


def test_each_tab_shows_its_name_and_close_mark_and_an_unsaved_one_its_mark():
    assert row(strip()).startswith(" main.py ×  ☼README.md ×  setup.cfg × ")


def test_a_row_too_long_scrolls_with_arrows():
    widget = strip(25)
    assert widget.scrolls()
    assert widget.can_scroll() == (False, True)
    assert row(widget).endswith("►")
    widget.reveal(2)
    assert widget.tabs()[-1][1] == 2
    assert widget.can_scroll()[0]


def test_a_press_selects_and_one_on_the_mark_asks_to_close():
    widget = strip()
    (_, _, _), (at, index, text) = widget.tabs()[:2]
    assert emitted(widget, MouseClickEvent(at + 2, 0, "left", "press")) == [TabSelected(1)]
    mark = at + len(text) + 2
    assert widget.close_mark_at(mark) == 1
    assert emitted(widget, MouseClickEvent(mark, 0, "left", "press")) == [TabClosing(1)]


def test_dragging_past_half_a_neighbour_moves_the_tab():
    widget = strip()
    tabs = widget.tabs()
    emitted(widget, MouseClickEvent(1, 0, "left", "press"))
    at, _, text = tabs[1]
    assert emitted(widget, MouseClickEvent(at + 1, 0, "left", "move")) == []
    assert emitted(widget, MouseClickEvent(at + len(text), 0, "left", "move")) == [TabMoved(0, 1)]


def test_the_menu_closes_one_all_or_all_but_one():
    widget = strip()
    widget.prepare_context(widget.tabs()[1][0] + 1, 0)
    menu = widget.context_menu()
    commands = [item.command for item in menu.children if getattr(item, "command", None) is not None]
    assert commands == [CloseTab(1), CloseAllTabs(), CloseOtherTabs(1)]
