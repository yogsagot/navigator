"""``[plugin_services]`` in ``navigator.ini``: which service manager Services works, how often it reads, how much of
a journal F3 shows first.  Navigator's ``[services]`` until Services became this plugin (2026-12-10)."""

from __future__ import annotations

from typing import ClassVar, cast

from navigator.settings import SETTINGS, Section, Setting


class ServicesData(Section):
    """Utilities > Services.  Not DN's: a departure, asked for -- DOS had no service manager."""

    name = "plugin_services"
    title = "Services"

    #: :data:`.MANAGERS`, written out: settings are read before anything that could import the backends.
    MANAGERS: ClassVar[tuple[str, ...]] = ("auto", "systemd", "openrc", "runit", "sysvinit")

    manager: str = Setting("auto", choices=MANAGERS,
                           doc="The service manager Services works: auto (the one running), systemd, openrc, "
                               "runit or sysvinit")
    refresh: int = Setting(3, doc="Seconds between reads of the units while Services is open; 0 reads only on Ctrl+R")
    journal_lines: int = Setting(200, doc="How many of a unit's last journal lines F3 shows before following it")


def settings() -> ServicesData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_services``."""
    return cast(ServicesData, getattr(SETTINGS, ServicesData.name))
