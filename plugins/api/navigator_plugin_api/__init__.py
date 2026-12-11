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
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

from navkit.i18n import tr, tr_n

from navigator.plugin import Plugin

from navigator_plugin_api import collection, panel
from navigator_plugin_api.commands import (
    CopyBruCurl, EditEnvironments, ImportCurl, ImportOpenApi, ImportPostman, NewRequest, OpenBru, ShowHistory,
)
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


def started(work: Callable[[Any, Any], Awaitable[None]]) -> Callable[[Any, Any], Awaitable[None]]:
    """A command handler that starts *work* and returns: *work* waits on a box, and a handler must not --
    a menu runs its command inside its own key handling, so a box awaited there is never drawn and the
    menu closes on nothing."""

    async def handler(app: Any, command: Any) -> None:
        app.shell.spawn(work(app, command))

    return handler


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


async def import_curl(app: Any, command: ImportCurl) -> None:
    """*Import cURL*: a ``curl`` command pasted into a box, opened as a new request."""
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    from navigator_plugin_api import curl
    from navigator_plugin_api.windows import open_curl

    box = EditLineDialog("curl ", history="plugin_api_curl")
    box.title = tr("Import cURL")
    text = await box.execute(app)
    if not text or not text.strip():
        return
    try:
        await open_curl(app.shell.desktop, text, _panel_folder(app))
    except curl.CurlError as error:
        app.shell.toast(str(error), title=tr("Import cURL"))


#: What each importer reads, and the names a file of it usually has.
IMPORTS = {
    ImportPostman: ("postman", ("*.json",)),
    ImportOpenApi: ("openapi", ("*.json", "*.yaml", "*.yml")),
}


def _cursor_file(app: Any, masks: tuple[str, ...]) -> Path | None:
    """The file under the active panel's cursor, when it is on the disk and its name matches *masks*."""
    import fnmatch

    folder = _panel_folder(app)
    manager = app.shell.active_manager
    entry = manager.active_panel.selected if manager is not None and manager.active_panel is not None else None
    if folder is None or entry is None or entry.is_dir:
        return None
    if not any(fnmatch.fnmatch(entry.name.lower(), mask) for mask in masks):
        return None
    return folder / entry.name


async def import_collection(app: Any, command: Any) -> None:
    """*Import Postman* or *Import OpenAPI*: the file -- the one under the cursor
    when it looks like one, else named in a box -- read and made a collection
    in a new folder of the panel's directory, the panel brought to it."""
    from importlib import import_module

    from navigator.lib.drives import Location
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    from navigator_plugin_api.importers.write import write

    kind, masks = IMPORTS[type(command)]
    folder = _panel_folder(app)
    if folder is None:
        return
    title = tr("Import Postman collection") if kind == "postman" else tr("Import OpenAPI")
    seed = _cursor_file(app, masks)
    box = EditLineDialog(str(seed) if seed is not None else str(folder) + "/", history=f"plugin_api_{kind}")
    box.title = title
    chosen = await box.execute(app)
    if not chosen or not chosen.strip():
        return
    source = Path(chosen.strip()).expanduser()
    importer = import_module(f"navigator_plugin_api.importers.{kind}")

    def run() -> tuple[Path, int]:
        tree = importer.load(source)
        return write(tree, folder), tree.count()

    try:
        made, count = await asyncio.to_thread(run)
    except (ValueError, OSError) as error:
        app.shell.toast(str(error), title=title)
        return
    manager = app.shell.active_manager
    if manager is not None:
        manager.reload_landing(Location.of(made))
    app.shell.toast(tr_n("{n} request imported into {name}", "{n} requests imported into {name}", count,
                         name=made.name), title=title)


def no_panel(app: Any, command: Any) -> str:
    """Why a panel's command is greyed: no panel on a directory on the disk."""
    return no_folder(app, command)


async def edit_environments(app: Any, command: EditEnvironments) -> None:
    """*Environments*: the box on the collection the active panel's directory is in."""
    from navigator_plugin_api.windows import edit_environments as edit

    folder = _panel_folder(app)
    root = await asyncio.to_thread(collection.root_of, folder) if folder is not None else None
    if root is None:
        app.shell.toast(tr("The panel's directory is in no collection (no bruno.json above it)"),
                        title=tr("Environments"))
        return
    await edit(app, root)


async def show_history(app: Any, command: ShowHistory) -> None:
    """*History*: what was sent, in a window -- the one open brought forward."""
    from navigator_plugin_api.history_window import HistoryWindow

    desktop = app.shell.desktop
    for window in desktop.windows():
        if isinstance(window, HistoryWindow):
            window.reload()
            desktop.activate(window)
            return
    desktop.open(HistoryWindow())


async def open_bru_command(app: Any, command: OpenBru) -> None:
    """A panel's right-click *Open in API client*."""
    from navigator_plugin_api.windows import open_request

    await open_request(app.shell.desktop, Path(command.path))


async def copy_bru_curl(app: Any, command: CopyBruCurl) -> None:
    """A panel's right-click *Copy as cURL*: the request as written, its variables left as they are."""
    from navigator_plugin_api import curl

    try:
        request, _file = await asyncio.to_thread(collection.load, Path(command.path))
    except (OSError, ValueError) as error:
        app.shell.toast(str(error), title=tr("Copy as cURL"))
        return
    app.copy_to_clipboard(curl.export(request))
    app.shell.toast(tr("Copied as cURL"), title=request.name)


def history_cleared(call: Any) -> None:
    """Startup's *Clear History* emptied the histories: the requests sent go too."""
    from navigator_plugin_api import history

    history.clear()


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
        host.register_command(NewRequest, started(new_request), refusal=no_folder)
        host.register_command(ImportCurl, started(import_curl))
        host.register_command(ImportPostman, started(import_collection), refusal=no_folder)
        host.register_command(ImportOpenApi, started(import_collection), refusal=no_folder)
        host.register_command(EditEnvironments, started(edit_environments), refusal=no_panel)
        host.register_command(ShowHistory, show_history)
        host.register_command(OpenBru, open_bru_command)
        host.register_command(CopyBruCurl, copy_bru_curl)
        host.register_window_kind("request", RequestWindow, save_window, make_window)
        host.register_panel_annotator("method", panel.annotate)
        host.register_panel_column("method", tr("Method"), 7, panel.column_text, default=False,
                                   caption=tr("~M~ethod (.bru requests)"))
        host.on("history.cleared", history_cleared)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        menu = self.host.add_menu_submenu(app.shell.menu.utilities, tr("AP~I~ client"))
        for caption, command, tooltip in (
            (tr("~N~ew request..."), NewRequest, tr("A request in the panel's directory, opened in the API client")),
            (tr("~I~mport cURL..."), ImportCurl, tr("A curl command line, opened as a new request")),
            (tr("Import ~P~ostman..."), ImportPostman,
             tr("A Postman collection (v2.1) made a collection in the panel's directory")),
            (tr("Import ~O~penAPI..."), ImportOpenApi,
             tr("An OpenAPI 3 document (JSON or YAML) made a collection in the panel's directory")),
            (tr("~E~nvironments..."), EditEnvironments, tr("The environments of the panel's collection")),
            (tr("~H~istory..."), ShowHistory, tr("What the API client sent, newest first")),
        ):
            item = menu.add_item(caption, command)
            item.tooltip = tooltip
            item.help_topic = f"{self.host.help_prefix}/README.md"
        self.host.contribute_context_menu(Panel, panel.add_to_panel_menu)


__all__ = ["ApiPlugin", "make_window", "new_request", "open_bru", "save_window"]
