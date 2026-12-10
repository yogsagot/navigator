"""Directory sizes for Navigator: what takes the room under a directory, biggest first.

A plugin (``plugin.toml``'s entry is :class:`DirSizesPlugin`): Disk > *Directory
sizes* -- ``ncdu``'s view, which DOS Navigator never had -- measures the active
panel's directory on a thread (:mod:`.dirusage`) and lists it in a window
(:mod:`.usage_window`), sorted, gone into and out of, its entries erased through
the file manager.  Navigator's own until 2026-12-10; its menu item keeps its
place there (``add_menu_item(in_place=True)``), its commands and key table their
names.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_dirsizes.commands import OpenUsageWindow


def no_manager(app: Any, command: Any) -> str:
    """Why Disk > Directory sizes is greyed: no file manager to measure the directory of."""
    return "" if app.shell.active_manager is not None else tr("No file manager is open")


async def open_usage_window(app: Any, command: OpenUsageWindow) -> None:
    """Disk > Directory sizes: what takes the room under the active panel's
    directory -- on whatever drive it is -- in a window."""
    from navigator_plugin_dirsizes.usage_window import UsageWindow

    manager = app.shell.active_manager
    panel = manager.active_panel if manager is not None else None
    app.shell.desktop.open(UsageWindow(start=panel.location if panel is not None else None, manager=manager))


class DirSizesPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the command, the window's key table, the menu item."""

    def register(self) -> None:
        from navigator_plugin_dirsizes.usage_window import UsageWindow

        self.host.register_command(OpenUsageWindow, open_usage_window, refusal=no_manager)
        self.host.register_key_table(tr("Directory sizes window"), UsageWindow, "window")

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.commands import UnmountImage

        # Where it was when it was Navigator's: after Disk > Unmount image, before the Trash.
        item = self.host.add_menu_item(app.shell.menu.disk, tr("Directory ~s~izes"), OpenUsageWindow,
                                       after=UnmountImage, in_place=True)
        item.help_topic = f"{self.host.help_prefix}/README.md"
        item.tooltip = tr("What takes the room under the panel's directory, biggest first")
