"""The API client's windows opened: a request's, read on a thread first.

Apart from the window's own module, whose package's generated stub types the
component alone.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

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


__all__ = ["open_request", "read_request", "request_window"]
