"""Projects for Navigator: File > Projects.

A plugin (``plugin.toml``'s entry is :class:`ProjectsPlugin`): a folder -- on the disk or on any drive -- opened as
a project, in a window that is an Edit window with the folder's tree down the left and a tab for each file opened
from it (:mod:`.project_window`, :mod:`.project_tree`), its tabs and tree kept between sessions in the plugin's own
table (:mod:`.projects`, the :class:`~.project.Project` model).  Not DOS Navigator's, which had no projects; it was
Navigator's own until 2026-12-10 and keeps its place, File > *Projects* after *Edit*.

What Navigator still knows of it: an editor whose window has ``keeps_files`` (this one's) opens go-to-definition's
file in a tab of that window (``FileEditor.editor_for``), and Startup's *Clear History* fires
``history.cleared``, which empties the unpinned projects here.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_projects.commands import OpenProject, OpenRecentProject, ProjectList
from navigator_plugin_projects.project import Project


async def open_project(app: Any, command: Any) -> None:
    """File > Projects > *Open...*: a folder chosen from a tree (Alt+T's box, on the active panel's directory),
    opened as a project."""
    from navigator.widgets.tree.change_dir_dialog import ChangeDirDialog

    from navigator_plugin_projects import projects

    shell = app.shell
    manager = shell.active_manager
    panel = manager.active_panel if manager is not None else None
    start = panel.location if panel is not None else Path.cwd()
    hidden = panel.show_hidden if panel is not None else True
    chosen = await ChangeDirDialog(start=start, hidden=hidden).execute(app)
    if chosen is None or shell.desktop is None:
        return
    await projects.open_project(shell.desktop, chosen)


def started(work: Callable[[Any, Any], Awaitable[None]]) -> Callable[[Any, Any], Awaitable[None]]:
    """A command handler that starts *work* and returns: *work* waits on a box, and a handler must not --
    a menu runs its command inside its own key handling, so a box awaited there is never drawn and the
    menu closes on nothing."""

    async def handler(app: Any, command: Any) -> None:
        app.shell.spawn(work(app, command))

    return handler


async def open_recent_project(app: Any, command: OpenRecentProject) -> None:
    """One of File > Projects' recent entries: that project, as it was left."""
    from navigator_plugin_projects import projects

    if app.shell.desktop is not None and command.key:
        await projects.open_project(app.shell.desktop, projects.place_of(command.key))


async def project_list(app: Any, command: Any) -> None:
    """File > Projects > *List...*: the projects opened before, newest first -- the File Edit History's box over
    them -- and the one chosen opened again as it was left.  With none yet, it says so."""
    from navml.widgets.dialog.dialog import Dialog

    from navigator.widgets.shell.file_history_dialog import FileHistoryDialog

    from navigator_plugin_projects import projects

    if not Project.count():
        await Dialog(title=tr("Projects"), prompt=tr("No project has been opened yet"), buttons="ok").execute(app)
        return
    key = await FileHistoryDialog(Project, title=tr("Projects")).execute(app)
    if key is None or app.shell.desktop is None:
        return
    await projects.open_project(app.shell.desktop, projects.place_of(str(key)))


def save_window(window: Any) -> dict[str, Any]:
    """A project's window on the saved desktop: its folder; its tabs are the project's own record's, written now."""
    from navigator_plugin_projects import projects

    projects.remember(window)
    return {"place": projects.key_of(window.place)}


async def make_window(desktop: Any, state: dict[str, Any]) -> Any:
    """A project's window from the saved desktop, opened as the project was left."""
    from navigator_plugin_projects import projects

    if not isinstance(state.get("place"), str):
        return None
    return await projects.open_project(desktop, projects.place_of(state["place"]))


def clear_projects(call: Any) -> None:
    """``history.cleared``: every unpinned project gone, as Navigator's own histories lose theirs."""
    Project.delete_where(pinned=False)


def adopt_navigator_records() -> None:
    """The projects Navigator recorded before this was a plugin (its ``projects`` table), copied once into the
    plugin's own while that is still empty -- so an upgrade loses no project.  Navigator's table is only read."""
    from navkit.database import DATABASE

    if Project.count():
        return
    try:
        rows = DATABASE.execute("SELECT path, pinned, seq, used, data FROM projects").fetchall()
    except Exception:  # no such table: a new user, or one already adopted and cleared
        return
    with DATABASE.transaction():
        for path, pinned, seq, used, data in rows:
            if isinstance(path, str) and not Project.where(path=path).first():
                Project.create(path=path, pinned=bool(pinned), seq=int(seq or 0), used=float(used or 0.0),
                               data=data if isinstance(data, str) else "")


class ProjectsPlugin(Plugin):
    """What ``plugin.toml``'s entry names: File > Projects, its window and its record."""

    models = (Project,)

    def register(self) -> None:
        from navigator_plugin_projects.project_tree import ProjectTree
        from navigator_plugin_projects.project_window import ProjectWindow

        host = self.host
        host.register_command(OpenProject, started(open_project))
        host.register_command(OpenRecentProject, open_recent_project)
        host.register_command(ProjectList, started(project_list))
        host.register_key_table(tr("Project window"), ProjectWindow, "project_window")
        host.register_key_table(tr("Project tree"), ProjectTree, "project_tree")
        host.register_window_kind("project", ProjectWindow, save_window, make_window)
        host.on("history.cleared", clear_projects)

    async def start(self, app: Any) -> None:
        from navigator_plugin_projects import projects

        adopt_navigator_records()
        host = self.host
        topic = f"{host.help_prefix}/README.md"
        menu = app.shell.menu
        # Where it was when it was Navigator's: File > Projects, after Edit.
        submenu = host.add_menu_submenu(menu.file, tr("Pro~j~ects"), after=menu.file_edit, in_place=True)
        submenu.help_topic = topic
        for caption, command, tip in (
                (tr("~O~pen..."), OpenProject, tr("Open a folder as a project: its tree, and its files in tabs")),
                (tr("~L~ist..."), ProjectList, tr("The projects opened before, newest first"))):
            item = submenu.add_item(caption, command)
            item.help_topic, item.tooltip = topic, tip
        # The last projects opened, read as it opens.
        submenu.filler = projects.fill_menu


__all__ = ["ProjectsPlugin"]
