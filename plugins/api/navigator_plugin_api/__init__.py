"""An HTTP API client for Navigator, in Bruno's manner: a collection is a folder of ``.bru`` request files.

A plugin (``plugin.toml``'s entry is :class:`ApiPlugin`).  Not DN's: a departure,
asked for.  The model is plain Python with no user interface -- the ``.bru``
language (:mod:`.bru`), a request (:mod:`.request`), a collection on the disk
(:mod:`.collection`), ``{{variables}}`` (:mod:`.variables`), ``curl`` command
lines (:mod:`.curl`), sending (:mod:`.send`, :mod:`.auth`, :mod:`.secrets`) and the
history of what was sent (:mod:`.history`).  Its window is :mod:`.request_window`:
Enter on a ``.bru`` file opens one (``[plugin_api] enter_opens``), and so does
*Utilities > Plugins > API client > New request*.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_api import collection
from navigator_plugin_api.commands import NewRequest
from navigator_plugin_api.history_entry import HistoryEntry
from navigator_plugin_api.settings import ApiData, settings

#: ``.bru`` files that are not requests: a collection's and a folder's own settings.
NOT_REQUESTS = (collection.COLLECTION_FILE, collection.FOLDER_FILE)


async def open_bru(manager: Any, path: Path) -> bool:
    """Enter on a ``.bru`` file: a request opened in its window; True once it is.
    A collection's or folder's own file, an environment, or the switch off: passed on."""
    if not settings().enter_opens or path.name in NOT_REQUESTS or path.parent.name == collection.ENVIRONMENTS:
        return False
    from navigator_plugin_api.windows import open_request

    await open_request(manager.application.shell.desktop, path)
    return True


def _panel_folder(app: Any) -> Path | None:
    """The active panel's directory, when it is one on the disk."""
    manager = app.shell.active_manager
    panel = manager.active_panel if manager is not None else None
    location = getattr(panel, "location", None)
    if location is None or not location.is_local:
        return None
    return location.local


def no_folder(app: Any, command: NewRequest) -> str:
    """Why *New request* is greyed: no panel on a directory on the disk."""
    return "" if _panel_folder(app) is not None else tr("No panel is on a directory on the disk")


async def new_request(app: Any, command: NewRequest) -> None:
    """*New request*: a name asked for, the ``.bru`` written in the active
    panel's directory -- made a collection when it is in none -- and opened."""
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    from navigator_plugin_api.request import Request, new_file
    from navigator_plugin_api.windows import open_request

    folder = _panel_folder(app)
    if folder is None:
        return
    box = EditLineDialog(tr("New request"), history="plugin_api_new")
    box.title = tr("New request")
    name = await box.execute(app)
    if not name or not name.strip():
        return
    name = name.strip()

    def write() -> Path:
        if collection.root_of(folder) is None:
            collection.make(folder, folder.name)
        stem = "".join(ch if ch.isalnum() or ch in "-_ ." else "-" for ch in name).strip() or "request"
        path = folder / f"{stem}.bru"
        number = 2
        while path.exists():
            path = folder / f"{stem} {number}.bru"
            number += 1
        path.write_text(new_file(Request(name=name, seq=collection.next_seq(folder))), encoding="utf-8")
        return path

    try:
        path = await asyncio.to_thread(write)
    except OSError as error:
        app.shell.toast(str(error.strerror or error), title=tr("New request"))
        return
    await open_request(app.shell.desktop, path)


def save_window(window: Any) -> dict[str, Any] | None:
    """What a saved desktop keeps of a request window: its file and environment; nothing for one never saved."""
    if window.path is None:
        return None
    return {"path": str(window.path), "environment": window.environment.value}


async def make_window(desktop: Any, state: dict[str, Any]) -> Any:
    """A request window again, from :func:`save_window`'s state, read on a thread; None when its file is gone."""
    from navigator_plugin_api.windows import read_request, request_window

    path = Path(str(state.get("path", "")))
    try:
        read = await asyncio.to_thread(read_request, path)
    except (OSError, ValueError):
        return None
    return request_window(read, path, environment=str(state.get("environment", "")))


class ApiPlugin(Plugin):
    """What ``plugin.toml``'s entry names: settings, Enter on ``.bru``, the menu, the window kind."""

    #: The history of what was sent (``plugin_api_history``).
    models = (HistoryEntry,)

    def register(self) -> None:
        from navigator_plugin_api.request_window.request_window import RequestWindow
        from navigator_plugin_api.settings_page import ApiSettingsPage

        host = self.host
        host.register_section(ApiData)
        host.register_settings_page("settings", ApiSettingsPage, ApiData.name)
        host.register_opener("*.bru", open_bru)
        host.register_command(NewRequest, new_request, refusal=no_folder)
        host.register_window_kind("request", RequestWindow, save_window, make_window)

    async def start(self, app: Any) -> None:
        menu = self.host.add_menu_submenu(app.shell.menu.utilities, tr("~A~PI client"))
        item = menu.add_item(tr("~N~ew request..."), NewRequest)
        item.tooltip = tr("A request in the panel's directory, opened in the API client")
        item.help_topic = f"{self.host.help_prefix}/README.md"


__all__ = ["ApiPlugin", "make_window", "new_request", "open_bru", "save_window"]
