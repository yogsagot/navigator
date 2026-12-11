"""The API client's windows opened: a request's, read on a thread first.

Apart from the window's own module, whose package's generated stub types the
component alone.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator_plugin_api import collection
from navigator_plugin_api.bru import BruFile
from navigator_plugin_api.request import Request
from navigator_plugin_api.request_window import RequestWindow


def read_request(path: Path) -> tuple[Request, BruFile, Path | None, list[collection.Environment]]:
    """What a request window on *path* is made of: the request, its file, its
    collection's root and environments.  On a thread."""
    request, file = collection.load(path)
    root = collection.root_of(path)
    return request, file, root, collection.environments(root) if root is not None else []


def request_window(read: tuple[Request, BruFile, Path | None, list[collection.Environment]], path: Path, *,
                   environment: str = "") -> RequestWindow:
    """A request window on *path*, from what :func:`read_request` read; not yet opened."""
    request, file, root, environments = read
    return RequestWindow(request, path=path, file=file, root=root, environments=environments,
                         environment=environment)


async def open_request(desktop: Any, path: Path, *, environment: str = "") -> RequestWindow:
    """A request window on *path*, read on a thread, opened on *desktop* -- zoomed, as the editor opens:
    a request and its answer want the room."""
    window = request_window(await asyncio.to_thread(read_request, path), path, environment=environment)
    desktop.open(window)
    if not window.zoomed:
        window.toggle_zoom()
    return window


async def _open_unsaved(desktop: Any, request: Request, root: Path | None) -> RequestWindow:
    """*request*, saved nowhere yet, in a window, its collection's environments read on a thread."""
    environments = await asyncio.to_thread(collection.environments, root) if root is not None else []
    window = RequestWindow(request, root=root, environments=environments)
    desktop.open(window)
    if not window.zoomed:
        window.toggle_zoom()
    return window


async def open_history_entry(desktop: Any, entry: Any) -> RequestWindow:
    """What *entry* (a ``HistoryEntry``) sent, in a window -- unsaved, its answer shown."""
    from navigator_plugin_api import history

    root = Path(entry.collection) if entry.collection else None
    window = await _open_unsaved(desktop, history.request_of(entry), root)
    response = history.response_of(entry)
    if response is not None:
        window.show_response(response)
    else:
        window.status.text = entry.reason
    return window


async def open_curl(desktop: Any, command: str, folder: Path | None) -> RequestWindow:
    """*command*, a ``curl`` command line, as a new request in a window; its collection the one *folder* is in.
    ``curl.CurlError`` when it is not one."""
    from navigator_plugin_api import curl

    request = curl.parse(command)
    root = await asyncio.to_thread(collection.root_of, folder) if folder is not None else None
    return await _open_unsaved(desktop, request, root)


async def edit_environments(app: Any, root: Path) -> bool:
    """The environments box on the collection at *root*: read, shown, and on
    OK written -- each on a thread; whether anything was changed.  What could
    not be written is said in a toast."""
    from navigator_plugin_api.environments import apply, read
    from navigator_plugin_api.environments_dialog import EnvironmentsDialog

    drafts = await asyncio.to_thread(read, root)
    changes = await EnvironmentsDialog(root, drafts).execute(app)
    if changes is None:
        return False
    problems = await asyncio.to_thread(apply, root, changes)
    if problems:
        shell = getattr(app, "shell", None)
        if shell is not None:
            shell.toast("\n".join(problems[:6]), title=tr("Environments"))
    return True


__all__ = ["edit_environments", "open_curl", "open_history_entry", "open_request", "read_request", "request_window"]
