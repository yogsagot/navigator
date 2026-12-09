"""Git in the panels: a letter after each name in a work tree, the branch and how far it is ahead of and behind its
upstream in the title, and those in the title's tooltip.

Navigator's own until 2026-12-09, the plugin's since: Navigator knows no git.  The pieces are the plugin API's:

- :meth:`PanelStatus.annotate`, a panel annotator, runs on the thread that read a listing -- every re-read, Ctrl+R,
  an auto refresh -- and only queues the directory (after a stat walk for ``.git``): a slow ``git status`` never holds
  a listing up;
- :class:`Reader`, the plugin's one thread, reads it (:func:`navigator_plugin_git.status.read`), coalescing a burst,
  keeps what it read in :data:`STATES`, and has the panels painted again;
- the panel decoration draws the letter in ``Panel::mark`` (the ``$vcs-*`` colours), and the panel title piece the
  branch;
- the work tree's ``.git`` directory is watched (``navigator.lib.system.dirwatch``) while a panel shows it and
  *Auto refresh panels* is on: the user's ``git add`` or ``commit`` changes the index there, not the directory shown.

Only on the local disk, outside an archive, never over a *Find:* listing, and with ``[plugin_git] panel_status`` on.
"""

from __future__ import annotations

import os
import threading
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from navkit import glyphs as glyphs_module
from navkit.i18n import tr, tr_n

from navigator_plugin_git.status import CLASSES, GitState, read

#: How long requests are gathered before they are read: a burst of listings reads once.
DEBOUNCE = 0.15

#: How many ``.git`` directories are watched at most: the two panels', a few more for the windows behind.
WATCHED = 8

#: Each directory read -> what git said of it (None: not in a work tree).  Replaced whole, never changed in place,
#: so the loop reads it without a lock.
STATES: dict[str, GitState | None] = {}


def forget() -> None:
    """Every read dropped (the plugin stopping, a test's clean slate)."""
    global STATES
    STATES = {}


class Reader:
    """The plugin's one reading thread: :meth:`want` a directory, and *repaint* is called once what it read has
    changed."""

    def __init__(self, repaint: Callable[[], None], watch: Callable[[GitState], None]) -> None:
        self._repaint = repaint
        self._watch = watch
        self._wanted: set[str] = set()
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._stopped = False
        self._thread = threading.Thread(target=self._run, name="plugin-git-status", daemon=True)
        self._thread.start()

    def want(self, directory: str) -> None:
        """*directory* read soon (any thread): requests within :data:`DEBOUNCE` of each other read once."""
        with self._lock:
            self._wanted.add(directory)
        self._wake.set()

    def stop(self) -> None:
        """The thread ends at its next wake."""
        self._stopped = True
        self._wake.set()

    def _run(self) -> None:
        global STATES
        while not self._stopped:
            self._wake.wait()
            if self._stopped:
                return
            time.sleep(DEBOUNCE)
            self._wake.clear()
            with self._lock:
                wanted, self._wanted = self._wanted, set()
            changed = False
            for directory in sorted(wanted):
                state = read(Path(directory))
                if STATES.get(directory, False) != state:
                    STATES = {**STATES, directory: state}
                    changed = True
                if state is not None and state.git_dir is not None:
                    self._watch(state)
            if changed:
                self._repaint()


class Watcher:
    """The ``.git`` directories watched, newest last; a change re-reads every directory read in that work tree."""

    def __init__(self, reread: Callable[[str], None], wanted: Callable[[], bool]) -> None:
        self._reread = reread
        self._wanted = wanted
        self._watches: dict[Path, Any] = {}
        self._lock = threading.Lock()

    def watch(self, state: GitState) -> None:
        """On the reader's thread: *state*'s ``.git`` watched, if *Auto refresh panels* is on."""
        from navigator.lib.system import dirwatch

        git_dir = state.git_dir
        if git_dir is None or not self._wanted():
            return
        with self._lock:
            if git_dir in self._watches:
                self._watches[git_dir] = self._watches.pop(git_dir)  # most recent last
                return
            while len(self._watches) >= WATCHED:
                oldest = next(iter(self._watches))
                self._watches.pop(oldest).cancel()
            self._watches[git_dir] = dirwatch.watch(git_dir, lambda: self._changed(git_dir))

    def _changed(self, git_dir: Path) -> None:
        """On the watcher's thread: every directory read in that work tree read again."""
        for directory, state in list(STATES.items()):
            if state is not None and state.git_dir == git_dir:
                self._reread(directory)

    def stop(self) -> None:
        """Every watch cancelled."""
        with self._lock:
            for each in self._watches.values():
                each.cancel()
            self._watches.clear()


