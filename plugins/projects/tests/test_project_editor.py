"""A project's editor: what Navigator's editor does in a window that keeps its files together.

A pane beside the text (the preview plugin's *Split preview*) kept per tab, and the language server's
go-to-definition and rename opening the other files in tabs of the same window (``FileEditor.editor_for`` reads the window's ``keeps_files``).  The
language server is the fake one Navigator's own tests talk to (``tests/lsp_fake_server.py`` beside its suite).
"""

from __future__ import annotations

import sys

import pytest

from conftest import IDLE, PACKAGE, Until, plugin_app, run_app
from navkit.events import KeyEvent

from navigator.lib.config import associations
from navigator.lib.editor.document import Pos
from navigator.lib.editor.lsp import servers
from navigator.settings import SETTINGS
from navigator.widgets.editor.language.extension import sync_of
from navigator_plugin_projects import projects

#: Navigator's own fake language server.
FAKE = PACKAGE.parent.parent.parent / "tests" / "lsp_fake_server.py"

NOTES = "# Notes\n\nSome **bold** text.\n\n" + "".join(f"Paragraph {n}.\n\n" for n in range(60)) + "## End\n"


@pytest.fixture(autouse=True)
def _no_servers_left():
    servers.forget()
    yield
    servers.forget()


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


# -- the language server ---------------------------------------------------------------------


@pytest.fixture
def code(tmp_path, monkeypatch):
    if not FAKE.exists():
        pytest.skip("Navigator's tests/lsp_fake_server.py is not beside this checkout")
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    monkeypatch.setenv("FAKE_LSP_LOG", str(tmp_path / "lsp.log"))
    ini = associations.path_of(associations.LSP)
    ini.parent.mkdir(parents=True, exist_ok=True)
    ini.write_text(f"[*.py]\ncommand = {sys.executable} {FAKE}\nlanguage = python\n")
    SETTINGS.editor.language_servers = True
    (tmp_path / "lib.py").write_text("def helper(first, second):\n    return 1\n")
    (tmp_path / "main.py").write_text("from lib import helper\n\nvalue = helper()\nprint(value)\n")
    return tmp_path


READY = Until(lambda app: sync_of(editor(app)) is not None
              and sync_of(editor(app)).client.state == "ready", timeout=10.0)


def at(line, index):
    def put(app):
        ed = editor(app)
        ed.focus()
        ed._go(Pos(line, index))
    return put


def typed(text):
    return [KeyEvent(char, char) for char in text]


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


def test_in_a_project_f12_opens_the_definition_in_a_tab_and_goes_back(code):
    app = navigator(code)
    seen = {}
    run_app(app, [*project_opened(code, "main.py"), READY, at(2, 9),
                  KeyEvent("f12"), Until(lambda a: editor(a).path.name == "lib.py", timeout=5.0), IDLE,
                  lambda a: seen.update(there=project_state(a)),
                  KeyEvent("left", ctrl=True, alt=True), Until(lambda a: editor(a).path.name == "main.py", timeout=5.0),
                  IDLE, lambda a: seen.update(back=project_state(a))])
    assert seen["there"] == {"tabs": ["main.py", "lib.py"], "shown": "lib.py", "at": (0, 4), "windows": 1}
    assert seen["back"] == {"tabs": ["main.py", "lib.py"], "shown": "main.py", "at": (2, 9), "windows": 1}


def test_in_a_project_a_rename_changes_the_other_tabs_and_ends_where_it_began(code):
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    app = navigator(code)
    seen = {}

    def texts(app):
        window = app.shell.desktop.active_window
        found = {}
        for index, tab in enumerate(window.project_tabs):
            window.select_tab(index)
            found[tab.name] = (list(editor(app).document.lines[:3]), editor(app).modified)
        return found

    run_app(app, [*project_opened(code, "main.py"), READY, at(2, 9),
                  KeyEvent("f6", shift=True), Until(lambda a: isinstance(a.modal, EditLineDialog), timeout=5.0),
                  *typed("assist"), KeyEvent("enter"),
                  Until(lambda a: len(a.shell.desktop.active_window.project_tabs) == 2
                        and editor(a).path.name == "main.py" and "assist" in editor(a).document.lines[2],
                        timeout=5.0), IDLE,
                  lambda a: seen.update(state=project_state(a)), lambda a: seen.update(texts=texts(a))])
    assert seen["state"]["shown"] == "main.py" and seen["state"]["windows"] == 1
    assert seen["texts"]["main.py"][0] == ["from lib import assist", "", "value = assist()"]
    assert seen["texts"]["lib.py"] == (["def assist(first, second):", "    return 1", ""], True)
