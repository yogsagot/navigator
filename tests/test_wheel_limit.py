"""A burst of wheel events moves a short view no further than it shows, less
one row (navml.wheel): ghostty's mouse-scroll-multiplier repeats a notch."""

from __future__ import annotations

import asyncio

from navkit.events import MouseClickEvent
from navml import wheel
from navml.wheel import WheelLimit
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent

from tests.conftest import settle


def test_a_burst_is_kept_to_the_rows_shown_less_one():
    limit = WheelLimit()
    assert [limit.step(3, 4) for _ in range(4)] == [3, 0, 0, 0]
    assert limit.step(-3, 4) == -3  # turned back: a new burst
    assert WheelLimit().step(3, 1) == 1  # one row shown still moves


def test_a_wheel_spun_on_keeps_moving(monkeypatch):
    now = [100.0]
    monkeypatch.setattr(wheel.time, "monotonic", lambda: now[0])
    limit = WheelLimit()
    moved = 0
    for _ in range(20):
        moved += limit.step(3, 4)
        now[0] += 0.03
    assert moved >= 15


def test_a_short_list_under_a_repeated_notch():
    viewer = ListViewer()
    viewer.items = [str(n) for n in range(40)]
    viewer.width, viewer.height = 20, 4 + 2 * viewer.inset + viewer.header
    settle()
    assert viewer.rows == 4

    async def notches():
        for _ in range(3):
            await viewer.on_mouse_click(MouseClickEvent(1, 1, "wheel_down"))

    asyncio.run(notches())
    settle()
    assert viewer.cursor == 3


def test_the_scroll_bar_keeps_a_burst_to_its_page_less_one():
    bar = ScrollBar()
    bar.maximum, bar.page = 100, 3
    asked: list[int] = []

    async def emit(event):
        if isinstance(event, ScrollEvent):
            asked.append(event.value)
        return True

    bar.emit = emit  # type: ignore[method-assign]

    async def notches():
        for _ in range(3):
            await bar.on_mouse_click(MouseClickEvent(0, 1, "wheel_down"))

    asyncio.run(notches())
    assert asked == [2]