def _here(panel: Any) -> str | None:
    """The directory *panel* shows, as :data:`STATES` keys it, or None where git is not read."""
    location = getattr(panel, "location", None)
    if (location is None or not location.is_local or getattr(location, "outer", None) is not None
            or getattr(panel, "found", None) is not None):
        return None
    return os.fspath(location.local)


class PanelStatus:
    """What the plugin registers for the panels (``GitPlugin.register``); *enabled* says whether
    ``[plugin_git] panel_status`` is on, *auto_refresh* whether File Manager Setup's *Auto refresh panels* is."""

    def __init__(self, host: Any, enabled: Callable[[], bool], auto_refresh: Callable[[], bool]) -> None:
        self.host = host
        self.enabled = enabled
        self.loop: Any = None
        self.watcher = Watcher(self._reread, auto_refresh)
        self.reader = Reader(self._repaint, self.watcher.watch)
        host.register_panel_annotator("status", self.annotate)
        host.register_panel_decoration("status", self.mark, when=self.shows)
        host.register_panel_title("branch", self.title, tooltip=self.tooltip)
        host.on_close(self.close)

    def close(self) -> None:
        """The plugin going: the thread and the watches stopped, what was read forgotten."""
        self.reader.stop()
        self.watcher.stop()
        forget()

    # -- reading ---------------------------------------------------------------------------------

    def annotate(self, location: Any, entries: list[Any]) -> None:
        """On the scan thread: the directory queued for a read, if it is in a work tree."""
        from navigator_plugin_git import work_tree_of

        if (location is None or not location.is_local or getattr(location, "outer", None) is not None
                or not self.enabled()):
            return
        directory = os.fspath(location.local)
        if work_tree_of(Path(directory)) is not None:
            self.reader.want(directory)
        elif STATES.get(directory) is not None:
            self.reader.want(directory)  # it was one: read again, to say it no longer is

    def reread_all(self) -> None:
        """Every directory read, read again (a save, a job's end, the setting turned on)."""
        for directory in list(STATES):
            self.reader.want(directory)

    def _reread(self, directory: str) -> None:
        self.reader.want(directory)

    def _repaint(self) -> None:
        loop = self.loop
        if loop is not None and not loop.is_closed():
            loop.call_soon_threadsafe(self.host.request_repaint)

    # -- the panels ------------------------------------------------------------------------------

    def state(self, panel: Any) -> GitState | None:
        """What was read for the directory *panel* shows, or None (not read, not a work tree, the setting off)."""
        here = _here(panel)
        return STATES.get(here) if here is not None and self.enabled() else None

    def shows(self, panel: Any) -> bool:
        """The decoration's ``when``: *panel* shows a work tree, so its rows keep a cell for the letter."""
        return self.state(panel) is not None

    def mark(self, panel: Any, entry: Any) -> tuple[str, str] | None:
        """The decoration's mark: *entry*'s letter and its class (``Panel::mark.modified``...), or None; never on
        ``..`` or a *Find:* listing's rows."""
        state = self.state(panel)
        if state is None or entry.name == ".." or getattr(entry, "directory", None) is not None:
            return None
        letter = state.marks.get(entry.name)
        return (letter, CLASSES.get(letter, "modified")) if letter else None

    def title(self, panel: Any) -> str:
        """The branch for the title, with how far it is ahead of and behind its upstream (``master ↑2↓1``)."""
        state = self.state(panel)
        if state is None or not state.branch:
            return ""
        ascii_only = getattr(panel, "glyphs", glyphs_module.GLYPHS_UNICODE) <= glyphs_module.GLYPHS_ASCII
        up, down = ("^", "v") if ascii_only else ("↑", "↓")
        counts = (f"{up}{state.ahead}" if state.ahead else "") + (f"{down}{state.behind}" if state.behind else "")
        return f"{state.branch} {counts}" if counts else state.branch

    def tooltip(self, panel: Any) -> list[str]:
        """The title tooltip's lines: the branch (or the detached commit) and how far it is ahead and behind."""
        state = self.state(panel)
        if state is None or not state.branch:
            return []
        lines = [tr("Git work tree, HEAD detached at {commit}").format(commit=state.branch) if state.detached
                 else tr("Git work tree, on {branch}").format(branch=state.branch)]
        if state.ahead:
            lines.append(tr_n("{n} commit ahead of its upstream", "{n} commits ahead of its upstream", state.ahead))
        if state.behind:
            lines.append(tr_n("{n} commit behind its upstream", "{n} commits behind its upstream", state.behind))
        return lines
