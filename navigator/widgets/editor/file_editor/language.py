"""The language server (not DN's): opening the text on it, and going through what it reports.

A mixin of :class:`FileEditor` (``navkit.widget.Mixin``): methods only; its state,
keys and ``checks`` are in ``file_editor.py``.  The server and the text's
place on it are :mod:`navigator.lib.editor.lsp`'s; the text's
:class:`~navigator.lib.editor.lsp.sync.TextSync` hangs off the buffer, so every
view of it shares one, and the last view to leave the text closes it.
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import TYPE_CHECKING, Any

from navkit.events import WakeEvent
from navkit.i18n import tr

from navigator.lib.editor import columns
from navigator.lib.editor.lsp import config, servers
from navigator.lib.editor.lsp.sync import Problem, TextSync
from navigator.widgets.editor.commands import (
    GotoProblem,
    NextProblem,
    PreviousProblem,
    ShowProblems,
    SwitchLanguageServer,
)

# The surface is a stub with no module of its own, by design (navml.surface).
# pyright: reportMissingModuleSource=false
if TYPE_CHECKING:
    from navigator.widgets.editor.file_editor.file_editor_surface import FileEditor as _Base
else:
    from navkit.widget import Mixin as _Base

#: How long a problem's message may be in the Problems box.
MESSAGE_WIDTH = 72


class Language(_Base):
    """The language server (not DN's): opening the text on it, and going through what it reports."""

    @property
    def problems(self) -> tuple[Problem, ...]:
        """What the server last reported on this text, in the text's order."""
        sync = self.buffer.language
        return sync.problems if sync is not None else ()

    def problems_on(self, line: int) -> list[Problem]:
        """The problems that touch line *line*."""
        return [problem for problem in self.problems if problem.start.line <= line <= problem.end.line]

    def problem_at(self, line: int, index: int) -> Problem | None:
        """The most severe problem at index *index* of line *line*, or None."""
        lines = self.document.lines
        length = len(lines[line]) if 0 <= line < len(lines) else 0
        found = [problem for problem in self.problems_on(line) if problem.covers(line, index, length)]
        return min(found, key=lambda problem: problem.severity) if found else None

    # -- opening and closing the text on the server ------------------------------------

    def mounted(self) -> None:
        """Opens the text on its language server (:meth:`follow_language`) once the editor is on the desktop."""
        # A window takes its text up before it is on the desktop, with no
        # application to run the opening: it is done once it is.
        super().mounted()
        self.follow_language()

    def follow_language(self) -> None:
        """Open the text on its server, or close it there, as :attr:`language_server`
        and the file's name now say.  Called whenever either may have changed:
        a text taken up, a new name, the switch."""
        buffer = self.buffer
        sync: TextSync | None = buffer.language
        path = self.path
        if getattr(self.parent, "use_set", None) is not None:
            # A temporary copy of a file on another drive: a server would
            # take its name, and its folder for the project.  Not yet.
            path = None
        if sync is not None and (not self.language_server or path is None or sync.path != path):
            client = sync.client
            sync.close()
            servers.released(client)
            sync = None
        app = self.application
        if sync is not None or not self.language_server or path is None or app is None or not app.is_running:
            return
        if getattr(self, "_language_wanted", None) == (buffer, path):
            return  # already being opened
        self._language_wanted = (buffer, path)
        self.spawn(self._open_on_server(buffer, path))

    async def _open_on_server(self, buffer: Any, path: Path) -> None:
        try:
            spec = await asyncio.to_thread(config.spec_for, path)
            if spec is None:
                return
            root = await asyncio.to_thread(config.root_for, path, spec)
            if (buffer is not self.buffer or self.path != path or not self.language_server
                    or buffer.language is not None):
                return
            client = servers.client_for(spec, root)
            # The views of *buffer* when the server reports, whichever of them
            # opened it: this one may have left by then.
            sync = TextSync(client, buffer, path, spec.language, notify=lambda: _repaint(buffer))
            buffer.language = sync
            self.offer_edits(client)
            sync.open()
            if await client.wait_started():
                return
            if buffer.language is sync:
                sync.close()
            if servers.first_failure(client):
                self._say(tr("The language server {name} could not be started: {why}").format(
                    name=spec.name, why=client.failure))
        finally:
            if getattr(self, "_language_wanted", None) == (buffer, path):
                self._language_wanted = None

    def leave_language(self) -> None:
        """This view leaves its text: the last view to leave it closes it on the server."""
        buffer = self.buffer
        sync: TextSync | None = buffer.language
        if sync is None or any(view is not self for view in buffer.views):
            return
        client = sync.client
        sync.close()
        servers.released(client)

    def _say(self, text: str) -> None:
        app = self.application
        shell = getattr(app, "shell", None)
        if shell is not None and hasattr(shell, "toast"):
            shell.toast(text, title=tr("Language server"))

    # -- the commands ----------------------------------------------------------------------

    async def on_switch_language_server(self, event: SwitchLanguageServer) -> bool:
        """*Language server*: switched for this text, in every view of it."""
        on = not self.language_server
        for view in self.buffer.views or [self]:
            view.language_server = on
        self.follow_language()
        return True

    def _go_problem(self, problem: Problem) -> None:
        self._moved()
        self._go(problem.start)
        self._say_problem(problem)

    def _say_problem(self, problem: Problem) -> None:
        """The message of the problem gone to, in passing: the text keeps the keyboard."""
        self._say(self.problem_text(problem))

    def problem_text(self, problem: Problem) -> str:
        """``12:5 message (source)``: a problem as the box and the toast show it."""
        source = f" ({problem.source})" if problem.source else ""
        column = self._column(problem.start) + 1 if problem.start.line < len(self.document) else 1
        return f"{problem.start.line + 1}:{column} {problem.message}{source}"

    async def on_next_problem(self, event: NextProblem) -> bool:
        """*Next problem*: the cursor to the language server's next problem after it, round to the first."""
        problems = self.problems
        if problems:
            here = self._pos()
            self._go_problem(next((problem for problem in problems if problem.start > here), problems[0]))
        return True

    async def on_previous_problem(self, event: PreviousProblem) -> bool:
        """*Previous problem*: the cursor to the language server's problem before it, round to the last."""
        problems = self.problems
        if problems:
            here = self._pos()
            self._go_problem(next((problem for problem in reversed(problems) if problem.start < here),
                                  problems[-1]))
        return True

    async def on_goto_problem(self, event: GotoProblem) -> bool:
        """The cursor to the problem chosen from :meth:`_choose_problem`'s box, by *event*'s index."""
        problems = self.problems
        if 0 <= event.index < len(problems):
            self._moved()
            self._go(problems[event.index].start)
        return True

    async def on_show_problems(self, event: ShowProblems) -> bool:
        """*Show problems*: every problem in a box (:meth:`_choose_problem`), when there are any."""
        if self.problems:
            self.spawn(self._choose_problem())
        return True

    async def _choose_problem(self) -> None:
        """Every problem in a box -- as many as the screen holds, from the
        cursor's on -- the cursor at the one chosen."""
        from navml.widgets.menu.popup_menu import PopupMenu
        from navml.widgets.menu.sub_menu import SubMenu

        app = self.application
        problems = self.problems
        if app is None or not problems:
            return
        room = max(1, app.root.height - 4)
        here = self._pos()
        first = next((n for n, problem in enumerate(problems) if problem.start.line >= here.line), 0)
        order = list(range(first, len(problems))) + list(range(first))
        if len(order) > room:
            order = sorted(order[:room])
        menu = SubMenu()
        marks = {"error": "E", "warning": "W", "information": "I", "hint": "H"}
        for index in order:
            problem = problems[index]
            text = f"{marks[problem.kind]} {self.problem_text(problem)}".replace("~", "")
            if len(text) > MESSAGE_WIDTH:
                text = text[:MESSAGE_WIDTH - 1] + "…"
            menu.add_item(text, GotoProblem(index=index))
        window = self.parent
        if window is None:
            return
        width, height = PopupMenu.measure(menu, app, self, tr("Problems"))
        ox, oy = window.offset()
        x = ox + window.x + max(0, (window.width - width) // 2)
        y = oy + window.y + max(0, (window.height - height) // 2)
        current = next((n for n, index in enumerate(order) if index == first), 0)
        chosen = await PopupMenu(menu, x, y, current=current, behind=self, title=tr("Problems")).execute(app)
        if chosen is not None and isinstance(chosen.command, GotoProblem):
            await self.emit(chosen.command)
            self.focus()

    # -- what is said on hovering ------------------------------------------------------------

    def tooltip_at(self, x: int, y: int) -> str:
        """At the cursor, the last *Symbol info* asked there; over a problem,
        what the server said of it."""
        hover = self.hover_here()
        if hover and self.cursor_position() == (x, y):
            return hover
        if self.problems and 0 <= y < len(self.visible_rows()):
            line, col = self.cell_at(x, y)
            if 0 <= line < len(self.document):
                index, past = columns.index_at(self.document.lines[line], col, self.tab_size)
                problem = None if past else self.problem_at(line, index)
                if problem is not None:
                    return self.problem_text(problem)
        return super().tooltip_at(x, y)


def _repaint(buffer: Any) -> None:
    """The server reported on *buffer*'s text: every view of it repaints --
    woken, since the report comes from a task, not a batch of events."""
    app = None
    for view in buffer.views:
        view.problems_seen += 1
        app = app or view.application
    if app is not None and app.is_running:
        app.post_event(WakeEvent())
