"""Protect: an example Navigator plugin (see PLUGINS.md at the top of the repository).

What it does, and which part of the plugin API each piece shows:

* Files whose names match ``[plugin_protect] masks`` in ``navigator.ini``
  cannot be erased, moved, renamed, written over (the editor's F2, a UU decode,
  a split, a decrypt landing on one...) or have their attributes changed: a ``before`` hook on ``file.erase``, ``file.move``,
  ``file.rename``, ``file.write`` and ``file.attributes`` refuses, with a reason
  Navigator shows.
* An *Age* column in the detailed view: days since the file changed
  (``host.register_panel_column``), read from the entry, so no disk on the loop.
* Utilities > *Protected names...* (and Ctrl+Shift+K, a key nothing else
  takes) shows the masks: a command run from outside the widget tree
  (``host.register_command``), a menu item (``host.add_menu_item``) and a key
  (``host.register_keys``).  It is in the command palette by itself.
* *Protect this name* in a file panel's right-click menu adds the name under
  the cursor to the masks and saves the section (``host.contribute_context_menu``,
  a command carrying the name as a field).
* After a copy, a toast says how many files went (an ``after`` hook).

Install it by copying this directory to ``~/.config/navigator/plugins/protect``,
or by packaging it with an entry point in the ``navigator.plugins`` group.
"""

from __future__ import annotations

import fnmatch
import time
from dataclasses import dataclass
from typing import Any, cast

from navkit.commands import Command

from navigator.settings import SETTINGS, Section, Setting

#: The host Navigator gave ``register``: kept for ``start``, which is given the application.
HOST: Any = None


class ProtectData(Section):
    """``[plugin_protect]`` in ``navigator.ini``: a section of the plugin's own.
    Every name a plugin owns begins ``plugin_<its name>`` (``host.prefix``):
    ``host.register_section`` refuses another."""

    name = "plugin_protect"
    title = "Protect (a plugin)"

    masks: str = Setting("*.keep", doc="Names that cannot be erased, moved or renamed, separated by ;")
    age_column: bool = Setting(True, doc="Show the Age column in the detailed view")


@dataclass(frozen=True, slots=True)
class ShowProtected(Command):
    """Utilities > Protected names...: its title is what the command palette lists."""

    title = "Protected names"


@dataclass(frozen=True, slots=True)
class ProtectName(Command):
    """Add *name* to the masks: the context menu's item, which knows the name."""

    name: str = ""


# -- what it decides --------------------------------------------------------------------------


def settings() -> ProtectData:
    """The section, once registered: ``SETTINGS.plugin_protect``.  An attribute
    the plugin adds, so a type checker is told what it is."""
    return cast(ProtectData, getattr(SETTINGS, ProtectData.name))


def masks() -> list[str]:
    return [mask.strip().lower() for mask in settings().masks.split(";") if mask.strip()]


def protected(name: str) -> bool:
    lowered = name.lower()
    return any(fnmatch.fnmatchcase(lowered, mask) for mask in masks())


def _refuse_protected(names: list[str], call: Any) -> None:
    found = [name for name in names if protected(name)]
    if found:
        call.veto(f"Protected: {', '.join(found[:3])}" + (" and more" if len(found) > 3 else ""))


def before_erase_or_move(call: Any) -> None:
    """``file.erase`` / ``file.move``, before: a protected source refuses the lot."""
    _refuse_protected([source.name for source in call["sources"]], call)


def before_rename(call: Any) -> None:
    """``file.rename``, before: pairs of ``(directory, old, new)``."""
    _refuse_protected([old for _, old, _ in call["pairs"]], call)


def before_write(call: Any) -> None:
    """``file.write``, before: the editor's F2, Save as, ^K W, the viewer's
    store -- a protected file that is there already is not written over."""
    if call["exists"]:
        _refuse_protected([call["path"].name], call)


def before_attributes(call: Any) -> None:
    """``file.attributes``, before: Alt+E on protected files."""
    _refuse_protected([source.name for source in call["sources"]], call)


def age(entry: Any) -> str:
    """The *Age* column: whole days since *entry* changed, from the listing alone."""
    if entry.name == ".." or not entry.mtime:
        return ""
    days = int((time.time() - entry.mtime) // 86400)
    return f"{days}d" if days < 10000 else "old"


# -- what the commands do -----------------------------------------------------------------------


async def show_protected(app: Any, command: ShowProtected) -> None:
    """A command handler runs on the loop and must not wait for a dialog
    (it would hold the frame loop): it starts one and returns."""
    from navml.widgets.dialog.dialog import Dialog

    text = "\n".join(masks()) or "Nothing is protected."
    app.shell.spawn(Dialog(title="Protected names", prompt=text, buttons="ok").execute(app))


async def protect_name(app: Any, command: ProtectName) -> None:
    if not command.name or protected(command.name):
        return
    settings().masks = ";".join([*masks(), command.name.lower()])
    try:
        SETTINGS.save(section=ProtectData.name)
    except OSError as error:
        app.shell.toast(f"Not saved: {error.strerror or error}", title="Protect")
        return
    app.shell.toast(f"{command.name} is protected now", title="Protect")


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """The panel's right-click menu, after it built its own entries: only on a file."""
    entry = panel.selected
    if entry is None or entry.name == ".." or panel.marked:
        return
    menu.add_line()
    menu.add_item("Protect this ~n~ame", ProtectName(entry.name))


async def after_copy(call: Any) -> None:
    """``file.copy``, after: Navigator has finished; this only tells."""
    done = len(call["done"])
    if done and APP is not None and not call["stopped"]:
        APP.shell.toast(f"{done} file{'s' if done != 1 else ''} copied", title="Protect")


#: The application, once ``start`` gave it.
APP: Any = None


# -- the three functions Navigator calls -----------------------------------------------------------


def register(host: Any) -> None:
    """Before any screen: what has to be there when the desktop is made."""
    global HOST
    HOST = host
    host.register_section(ProtectData)
    host.on("file.erase", before_erase_or_move, phase="before")
    host.on("file.move", before_erase_or_move, phase="before")
    host.on("file.rename", before_rename, phase="before")
    host.on("file.write", before_write, phase="before")
    host.on("file.attributes", before_attributes, phase="before")
    host.on("file.copy", after_copy)
    host.register_command(ShowProtected, show_protected)
    host.register_command(ProtectName, protect_name)
    if settings().age_column:
        host.register_panel_column("age", "Age", 6, age, description="Days since the file was last changed")


def start(app: Any) -> None:
    """The desktop is up: the menu exists, so items can be added to it."""
    global APP
    APP = app
    host = HOST
    host.add_menu_item(app.shell.menu.utilities, "Protected ~n~ames...", ShowProtected, "Ctrl-Shift-K")
    host.register_keys(type(app), {"ctrl+shift+k": ShowProtected})
    from navigator.widgets.manager.panel import Panel

    host.contribute_context_menu(Panel, add_to_panel_menu)


def stop(app: Any) -> None:
    """On the way out.  What ``host`` registered is taken away by Navigator."""
    global APP
    APP = None
