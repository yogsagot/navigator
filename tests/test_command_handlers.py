"""Every handler of a command is named as navkit delivers it.

``navkit.events.handler_name`` puts an underscore before each capital, so
``EditHGL`` goes to ``on_edit_h_g_l``: a handler named ``on_edit_hgl`` is
never called and its menu entry is greyed -- which is how *Highlight file
edit* went unnoticed, its test calling the method directly.  A handler for a
named child's event (``on_<id>_<event>``) is the generator's and is left be.
"""

from __future__ import annotations

import ast
from pathlib import Path

from navkit.commands import Command
from navkit.events import handler_name

ROOT = Path(__file__).resolve().parent.parent


def _commands() -> set[str]:
    import navigator.__main__  # noqa: F401 -- imports the widgets and their commands

    found, pending = set(), [Command]
    while pending:
        cls = pending.pop()
        for sub in cls.__subclasses__():
            found.add(sub.__name__)
            pending.append(sub)
    return found


def test_every_command_handler_has_the_name_navkit_delivers_to():
    commands = _commands()
    wrong = []
    for package in ("navkit", "navml", "navigator"):
        for path in sorted((ROOT / package).rglob("*.py")):
            if path.name.endswith("_nml.py"):
                continue
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if not isinstance(node, ast.AsyncFunctionDef) or not node.name.startswith("on_"):
                    continue
                if len(node.args.args) < 2 or not isinstance(node.args.args[1].annotation, ast.Name):
                    continue
                event = node.args.args[1].annotation.id
                if event not in commands:
                    continue
                want = handler_name(event)
                if node.name != want and not node.name.endswith("_" + want[3:]):
                    wrong.append(f"{path.relative_to(ROOT)}:{node.lineno}: {node.name} for {event} (wants {want})")
    assert wrong == []


def test_the_association_file_entries_are_answered(tmp_path, monkeypatch):
    """Options > Highlight file edit and Macro file edit, through the
    application as the menu runs them, not by calling the method."""
    from conftest import FakeTerminal, run_app

    from navigator.__main__ import Navigator
    from navigator.widgets.shell.commands import EditHGL, EditMacros

    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(100, 30))
    seen = {}
    run_app(app, [lambda a: seen.update(hgl=a.command_enabled(EditHGL(), a.shell),
                                        macros=a.command_enabled(EditMacros(), a.shell))])
    assert seen == {"hgl": True, "macros": True}
