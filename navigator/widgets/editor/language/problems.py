"""The language server's problems (not DN's): switching the server, and going through what it reports.

Each command's handler and refusal is given to ``FileEditor``
(``navkit.commands.extend_class``) by :func:`navigator.widgets.editor.language.install`.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.lib.editor.lsp.sync import Problem
from navigator.widgets.editor.commands import (
    GotoProblem,
    NextProblem,
    PreviousProblem,
    ShowProblems,
    SwitchLanguageServer,
)
from navigator.widgets.editor.language import extension

#: How long a problem's message may be in the Problems box.
MESSAGE_WIDTH = 72


def problems(editor: Any) -> tuple[Problem, ...]:
    """What the server last reported on *editor*'s text, in the text's order."""
    sync = extension.sync_of(editor)
    return sync.problems if sync is not None else ()


def refusal(editor: Any, command: Any) -> str:
    """Why the problem commands cannot run: there are none."""
    editor.marks_seen
    return "" if problems(editor) else tr("The language server has reported no problems")


async def on_switch_language_server(editor: Any, command: SwitchLanguageServer) -> bool:
    """*Language server*: switched for this text, in every view of it."""
    extension.switch(editor, not extension.switched(editor))
    return True


def switch_checks(editor: Any, command: Any) -> bool:
    """Editor > Options ticks *Language server* while it is on for the text."""
    editor.marks_seen
    return extension.switched(editor)


def say(editor: Any, text: str) -> None:
    """*text* in passing, titled as the language server's."""
    editor.say(text, tr("Language server"))


def _go_problem(editor: Any, problem: Problem) -> None:
    editor.go_to(problem.start, focus=False)
    say(editor, editor.mark_text(problem))


async def on_next_problem(editor: Any, command: NextProblem) -> bool:
    """*Next problem*: the cursor to the language server's next problem after it, round to the first."""
    found = problems(editor)
    if found:
        here = editor.position()
        _go_problem(editor, next((problem for problem in found if problem.start > here), found[0]))
    return True


async def on_previous_problem(editor: Any, command: PreviousProblem) -> bool:
    """*Previous problem*: the cursor to the language server's problem before it, round to the last."""
    found = problems(editor)
    if found:
        here = editor.position()
        _go_problem(editor, next((problem for problem in reversed(found) if problem.start < here), found[-1]))
    return True


async def on_goto_problem(editor: Any, command: GotoProblem) -> bool:
    """The cursor to the problem chosen from :func:`choose_problem`'s box, by *command*'s index."""
    found = problems(editor)
    if 0 <= command.index < len(found):
        editor.go_to(found[command.index].start, focus=False)
    return True


async def on_show_problems(editor: Any, command: ShowProblems) -> bool:
    """*Show problems*: every problem in a box (:func:`choose_problem`), when there are any."""
    if problems(editor):
        editor.spawn(choose_problem(editor))
    return True


async def choose_problem(editor: Any) -> None:
    """Every problem in a box -- as many as the screen holds, from the
    cursor's on -- the cursor at the one chosen."""
    from navml.widgets.menu.popup_menu import PopupMenu
    from navml.widgets.menu.sub_menu import SubMenu

    app = editor.application
    found = problems(editor)
    if app is None or not found:
        return
    room = max(1, app.root.height - 4)
    here = editor.position()
    first = next((n for n, problem in enumerate(found) if problem.start.line >= here.line), 0)
    order = list(range(first, len(found))) + list(range(first))
    if len(order) > room:
        order = sorted(order[:room])
    menu = SubMenu()
    marks = {"error": "E", "warning": "W", "information": "I", "hint": "H"}
    for index in order:
        problem = found[index]
        text = f"{marks[problem.kind]} {editor.mark_text(problem)}".replace("~", "")
        if len(text) > MESSAGE_WIDTH:
            text = text[:MESSAGE_WIDTH - 1] + "…"
        menu.add_item(text, GotoProblem(index=index))
    window = editor.parent
    if window is None:
        return
    width, height = PopupMenu.measure(menu, app, editor, tr("Problems"))
    ox, oy = window.offset()
    x = ox + window.x + max(0, (window.width - width) // 2)
    y = oy + window.y + max(0, (window.height - height) // 2)
    current = next((n for n, index in enumerate(order) if index == first), 0)
    chosen = await PopupMenu(menu, x, y, current=current, behind=editor, title=tr("Problems")).execute(app)
    if chosen is not None and isinstance(chosen.command, GotoProblem):
        await editor.emit(chosen.command)
        editor.focus()
