"""File > Projects: folders opened as projects, and what each was left as.

A departure, asked for: DOS Navigator had no projects.  A project is a
folder -- on the disk, or on any drive a panel reaches -- opened in a
:class:`~navigator_plugin_projects.project_window.ProjectWindow`.  Each one
opened has a :class:`~navigator_plugin_projects.project.Project` record, newest first
in File > Projects > List, which keeps as JSON in its ``data``:

* ``tabs`` -- each open file's place and its editor's state, in the strip's
  order, as a saved desktop keeps an editor's (``EditWindow.desktop_state``);
* ``current`` -- which tab was shown;
* ``tree_width``, ``show_hidden`` and ``branches`` -- the tree's width, whether
  it lists dot-files, and which of its directories were open.

The record is written whenever a tab opens, closes or moves, the divider is
let go, and the window closes; it is written whatever *Track editing
history* says, being the project's own state rather than a history.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

from navkit.database import DATABASE

#: The ``data`` layout's version; a record of another is read as empty.
VERSION = 1


def key_of(place: Any) -> str:
    """How a project's folder is recorded: an absolute path on the disk, a
    URL on another drive -- what :func:`place_of` reads back."""
    from navigator.lib.drives import Location

    if isinstance(place, Location):
        if place.is_local:
            return str(Path(place.path).absolute())
        return str(place)
    return str(Path(place).absolute())


def place_of(key: str) -> Any:
    """:func:`key_of`'s text back as a place: a ``Path`` on the disk, else a ``Location``."""
    from navigator.lib.drives import Location

    location = Location.parse(key)
    return location.local if location.is_local else location


def snapshot(window: Any) -> dict[str, Any]:
    """What a project's window is now, as its record keeps it."""
    return {
        "version": VERSION,
        "tabs": window.tab_states(),
        "current": window.current,
        "tree_width": window.tree_width,
        "show_hidden": bool(window.tree.show_hidden),
        "branches": [list(names) for names in window.tree.open_branches()],
    }


def remember(window: Any) -> None:
    """*window*'s project first in the list, as it is now; past Interface's
    *History size*, the oldest unpinned ones go."""
    from navigator_plugin_projects.project import Project
    from navigator.settings import SETTINGS

    data = json.dumps(snapshot(window))
    limit = max(1, SETTINGS.interface.history_size)
    with DATABASE.transaction():
        newest = Project.query().order("-seq").first()
        seq = 1 if newest is None else newest.seq + 1
        Project.upsert(path=key_of(window.place), seq=seq, used=time.time(), data=data)
        Project.where(pinned=False).order("-seq").offset(limit).delete()


def recall(place: Any) -> dict[str, Any]:
    """What *place*'s project was last left as; empty for one never opened."""
    from navigator_plugin_projects.project import Project

    record = Project.get(path=key_of(place))
    if record is None or not record.data:
        return {}
    try:
        data = json.loads(record.data)
    except ValueError:
        return {}
    return data if isinstance(data, dict) and data.get("version") == VERSION else {}


#: How many recent projects File > Projects lists after *Open...* and *List...*.
RECENT = 5

#: The entries :func:`fill_menu` put in, so a refill takes out only those.
_FILLED: dict[int, list[Any]] = {}


def recent(limit: int = RECENT) -> list[str]:
    """The projects opened last, newest first, as :func:`key_of` records them."""
    from navigator_plugin_projects.project import Project

    return [record.path for record in Project.query().order("-seq").limit(limit).all()]


def fill_menu(menu: Any) -> None:
    """File > Projects as it opens: *Open...* and *List...*, then a line and
    the last :data:`RECENT` projects, numbered 1 to 5 as their hotkeys, each
    a click from being opened again (``OpenRecentProject``).  Nothing after
    the two while no project has been opened."""
    from navigator.lib.cut import cut_path
    from navigator_plugin_projects.commands import OpenRecentProject

    for entry in _FILLED.pop(id(menu), []):
        if entry.parent is menu:
            menu.remove_entry(entry)
    keys = recent()
    if not keys:
        return
    added = [menu.add_line()]
    for number, key in enumerate(keys, 1):
        item = menu.add_item(f"~{number}~ {cut_path(key, 44)}", OpenRecentProject(key))
        item.tooltip = key
        added.append(item)
    _FILLED[id(menu)] = added


def find_window(desktop: Any, place: Any) -> Any:
    """The window *place*'s project is open in on *desktop*, or None."""
    from navigator_plugin_projects.project_window import ProjectWindow

    key = key_of(place)
    for window in desktop.windows():
        if isinstance(window, ProjectWindow) and key_of(window.place) == key:
            return window
    return None


async def open_project(desktop: Any, place: Any) -> Any:
    """*place* as a project on *desktop*: its window brought forward if it is
    open, else opened as it was last left.  A folder on another drive is
    connected to first; None, said already, if it cannot be."""
    from navigator.lib.drives import Location
    from navigator_plugin_projects.project_window import ProjectWindow

    window = find_window(desktop, place)
    if window is not None:
        desktop.activate(window)
        return window
    app = desktop.application
    if isinstance(place, Location) and not place.is_local:
        reach = getattr(getattr(app, "shell", None), "reach", None)
        if reach is None or not await reach(place):
            return None
    elif isinstance(place, Location):
        place = place.local
    kept = recall(place)
    window = ProjectWindow(place)
    if isinstance(kept.get("tree_width"), int):
        window.tree_width = kept["tree_width"]
    if isinstance(kept.get("show_hidden"), bool):
        window.tree.use_place(place, hidden=kept["show_hidden"])
    desktop.open(window)
    branches = kept.get("branches")
    if isinstance(branches, list):
        window.tree.reopen([tuple(names) for names in branches if isinstance(names, list)])
    tabs = kept.get("tabs") if isinstance(kept.get("tabs"), list) else []
    current = kept.get("current") if isinstance(kept.get("current"), int) else 0
    shown = None
    for index, tab in enumerate(tabs):
        if not isinstance(tab, dict) or not isinstance(tab.get("place"), str):
            continue
        state = tab.get("state") if isinstance(tab.get("state"), dict) else {}
        if await window.open_file(place_of(tab["place"]), restore=state):
            if index == current:
                shown = window.current_tab()
    if shown is not None:
        window.select_tab(window.project_tabs.index(shown))
    window.remember_project()
    return window


__all__ = ["fill_menu", "find_window", "recent", "key_of", "open_project", "place_of", "recall", "remember", "snapshot"]
