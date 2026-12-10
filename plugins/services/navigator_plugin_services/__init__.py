"""Services for Navigator: Utilities > Plugins > Services.

A plugin (``plugin.toml``'s entry is :class:`ServicesPlugin`): the system's services in a window
(:mod:`.service_window`) -- started, stopped, enabled and disabled, their journal or log followed in the
viewer (F3), their unit file or settings edited (F4) -- through systemd, OpenRC, runit or SysVinit
(:mod:`.services` and its backends).  What a user may not do is offered *As root* through Navigator's root
helper, whose own copy of the backends' root half (``navigator.lib.system.rootservices``) runs it, so no
plugin code runs as root.  Options > Settings > *Services* picks the manager and the intervals.
Navigator's own until 2026-12-10; a departure, so its entry is under Utilities > *Plugins*.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_services.commands import OpenServiceWindow
from navigator_plugin_services.settings import ServicesData


def refusal(app: Any, command: Any) -> str:
    """Why Services is greyed: no service manager this plugin speaks."""
    from navigator_plugin_services import services

    return services.refusal_reason()


async def open_service_window(app: Any, command: Any) -> None:
    """Utilities > Plugins > Services: the system's services in a window."""
    from navigator_plugin_services.service_window import ServiceWindow

    app.shell.desktop.open(ServiceWindow())


class ServicesPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the window, its key tables, the settings and the menu item."""

    sections = (ServicesData,)

    def register(self) -> None:
        from navigator_plugin_services.service_list import ServiceList
        from navigator_plugin_services.service_window import ServiceWindow
        from navigator_plugin_services.settings_page import ServicesSettingsPage

        host = self.host
        host.register_command(OpenServiceWindow, open_service_window, refusal=refusal)
        host.register_key_table(tr("Services"), ServiceWindow, "service_window")
        host.register_key_table(tr("Services rows"), ServiceList, "service_list")
        host.register_settings_page("settings", ServicesSettingsPage, ServicesData.name)

    async def start(self, app: Any) -> None:
        item = self.host.add_menu_item(app.shell.menu.utilities, tr("~S~ervices"), OpenServiceWindow)
        item.help_topic = f"{self.host.help_prefix}/README.md"
        item.tooltip = tr("The system's services: start, stop, enable them, follow their log")
