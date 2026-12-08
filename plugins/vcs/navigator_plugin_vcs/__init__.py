"""Mercurial, Subversion and Jujutsu for Navigator: their status letters in
the panels, as git's are.

A plugin (``plugin.toml``'s entry is :class:`VcsPlugin`).  In a directory of
a Mercurial, Subversion or Jujutsu working copy each entry gets the letter git's
show -- ``M``, ``A``, ``D``, ``R``, ``U``, ``?`` (and ``!`` for ignored files,
when asked) -- a directory the strongest of what is beneath it, in git's colours.

A panel's scan only finds the repository and asks for its directory; the
plugin's own thread runs ``hg status``, ``svn status`` or ``jj diff --summary``
(:mod:`.backends`), and the panels are painted again when the letters are new
(:mod:`.refresher`).  Nothing is written, and nothing is asked of a server.
"""

from __future__ import annotations

import asyncio
import os
from pathlib import Path
from typing import Any, cast

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_vcs import refresher
from navigator_plugin_vcs.marks import find_root
from navigator.lib.system.gitstatus import CLASSES


class VcsData(Section):
    """``[plugin_vcs]`` in ``navigator.ini``."""

    name = "plugin_vcs"
    title = "Version control"

    mercurial: bool = Setting(True, doc="Show Mercurial's status letters")
    subversion: bool = Setting(True, doc="Show Subversion's status letters")
    jujutsu: bool = Setting(True, doc="Show Jujutsu's status letters")
    colocated_jj: bool = Setting(False, doc="In a Jujutsu repository that is also a git one, show Jujutsu's letters "
                                             "beside git's")
    show_ignored: bool = Setting(False, doc="Mark ignored files with !")


def settings() -> VcsData:
    return cast(VcsData, getattr(SETTINGS, VcsData.name))


def _enabled() -> set[str]:
    shown = settings()
    return {name for name, on in (("hg", shown.mercurial), ("svn", shown.subversion), ("jj", shown.jujutsu)) if on}


def _here(panel: Any) -> str | None:
    location = getattr(panel, "location", None)
    if location is None or not location.is_local or getattr(panel, "found", None) is not None:
        return None
    return os.fspath(location.local)


class VcsPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (VcsData,)

    def register(self) -> None:
        self.loop: asyncio.AbstractEventLoop | None = None
        self.refresher = refresher.Refresher(self._repaint, lambda: settings().show_ignored)
        host = self.host
        host.register_panel_annotator("vcs", self.annotate)
        host.register_panel_decoration("status", self.mark, when=self.shows)
        host.on("file.saved", self._saved)
        host.on_close(self._close)

    async def start(self, app: Any) -> None:
        self.loop = asyncio.get_running_loop()
        self.host.request_repaint()  # what was read before the loop ran

    # -- the panels --------------------------------------------------------------------------

    def annotate(self, location: Any, entries: list[Any]) -> None:
        """On the scan thread: the directory's repository found, and its letters asked for."""
        if location is None or not location.is_local:
            return
        directory = Path(location.local)
        repository = find_root(directory, enabled=_enabled(), colocated_jj=settings().colocated_jj)
        if repository is not None:
            self.refresher.want(directory, repository)

    def shows(self, panel: Any) -> bool:
        here = _here(panel)
        return here is not None and here in refresher.MARKS

    def mark(self, panel: Any, entry: Any) -> tuple[str, str] | None:
        here = _here(panel)
        letter = refresher.MARKS.get(here, {}).get(entry.name) if here is not None else None
        return (letter, CLASSES.get(letter, "modified")) if letter else None

    def _repaint(self) -> None:
        loop = self.loop
        if loop is not None and not loop.is_closed():
            loop.call_soon_threadsafe(self.host.request_repaint)

    def _saved(self, call: Any) -> None:
        path = call.data.get("path")
        if path is None:
            return
        directory = Path(path).parent
        if os.fspath(directory) in refresher.MARKS:
            repository = find_root(directory, enabled=_enabled(), colocated_jj=settings().colocated_jj)
            if repository is not None:
                self.refresher.want(directory, repository)

    def _close(self) -> None:
        self.refresher.stop()
        refresher.forget()
