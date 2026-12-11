"""A project's editor: what Navigator's editor does in a window that keeps its files together.

A pane beside the text (the preview plugin's *Split preview*) kept per tab, and another file asked for from
the editor -- what the lsp plugin's go-to-definition and rename do -- opening in a tab of the same window
(``FileEditor.editor_for`` reads the window's ``keeps_files``).  No plugin's tests here use another plugin.
"""

from __future__ import annotations

import pytest

from conftest import IDLE, PACKAGE, Until, plugin_app, run_app
from navkit.events import KeyEvent

from navigator.lib.editor.document import Pos
from navigator_plugin_projects import projects

NOTES = "# Notes\n\nSome **bold** text.\n\n" + "".join(f"Paragraph {n}.\n\n" for n in range(60)) + "## End\n"


def navigator(path):
    return plugin_app(PACKAGE, size=(100, 30), directory=path)


def active(app):
    return app.shell.desktop.active_window


def editor(app):
    return active(app).editor


# -- Split preview ---------------------------------------------------------------------------


@pytest.fixture
def notes(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "notes.md").write_text(NOTES)
    (tmp_path / "plain.txt").write_text("nothing to render\n")
    return tmp_path


def test_in_a_project_each_tab_keeps_its_own_pane(notes):
    # A pane of the test's own: the preview plugin's is another plugin's.
    from navkit.widget import Widget

    from navigator.lib.plugins import Host

    host = Host("pane_test")
    pane = host.register_editor_pane(
        "", lambda window: Widget(), refusal=lambda editor: "" if editor.path.suffix == ".md" else "Markdown only")
    app = navigator(notes)
    seen = {}

    def open_two(app):
        w = active(app)
        w.spawn(w.open_file(notes / "notes.md"))

    def second(app):
        w = active(app)
        w.spawn(w.open_file(notes / "plain.txt"))

    def check(app):
        w = active(app)
        seen["plain"] = w.pane == pane
        w.select_tab(0)
        seen["notes"] = w.pane == pane

    try:
        run_app(app, [lambda a: a.shell.spawn(projects.open_project(a.shell.desktop, notes)),
                      Until(lambda a: hasattr(active(a), "project_tabs")), IDLE,
                      open_two, IDLE, lambda a: active(a).toggle_pane(pane),
                      second, IDLE, check])
    finally:
        host.close()
    assert seen == {"plain": False, "notes": True}


# -- another file asked for from the editor ----------------------------------------------------------
#
# What a language server's go-to-definition and rename do (the lsp plugin's): ``FileEditor.editor_for``,
# which in a window with ``keeps_files`` answers this editor, showing the file in a tab of its own.


@pytest.fixture
def code(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "lib.py").write_text("def helper(first, second):\n    return 1\n")
    (tmp_path / "main.py").write_text("from lib import helper\n\nvalue = helper()\nprint(value)\n")
    return tmp_path


def project_opened(folder, name):
    def start(app):
        app.shell.spawn(projects.open_project(app.shell.desktop, folder))
    return [start, Until(lambda a: type(a.shell.desktop.active_window).__name__ == "ProjectWindow", timeout=5.0), IDLE,
            lambda a: a.shell.desktop.active_window.spawn(a.shell.desktop.active_window.open_file(folder / name)),
            Until(lambda a: editor(a).path is not None and editor(a).path.name == name, timeout=5.0), IDLE]


def project_state(app):
    from navigator.widgets.editor.edit_window import EditWindow

    window = app.shell.desktop.active_window
    return {"tabs": [tab.name for tab in window.project_tabs], "shown": editor(app).path.name,
            "at": (editor(app).line, editor(app).col),
            "windows": sum(isinstance(w, EditWindow) for w in app.shell.desktop.windows())}


def test_in_a_project_another_file_opens_in_a_tab_of_the_same_window_and_back(code):
    app = navigator(code)
    seen = {}

    async def go(app):
        here = editor(app)
        there = await here.editor_for(code / "lib.py")
        seen["same"] = there is here
        there.go_to(Pos(0, 4))
        seen["there"] = project_state(app)
        back = await there.editor_for(code / "main.py")
        back.go_to(Pos(2, 9))
        seen["back"] = project_state(app)

    run_app(app, [*project_opened(code, "main.py"), lambda a: a.shell.spawn(go(a)),
                  Until(lambda a: "back" in seen, timeout=5.0)])
    assert seen["same"] is True
    assert seen["there"] == {"tabs": ["main.py", "lib.py"], "shown": "lib.py", "at": (0, 4), "windows": 1}
    assert seen["back"] == {"tabs": ["main.py", "lib.py"], "shown": "main.py", "at": (2, 9), "windows": 1}


def test_in_a_project_an_edit_made_through_another_tab_stays_in_it(code):
    app = navigator(code)
    seen = {}

    def texts(app):
        window = app.shell.desktop.active_window
        found = {}
        for index, tab in enumerate(window.project_tabs):
            window.select_tab(index)
            found[tab.name] = (list(editor(app).document.lines[:3]), editor(app).modified)
        return found

    async def rename(app):
        here = editor(app)
        there = await here.editor_for(code / "lib.py")
        there.replace([(Pos(0, 4), Pos(0, 10), "assist")])
        home = await there.editor_for(code / "main.py")
        home.replace([(Pos(0, 16), Pos(0, 22), "assist"), (Pos(2, 8), Pos(2, 14), "assist")])
        seen["state"] = project_state(app)
        seen["texts"] = texts(app)

    run_app(app, [*project_opened(code, "main.py"), lambda a: a.shell.spawn(rename(a)),
                  Until(lambda a: "texts" in seen, timeout=5.0)])
    assert seen["state"]["shown"] == "main.py" and seen["state"]["windows"] == 1
    assert seen["texts"]["main.py"][0] == ["from lib import assist", "", "value = assist()"]
    assert seen["texts"]["lib.py"] == (["def assist(first, second):", "    return 1", ""], True)
