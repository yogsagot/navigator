"""Git for Navigator: PyCharm's Log, Commit and Branches, in Navigator's windows.

A plugin (``plugin.toml``'s entry is :class:`GitPlugin`) and Navigator's
largest example of one; ``plugins/git/README.md`` says how it is built and
published, ``docs/en/README.md`` how it is used (F1, under *Plugins*).

* **Utilities > Git > Log** (Ctrl+Shift+G): the history of the repository the
  active panel is in -- branches down the left, the commits with their graph,
  the chosen commit's message and files, each file's diff.
* **Utilities > Git > Commit** (Alt+Shift+G): the work tree's changes, to
  stage, compare, roll back and commit.
* **Utilities > Git > Branches** (Ctrl+Shift+B): check out, create, merge,
  rename and delete branches.
* A panel's right-click *Git: history of this file*.

Everything git is asked runs ``git`` itself on a thread (:mod:`.repo`); the
plugin needs nothing installed but git.  What of the plugin API it shows:
a settings section and its page, commands from outside the widget tree with
a reason when they are greyed, a submenu, keys and key tables, window kinds
kept on a saved desktop, a context-menu entry, hooks, a stylesheet and
catalogues by convention.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from navkit.commands import KeyTableError
from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator.plugin import Plugin

from navigator_plugin_git.commands import ShowFileHistory, ShowGitBranches, ShowGitCommit, ShowGitLog
from navigator_plugin_git.repo import Repository, available
from navigator_plugin_git.settings import GitData

#: The keys the three commands take when Navigator leaves them free.
KEYS = {"ctrl+shift+g": ShowGitLog, "alt+shift+g": ShowGitCommit, "ctrl+shift+b": ShowGitBranches}


def panel_directory(app: Any) -> Path | None:
    """The active panel's directory, when it is on the disk."""
    manager = getattr(app.shell, "active_manager", None)
    panel = getattr(manager, "active_panel", None)
    location = getattr(panel, "location", None)
    if location is None or not location.is_local or getattr(panel, "found", None) is not None:
        return None
    return location.local


def work_tree_of(path: Path | None) -> Path | None:
    """The work tree *path* is in, by looking for ``.git`` upwards: a stat a
    directory, quick enough for a menu's greying.  The truth is ``git``'s
    (:meth:`Repository.find`, on a thread)."""
    if path is None:
        return None
    for place in (path, *path.parents):
        if (place / ".git").exists():
            return place
    return None


def refusal(app: Any, command: Any) -> str:
    """Why Utilities > Git's items are greyed, or ``""``."""
    if available() is None:
        return tr("The git command is not installed")
    if work_tree_of(panel_directory(app)) is None:
        return tr("The active panel is not in a git repository")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def _repository(app: Any) -> Repository | None:
    """The repository the active panel is in (asked of git, on a thread); said in a box when there is none."""
    repo = await asyncio.to_thread(Repository.find, panel_directory(app) or Path.cwd())
    if repo is None:
        await Dialog(title=tr("Git"), prompt=tr("The active panel is not in a git repository"),
                     buttons="ok").execute(app)
    return repo


def _open_or_raise(app: Any, cls: type, repo: Repository, make: Any) -> Any:
    """The window of *cls* on *repo* brought forward, or a new one opened."""
    desktop = app.shell.desktop
    for window in desktop.windows():
        if isinstance(window, cls) and window.repo is not None and window.repo.root == repo.root:
            desktop.activate(window)
            window.reload()
            return window
    window = make()
    desktop.open(window)
    return window


async def show_log(app: Any, command: Any) -> None:
    from navigator_plugin_git.log_window import LogWindow

    repo = await _repository(app)
    if repo is not None:
        _open_or_raise(app, LogWindow, repo, lambda: LogWindow(repo))


async def show_file_history(app: Any, command: ShowFileHistory) -> None:
    from navigator_plugin_git.log_window import LogWindow

    repo = await _repository(app)
    if repo is None or not command.path:
        return
    try:
        relative = str(Path(command.path).resolve().relative_to(repo.root.resolve()))
    except ValueError:
        return
    app.shell.desktop.open(LogWindow(repo, "HEAD", relative))


async def show_commit(app: Any, command: Any) -> None:
    from navigator_plugin_git.commit_window import CommitWindow

    repo = await _repository(app)
    if repo is not None:
        _open_or_raise(app, CommitWindow, repo, lambda: CommitWindow(repo))


