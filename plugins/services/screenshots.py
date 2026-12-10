"""The services plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin loaded
(``scenes(tool)``): the Services window, on units written out.  Beside the package, so never in its wheel."""

from __future__ import annotations

from typing import Any


async def _services(app: Any, tool: Any) -> Any:
    from navigator_plugin_services import services
    from navigator_plugin_services.services.common import Unit
    from navigator_plugin_services.settings import settings
    from navigator_plugin_services.service_window import ServiceWindow

    units = [
        Unit("cron.service", "loaded", "active", "running", "enabled", "Regular background program processing"),
        Unit("cups.service", "loaded", "inactive", "dead", "disabled", "CUPS Scheduler"),
        Unit("nginx.service", "loaded", "active", "running", "enabled", "A high performance web server"),
        Unit("postgresql.service", "loaded", "failed", "failed", "enabled", "PostgreSQL RDBMS"),
        Unit("ssh.service", "loaded", "active", "running", "enabled", "OpenBSD Secure Shell server"),
        Unit("systemd-timesyncd.service", "loaded", "active", "running", "enabled", "Network Time Synchronization"),
        Unit("ufw.service", "loaded", "active", "exited", "enabled", "Uncomplicated firewall"),
    ]
    # The manager too, before the window asks which it is: the machine's otherwise.
    settings().manager = "systemd"
    settings().refresh = 0
    services.gather = lambda user=False, all_types=False: list(units)
    window = app.shell.desktop.open(ServiceWindow())
    window.take_keyboard()
    await tool._until(lambda: window.units.items)
    return tool._placed(app, window, 76, 16)


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("services", lambda app: _services(app, tool))]
