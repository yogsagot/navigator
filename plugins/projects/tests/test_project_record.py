"""What Navigator keeps of a project through the plugin's seams: the saved desktop's window kind, Options >
Startup's *Clear History* (``history.cleared``), and the records Navigator kept before Projects was a plugin."""

from __future__ import annotations

import json

import pytest

from conftest import IDLE, PACKAGE, STARTED, Until, plugin_app, run_app
from navkit.database import DATABASE

from navigator_plugin_projects import adopt_navigator_records, projects
from navigator_plugin_projects.project import Project
from navigator_plugin_projects.project_window import ProjectWindow


@pytest.fixture
def folder(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    root = tmp_path / "proj"
    root.mkdir()
    (root / "a.txt").write_text("alpha\n")
    return root


def navigator(path):
    return plugin_app(PACKAGE, size=(100, 30), directory=path)


HAS_WINDOW = Until(lambda app: isinstance(app.shell.desktop.active_window, ProjectWindow))


def test_the_saved_desktop_keeps_a_project_as_the_plugins_kind_and_brings_it_back(folder):
    from navigator.lib.config import desktop_state

    seen = {}

    def opened(app):
        window = app.shell.desktop.active_window
        window.spawn(window.open_file(folder / "a.txt"))

    def kept(app):
        seen["data"] = desktop_state.snapshot(app.shell.desktop)

    def closed(app):
        for window in list(app.shell.desktop.windows()):
            if isinstance(window, ProjectWindow):
                app.shell.desktop.close_window(window)

    def restore(app):
        app.shell.spawn(desktop_state.restore(app.shell.desktop, seen["data"]))

    run_app(navigator(folder), [
        STARTED, lambda a: a.shell.spawn(projects.open_project(a.shell.desktop, folder)), HAS_WINDOW, IDLE,
        opened, Until(lambda a: a.shell.desktop.active_window.project_tabs), IDLE, kept, closed, IDLE, restore,
        HAS_WINDOW, Until(lambda a: a.shell.desktop.active_window.project_tabs), IDLE,
        lambda a: seen.update(tabs=[tab.name for tab in a.shell.desktop.active_window.project_tabs],
                              place=a.shell.desktop.active_window.place)])
    entries = [entry for entry in seen["data"]["windows"] if entry.get("kind") != "manager"]
    # Kept as a project -- a ProjectWindow is an EditWindow, but not kept as an editor.
    assert [entry["kind"] for entry in entries] == ["plugin_projects_project"]
    assert entries[0]["plugin"] == {"place": str(folder)}
    assert json.loads(json.dumps(seen["data"])) == seen["data"]
    assert seen["tabs"] == ["a.txt"] and seen["place"] == folder


def test_clear_histories_empties_the_unpinned_projects(folder, tmp_path):
    from navigator.__main__ import clear_histories

    other = tmp_path / "other"
    other.mkdir()
    seen = {}

    def clear(app):
        Project.where(path=projects.key_of(other)).update(pinned=True)
        clear_histories()

    run_app(navigator(folder), [
        STARTED, lambda a: a.shell.spawn(projects.open_project(a.shell.desktop, folder)), HAS_WINDOW, IDLE,
        lambda a: a.shell.spawn(projects.open_project(a.shell.desktop, other)), IDLE,
        lambda a: seen.update(before=sorted(record.path for record in Project.all())), clear, IDLE,
        lambda a: seen.update(after=[record.path for record in Project.all()])])
    assert seen["before"] == sorted([str(folder), str(other)])
    assert seen["after"] == [str(other)]  # the pinned one stays


def test_the_projects_navigator_kept_are_adopted_once(folder):
    """Before 2026-12-10 the records were Navigator's own ``projects`` table: the plugin copies them into its
    own while that is empty, and leaves Navigator's table as it was."""
    from navigator.testing import Sandbox  # noqa: F401 -- the autouse sandbox has the database open

    DATABASE.execute("CREATE TABLE projects (id INTEGER PRIMARY KEY, path TEXT, pinned INTEGER, seq INTEGER, "
                     "used REAL, data TEXT)")
    DATABASE.execute("INSERT INTO projects (path, pinned, seq, used, data) VALUES (?, 1, 7, 1.5, ?)",
                     (str(folder), json.dumps({"version": 1, "tabs": []})))
    adopt_navigator_records()
    records = Project.all()
    assert [(r.path, r.pinned, r.seq, r.used) for r in records] == [(str(folder), True, 7, 1.5)]
    # Once: a second call (the plugin's next start) finds its own table filled and copies nothing.
    DATABASE.execute("INSERT INTO projects (path, pinned, seq, used, data) VALUES ('/elsewhere', 0, 8, 0, '')")
    adopt_navigator_records()
    assert len(Project.all()) == 1
    assert DATABASE.execute("SELECT COUNT(*) FROM projects").fetchone()[0] == 2
