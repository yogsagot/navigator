"""Tags for Navigator: freedesktop.org file tags in the panels.

A plugin (``plugin.toml``'s entry is :class:`TagsPlugin`) for the tags KDE's
Dolphin and Baloo keep in a file's ``user.xdg.tags`` attribute
(:mod:`.xdgtags`): a tagged name has a mark after it, a *Tags* column and
an order *by tags* can be chosen (:mod:`.panel`), *Tag...* changes the
selection's tags and *Find by tag...* lists the files under a directory
that hold one (:mod:`.actions`).  Tags are written as attributes are, through
the ``file.attributes`` hook, and File > Undo takes a change back.  Files on
the disk only.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_tags import actions, panel
from navigator_plugin_tags.commands import FindByTag, TagFiles


def refusal(app: Any, command: Any) -> str:
    """Why the commands are greyed: the active panel is not on the disk."""
    manager = getattr(app.shell, "active_manager", None)
    active = getattr(manager, "active_panel", None)
    location = getattr(active, "location", None)
    if location is None or not location.is_local:
        return tr("Tags are kept on files on this computer's disk only")
    if isinstance(command, TagFiles) and not actions.selected_paths(manager):
        return tr("No file is selected")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


def add_to_panel_menu(host: Any, menu: Any) -> None:
    """A panel's right-click menu: *Tag...* on files on the disk."""
    entry = host.selected
    location = getattr(host, "location", None)
    if entry is None or entry.name == ".." or location is None or not location.is_local:
        return
    menu.add_line()
    menu.add_item(tr("~T~ags..."), TagFiles())


class TagsPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    def register(self) -> None:
        host = self.host

        async def tag(app: Any, command: Any) -> None:
            await actions.tag_selection(self, app)

        async def find(app: Any, command: Any) -> None:
            await actions.find_by_tag(app)

        host.register_command(TagFiles, tag, enables=enables, refusal=refusal)
        host.register_command(FindByTag, find, enables=enables, refusal=refusal)
        host.register_panel_annotator("tags", panel.annotate)
        column = host.register_panel_column("tags", tr("Tags"), 16, panel.column_text, default=False,
                                            caption=tr("~T~ags"))
        host.register_panel_sort("tags", tr("by ta~g~s"), panel.sort_key, column=column)
        host.register_panel_decoration("mark", panel.mark)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.utilities, tr("T~a~gs"))
        host.add_menu_item(menu, tr("~T~ag..."), TagFiles)
        host.add_menu_item(menu, tr("~F~ind by tag..."), FindByTag)
        host.contribute_context_menu(Panel, add_to_panel_menu)