async def show_branches(app: Any, command: Any) -> None:
    from navigator_plugin_git.branches import show_branches as popup

    repo = await _repository(app)
    if repo is not None:
        await popup(app, repo)


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """A panel's right-click menu: *Git: history of this file*, on a file in a work tree."""
    entry = panel.selected
    location = getattr(panel, "location", None)
    if entry is None or entry.name == ".." or entry.is_dir or location is None or not location.is_local:
        return
    directory = Path(getattr(entry, "directory", None) or location.local)
    if work_tree_of(directory) is None:
        return
    menu.add_line()
    menu.add_item(tr("Git: ~h~istory of this file"), ShowFileHistory(str(directory / entry.name)))


class GitPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (GitData,)

    def register(self) -> None:
        from navigator_plugin_git.commit_window import CommitWindow
        from navigator_plugin_git.log_window import LogWindow
        from navigator_plugin_git.settings_page import GitSettingsPage

        host = self.host
        for command, handler in ((ShowGitLog, show_log), (ShowGitCommit, show_commit),
                                 (ShowGitBranches, show_branches), (ShowFileHistory, show_file_history)):
            host.register_command(command, handler, enables=enables, refusal=refusal)
        host.register_key_table(tr("Git log"), LogWindow, "log")
        host.register_key_table(tr("Git commit"), CommitWindow, "commit")
        host.register_window_kind("log", LogWindow, lambda window: window.saved_state(), self._make_log)
        host.register_window_kind("commit", CommitWindow, lambda window: window.saved_state(), self._make_commit)
        host.register_settings_page("settings", GitSettingsPage, GitData.name)
        host.on("file.saved", self._saved)
        host.on("job.finished", self._finished)
        from navigator.settings import SETTINGS

        from navigator_plugin_git.panel_status import PanelStatus
        from navigator_plugin_git.settings import settings

        #: Git's letters and branch in the panels.
        self.panels = PanelStatus(host, lambda: settings().panel_status,
                                  lambda: SETTINGS.file_manager.auto_refresh)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        self.panels.loop = asyncio.get_running_loop()
        host.request_repaint()  # what was read before the loop ran
        git = host.add_menu_submenu(app.shell.menu.utilities, tr("~G~it"))
        bound = {}
        for key, command in KEYS.items():
            try:
                host.register_keys(type(app), {key: command})
                bound[command] = key
            except KeyTableError as error:
                self.log(error, f"{key} is taken; {command.title} has no key")
        for caption, command in ((tr("~L~og"), ShowGitLog), (tr("~C~ommit..."), ShowGitCommit),
                                 (tr("~B~ranches..."), ShowGitBranches)):
            host.add_menu_item(git, caption, command, _shown(bound.get(command, "")))
        host.contribute_context_menu(Panel, add_to_panel_menu)

    # -- the saved desktop ------------------------------------------------------------------

    @staticmethod
    async def _find(state: dict[str, Any]) -> Repository | None:
        root = state.get("root", "")
        return await asyncio.to_thread(Repository.find, Path(root)) if root else None

    async def _make_log(self, desktop: Any, state: dict[str, Any]) -> Any:
        from navigator_plugin_git.log_window import LogWindow

        repo = await self._find(state)
        return LogWindow.from_state(repo, state) if repo is not None else None

    async def _make_commit(self, desktop: Any, state: dict[str, Any]) -> Any:
        from navigator_plugin_git.commit_window import CommitWindow

        repo = await self._find(state)
        return CommitWindow(repo) if repo is not None else None

    # -- what Navigator tells -------------------------------------------------------------

    def _windows(self, cls_name: str) -> list[Any]:
        app = self.host.app
        if app is None:
            return []
        return [window for window in app.shell.desktop.windows() if type(window).__name__ == cls_name]

    def _saved(self, call: Any) -> None:
        """``file.saved``: the Commit windows read again (or take back their message), and the panels' letters."""
        for window in self._windows("CommitWindow"):
            window.heard_saved(Path(call["path"]))
        self.panels.reread_all()

    def _finished(self, call: Any) -> None:
        """``job.finished``: a copy, move or erase ended -- the Commit windows read again, and the panels' letters."""
        for window in self._windows("CommitWindow"):
            window.reload()
        self.panels.reread_all()


def _shown(key: str) -> str:
    """``ctrl+shift+g`` as a menu shows it: ``Ctrl-Shift-G``."""
    return "-".join(part.capitalize() if len(part) > 1 else part.upper() for part in key.split("+")) if key else ""


__all__ = ["GitPlugin"]
