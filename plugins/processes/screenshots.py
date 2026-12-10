"""The processes plugin's Help pictures, painted by Navigator's ``tools/screenshot.py`` with the plugin loaded
(``scenes(tool)``): the Process list and the System monitor, on rows written out.  Beside the package, so never in
its wheel."""

from __future__ import annotations

from typing import Any


async def _process_list(app: Any, tool: Any) -> Any:
    from navigator_plugin_processes import processes
    from navigator_plugin_processes.processes import Process
    from navigator_plugin_processes.settings import settings
    from navigator_plugin_processes.process_window import ProcessWindow

    mib = 1 << 20
    rows = [
        Process(1, 0, 0, "root", "S", 1, 12 * mib, 0, 0, 1, "systemd", "/sbin/init", cpu=0.0),
        Process(412, 1, 0, "root", "S", 1, 6 * mib, 0, 0, 2, "cron", "/usr/sbin/cron -f", cpu=0.0),
        Process(655, 1, 0, "root", "S", 3, 9 * mib, 0, 0, 3, "sshd", "sshd: /usr/sbin/sshd -D", cpu=0.0),
        Process(1204, 1, 1000, "user", "S", 1, 8 * mib, 0, 0, 4, "bash", "-bash", cpu=0.0),
        Process(1377, 1204, 1000, "user", "R", 4, 64 * mib, 0, 0, 5, "nav", "python -m navigator", cpu=3.1),
        Process(1502, 1204, 1000, "user", "S", 12, 310 * mib, 0, 0, 6, "make", "make -j4 test", cpu=41.5),
        Process(1519, 1502, 1000, "user", "R", 1, 122 * mib, 0, 0, 7, "pytest", "python -m pytest -q", cpu=97.8),
        Process(1620, 1, 33, "www-data", "S", 8, 48 * mib, 0, 0, 8, "nginx", "nginx: worker process", cpu=0.4),
    ]
    # Read once, by what the scene fakes: no timer.
    settings().refresh = 0
    processes.Sampler.__call__ = lambda self: list(rows)
    window = app.shell.desktop.open(ProcessWindow())
    # Whose they are: the rows of user 1000 are *yours*.
    window.uid = window.processes.uid = 1000
    window.take_keyboard()
    await tool._until(lambda: window.processes.items)
    window.reload()
    await tool.asyncio.sleep(0.1)
    return tool._placed(app, window, 76, 16)


async def _system_monitor(app: Any, tool: Any) -> Any:
    from navigator_plugin_processes import monitor
    from navigator_plugin_processes.settings import settings
    from navigator_plugin_processes.monitor import Chip, Cpu, Memory, Snapshot, Temperature
    from navigator_plugin_processes.monitor_window import MonitorWindow, monitor_window

    gib = 1 << 30
    shown = Snapshot(
        Cpu(-1, 37.0),
        (Cpu(0, 62.0, 3400.0), Cpu(1, 18.0, 2200.0), Cpu(2, 55.0, 3400.0), Cpu(3, 13.0, 1800.0)),
        Memory(16 * gib, 9 * gib, 4 * gib, 4 * gib, 3 * gib, 11 * gib, 12 * gib),
        (Chip("k10temp", "", (Temperature("Tctl", 48.0), Temperature("Tccd1", 52.0, 70.0, 90.0))),),
    )
    settings().monitor_refresh = 0
    monitor.Monitor.__call__ = lambda self: shown
    monitor_window.processors = lambda: 4
    window = app.shell.desktop.open(MonitorWindow())
    window.take_keyboard()
    await tool._until(lambda: window._shape is not None and not app.busy)
    await tool.asyncio.sleep(0.1)
    return window


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("process-list", lambda app: _process_list(app, tool)),
            tool.Scene("system-monitor", lambda app: _system_monitor(app, tool), size=(80, 34))]
