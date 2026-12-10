"""``[plugin_processes]`` in ``navigator.ini``: how often the Process list and the System monitor read again.
Navigator's ``[processes] refresh`` and ``[monitor] refresh`` until both became this plugin (2026-12-10)."""

from __future__ import annotations

from typing import cast

from navigator.settings import SETTINGS, Section, Setting


class ProcessesData(Section):
    """Utilities > Process list and System monitor.  Not DN's: a departure, asked for -- DOS ran one program at
    a time, on one processor, and DN had nothing to list or measure."""

    name = "plugin_processes"
    title = "Processes"

    refresh: int = Setting(2, doc="Seconds between reads of the process list while it is open; 0 reads only on Ctrl+R")
    monitor_refresh: int = Setting(
        1, doc="Seconds between reads of the system monitor while it is open; 0 reads only on Ctrl+R")


def settings() -> ProcessesData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_processes``."""
    return cast(ProcessesData, getattr(SETTINGS, ProcessesData.name))
