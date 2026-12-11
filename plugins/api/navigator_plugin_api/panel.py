"""The API client in the file panels: a *Method* column for ``.bru`` files, and their right-click entries.

:func:`annotate` runs on the thread that reads a directory: for each ``.bru``
request on the disk it reads the file's head -- a few kilobytes, the
method's block is near the top -- and keeps the method under ``entry.extra``.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator_plugin_api.commands import CopyBruCurl, OpenBru
from navigator_plugin_api.request import METHODS

#: The plugin's key in ``entry.extra``.
KEY = "plugin_api_method"
#: How much of a file's head is read for its method.
HEAD = 4096
#: A method block's head: ``get {``, ``post {``.
_METHOD = re.compile(r"^(" + "|".join(METHODS) + r")\s*\{\s*$", re.M)
#: ``.bru`` files that are not requests.
_NOT_REQUESTS = ("collection.bru", "folder.bru")


def method_of(path: Path) -> str:
    """*path*'s method in capitals, read from its head; "" when it names none."""
    try:
        with open(path, "rb") as stream:
            head = stream.read(HEAD).decode("utf-8", "replace")
    except OSError:
        return ""
    found = _METHOD.search(head)
    return found.group(1).upper() if found else ""


def annotate(location: Any, entries: list[Any]) -> None:
    """Each ``.bru`` request's method into ``entry.extra``: on the disk only."""
    if location is not None and not location.is_local:
        return
    base = Path(location.local) if location is not None else None
    for entry in entries:
        if entry.is_dir or not entry.name.endswith(".bru") or entry.name in _NOT_REQUESTS:
            continue
        directory = getattr(entry, "directory", None) or base
        if directory is None:
            continue
        method = method_of(Path(directory) / entry.name)
        if method:
            entry.extra = entry.extra or {}
            entry.extra[KEY] = method


def column_text(entry: Any) -> str:
    """The *Method* column: a request's method, blank for anything else."""
    extra = getattr(entry, "extra", None)
    return extra.get(KEY, "") if extra else ""


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """A panel's right-click menu on a ``.bru`` request on the disk: *Open in API client*, *Copy as cURL*."""
    entry = panel.selected
    location = getattr(panel, "location", None)
    if (entry is None or entry.is_dir or not entry.name.endswith(".bru") or entry.name in _NOT_REQUESTS
            or location is None or not location.is_local):
        return
    directory = getattr(entry, "directory", None) or location.local
    path = str(Path(directory) / entry.name)
    menu.add_line()
    menu.add_item(tr("Open in ~A~PI client"), OpenBru(path))
    menu.add_item(tr("Copy as c~U~RL"), CopyBruCurl(path))


__all__ = ["KEY", "add_to_panel_menu", "annotate", "column_text", "method_of"]
