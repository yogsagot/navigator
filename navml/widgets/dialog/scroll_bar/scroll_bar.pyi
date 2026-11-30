# navml: generated
"""The merged surface of ``navml.widgets.dialog.scroll_bar.scroll_bar``."""

from typing import Any as _Any

from navml.component import Component as _Component

from dataclasses import dataclass
from navkit.events import Event, MouseClickEvent
from navkit.glyphs import DEFAULT_SCROLLBAR, SCROLLBARS, scrollbar
from navkit.screen import Surface
from navkit.stylesheet import StyleProperty
from navkit.widget import Widget
from navml.wheel import limit_of


class ScrollEvent(Event): ...


class ScrollBar(_Component):
    orientation: str
    value: int
    maximum: int
    page: int
    step: int
    _dragging: int | None
    emits: _Any
    chars: _Any
    parts: _Any
    tooltip_passes: _Any
    def __init__(self, **kwargs: _Any) -> None: ...
    @property
    def vertical(self) -> bool: ...
    @property
    def length(self) -> int: ...
    @property
    def track(self) -> int: ...
    @property
    def thumb(self) -> int: ...
    def value_at(self, cell: int) -> int: ...
    def _ask(self, value: int) -> int: ...
    async def scroll_to(self, value: int) -> bool: ...
    async def on_mouse_click(self, event: MouseClickEvent) -> bool: ...
    def part_at(self, x: int, y: int, anywhere: bool = ...) -> str | None: ...
    async def _step(self, part: str) -> None: ...
    async def _drag(self, event: MouseClickEvent) -> bool: ...
    def render(self, surface: Surface) -> None: ...
