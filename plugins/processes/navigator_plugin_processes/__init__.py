"""Processes for Navigator: Utilities > Plugins > Process list and System monitor.

A plugin (``plugin.toml``'s entry is :class:`ProcessesPlugin`): the running processes in a window
(:mod:`.process_window`, FAR's process panel: sorted, filtered, a tree, signals sent -- through Navigator's
root helper's ``kill`` when it must), and the system monitor beside it (:mod:`.monitor_window`: each
processor's load and clock, memory, swap, temperatures and fans), both read from ``/proc`` and ``/sys``
(:mod:`.processes`, :mod:`.monitor`).  Options > Settings > *Processes* says how often each reads again.
Navigator's own until 2026-12-10; a departure, so its entries are under Utilities > *Plugins*.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_processes.commands import OpenMonitorWindow, OpenProcessWindow
from navigator_plugin_processes.settings import ProcessesData


def refusal(app: Any, command: Any) -> str:
    """Why Process list or System monitor is greyed: no ``/proc`` to read them from."""
    if isinstance(command, OpenProcessWindow):
        from navigator_plugin_processes import processes

        return "" if processes.available() else tr("There is no /proc to read processes from")
    from navigator_plugin_processes import monitor

    return "" if monitor.available() else tr("There is no /proc/stat to read the processors from")


async def open_process_window(app: Any, command: Any) -> None:
    """Utilities > Plugins > Process list: a new window on the desktop."""
    from navigator_plugin_processes.process_window import ProcessWindow

    app.shell.desktop.open(ProcessWindow())


async def open_monitor_window(app: Any, command: Any) -> None:
    """Utilities > Plugins > System monitor: a new window on the desktop."""
    from navigator_plugin_processes.monitor_window import MonitorWindow

    app.shell.desktop.open(MonitorWindow())


class ProcessesPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the two windows, their key tables, the settings and the menu."""

    sections = (ProcessesData,)

    def register(self) -> None:
        from navigator_plugin_processes.monitor_window import MonitorWindow
        from navigator_plugin_processes.process_list import ProcessList
        from navigator_plugin_processes.process_window import ProcessWindow
        from navigator_plugin_processes.settings_page import ProcessesSettingsPage

        host = self.host
        host.register_command(OpenProcessWindow, open_process_window, refusal=refusal)
        host.register_command(OpenMonitorWindow, open_monitor_window, refusal=refusal)
        host.register_key_table(tr("Process list"), ProcessWindow, "process_window")
        host.register_key_table(tr("Process list rows"), ProcessList, "process_list")
        host.register_key_table(tr("System monitor"), MonitorWindow, "monitor_window")
        host.register_settings_page("settings", ProcessesSettingsPage, ProcessesData.name)

    async def start(self, app: Any) -> None:
        host = self.host
        topic = f"{host.help_prefix}/README.md"
        for caption, command, anchor, tip in (
                (tr("~P~rocess list"), OpenProcessWindow, "#process-list",
                 tr("The running processes: sort them, see one, send it a signal")),
                (tr("System mo~n~itor"), OpenMonitorWindow, "#system-monitor",
                 tr("Each processor's load, the memory and the temperature sensors, read live"))):
            item = host.add_menu_item(app.shell.menu.utilities, caption, command)
            item.help_topic, item.tooltip = topic + anchor, tip
