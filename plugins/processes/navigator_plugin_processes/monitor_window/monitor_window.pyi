# navml: generated
"""The merged surface of ``navigator_plugin_processes.monitor_window.monitor_window``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navigator.widgets.manager.commands import Rescan
from navigator_plugin_processes.monitor_meters import CpuMeters, MemoryMeters, SensorList
from navml.commands import CloseWindow
from navml.widgets.dialog.commands import SelectNext, SelectPrevious
from navml.widgets.dialog.group_box import GroupBox
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window
from navml.widgets.timer import Timer

from typing import Any
from navkit.reactive import computed
from navml.background import Background, Outcome
from navigator_plugin_processes import monitor
from navigator_plugin_processes.processes import processors
from navigator_plugin_processes.monitor_meters import cpu_layout, memory_width, sensor_rows
from navigator_plugin_processes.monitor_meters.monitor_meters import cpu_width, sensors_width
from navigator_plugin_processes.settings import settings


class MonitorWindow(Window, _Component):
    cpu_box: GroupBox
    cpu: CpuMeters
    memory_box: GroupBox
    memory: MemoryMeters
    sensor_box: GroupBox
    sensors: SensorList
    monitor_menu: SubMenu
    ticker: Timer
    def __init__(self, **kwargs: Any) -> None: ...
    async def on_rescan(self, event: _Any) -> bool: ...
    async def on_select_next(self, event: _Any) -> bool: ...
    async def on_select_previous(self, event: _Any) -> bool: ...
    def mounted(self) -> None: ...
    def refresh_ms(self) -> int: ...
    def natural_size(self, width: int, height: int) -> tuple[int, int]: ...
    def fit(self) -> None: ...
    heights: tuple[int, int, int]
    def reload(self) -> None: ...
    async def _tick(self) -> None: ...
    def _read(self, read: int, outcome: Outcome) -> None: ...
    def show(self, snapshot: monitor.Snapshot) -> None: ...
    def prepare_context(self, x: int, y: int) -> None: ...
    def context_point(self) -> tuple[int, int]: ...
    def _step(self, by: int) -> None: ...
    _monitor: _Any
    _shape: Any
    _fitted: tuple[int, int, int, int] | None
    _reads: _Any
    _reading: _Any
