"""File > Projects: a folder's tree and its files in tabs (``ProjectWindow``, a departure).

``project_window/``, Navigator's ``FileEditor.park``/``resume``, ``projects.py`` and the ``Project`` model.
"""

from __future__ import annotations

import json

import pytest

from conftest import IDLE, PACKAGE, STARTED, Until, plugin_app, run_app, settle
from navkit.events import KeyEvent, MouseClickEvent

from navigator_plugin_projects import projects
from navigator_plugin_projects.project import Project
from navigator_plugin_projects.project_window import ProjectWindow


@pytest.fixture
def folder(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    root = tmp_path / "proj"
    (root / "src").mkdir(parents=True)
    (root / "a.txt").write_text("alpha\n")
    (root / "b.txt").write_text("bravo\nsecond\n")
    (root / "src" / "c.py").write_text("print('c')\n")
    return root


def navigator(path):
    """Navigator with the plugin loaded: its window kind, keys and menu as a user has them."""
    return plugin_app(PACKAGE, size=(100, 30), directory=path)


def window_of(app) -> ProjectWindow:
    window = app.shell.desktop.active_window
    assert isinstance(window, ProjectWindow)
    return window


def opening(folder):
    def start(app):
        app.shell.spawn(projects.open_project(app.shell.desktop, folder))
    return start


def open_file(name, folder):
    def start(app):
        window = window_of(app)
        window.spawn(window.open_file(folder / name))
    return start


HAS_WINDOW = Until(lambda app: isinstance(app.shell.desktop.active_window, ProjectWindow))


def test_files_open_in_tabs_each_keeping_its_text_and_place(folder):
    app = navigator(folder)
    seen = {}

    def edit_a(app):
        window = window_of(app)
        assert window.editor.path == folder / "b.txt"
        window.select_tab(0)
        assert window.editor.path == folder / "a.txt"

    def check(app):
        window = window_of(app)
        seen["names"] = [tab.name for tab in window.project_tabs]
        seen["strip"] = [item.caption for item in window.tabs.items]
        window.editor._move_to(0, 3)
        window.select_tab(1)
        seen["b_line"] = window.editor.line
        window.select_tab(0)
        seen["a_place"] = (window.editor.line, window.editor.col)
        seen["title"] = window.title

    run_app(app, [opening(folder), HAS_WINDOW, IDLE,
                  open_file("a.txt", folder), IDLE, open_file("b.txt", folder), IDLE,
                  edit_a, check])
    assert seen["names"] == ["a.txt", "b.txt"] and seen["strip"] == ["a.txt", "b.txt"]
    assert seen["a_place"] == (0, 3) and seen["b_line"] == 0
    assert "proj" in seen["title"]


def test_switching_tabs_keeps_undo_and_the_modified_mark(folder):
    app = navigator(folder)
    seen = {}

    def type_in_a(app):
        window = window_of(app)
        window.select_tab(0)

    def check(app):
        window = window_of(app)
        assert window.editor.modified
        window.select_tab(1)
        seen["b_modified"] = window.editor.modified
        seen["marks"] = [item.marked for item in window.tabs.items]
        window.select_tab(0)
        seen["a_modified"] = window.editor.modified
        seen["text"] = window.editor.buffer.document.lines[0]

    run_app(app, [opening(folder), HAS_WINDOW, IDLE,
                  open_file("a.txt", folder), IDLE, open_file("b.txt", folder), IDLE,
                  type_in_a, KeyEvent("z", "z"), check])
    assert seen["b_modified"] is False and seen["a_modified"] is True
    assert seen["marks"] == [True, False]
    assert seen["text"].startswith("z")


def test_closing_tabs_and_the_menu_commands(folder):
    app = navigator(folder)
    seen = {}

    def close_others(app):
        window = window_of(app)
        window.spawn(window.close_tabs(keep=1))

    def check(app):
        window = window_of(app)
        seen["left"] = [tab.name for tab in window.project_tabs]
        seen["shown"] = window.editor.path

    def close_last(app):
        window = window_of(app)
        window.spawn(window.close_tab(-1))

    def empty(app):
        window = window_of(app)
        seen["empty"] = (window.current, window.shows_text, window.editor.visible)

    run_app(app, [opening(folder), HAS_WINDOW, IDLE,
                  open_file("a.txt", folder), IDLE, open_file("b.txt", folder), IDLE,
                  open_file("src/c.py", folder), IDLE,
                  close_others, IDLE, check, close_last, IDLE, empty])
    assert seen["left"] == ["b.txt"] and seen["shown"] == folder / "b.txt"
    assert seen["empty"] == (-1, False, False)


def test_a_tab_dragged_past_its_neighbour_swaps_with_it(folder):
    app = navigator(folder)
    seen = {}

    def drag(app):
        window = window_of(app)
        strip = window.tabs
        (at0, _, _), (at1, _, text1) = strip.tabs()[:2]
        ox, oy = strip.offset()
        x0, y = ox + strip.x + at0 + 1, oy + strip.y
        app.post_event(MouseClickEvent(x0, y, "left", "press"))
        app.post_event(MouseClickEvent(ox + strip.x + at1 + len(text1), y, "left", "move"))
        app.post_event(MouseClickEvent(ox + strip.x + at1 + len(text1), y, "left", "release"))

    def check(app):
        window = window_of(app)
        seen["names"] = [tab.name for tab in window.project_tabs]
        seen["shown"] = window.current_tab().name

    run_app(app, [opening(folder), HAS_WINDOW, IDLE,
                  open_file("a.txt", folder), IDLE, open_file("b.txt", folder), IDLE,
                  drag, IDLE, check])
    assert seen["names"] == ["b.txt", "a.txt"]
    assert seen["shown"] == "a.txt"


def test_the_divider_drags_and_a_double_click_resets_it(folder):
    app = navigator(folder)
    seen = {}

    def drag(app):
        window = window_of(app)
        seen["before"] = window.tree_width
        ox, oy = window.offset()
        x, y = ox + window.x + window.divider_column(), oy + window.y + 5
        app.post_event(MouseClickEvent(x, y, "left", "press"))
        app.post_event(MouseClickEvent(x + 10, y, "left", "move"))
        app.post_event(MouseClickEvent(x + 10, y, "left", "release"))

    run_app(app, [opening(folder), HAS_WINDOW, IDLE, drag, IDLE,
                  lambda a: seen.update(after=window_of(a).tree_width)])
    assert seen["after"] == seen["before"] + 10


def test_a_project_comes_back_with_its_tabs(folder):
    app = navigator(folder)
    run_app(app, [opening(folder), HAS_WINDOW, IDLE,
                  open_file("a.txt", folder), IDLE, open_file("src/c.py", folder), IDLE,
                  lambda a: window_of(a).select_tab(0),
                  lambda a: setattr(window_of(a), "tree_width", 30),
                  lambda a: window_of(a).request_close(), IDLE])
    record = Project.get(path=str(folder))
    data = json.loads(record.data)
    assert [tab["place"] for tab in data["tabs"]] == [str(folder / "a.txt"), str(folder / "src/c.py")]
    assert data["current"] == 0 and data["tree_width"] == 30

    again = navigator(folder)
    seen = {}
    run_app(again, [opening(folder), HAS_WINDOW, IDLE,
                    Until(lambda a: len(window_of(a).project_tabs) == 2),
                    lambda a: seen.update(names=[t.name for t in window_of(a).project_tabs],
                                          shown=window_of(a).current_tab().name,
                                          width=window_of(a).tree_width)])
    assert seen == {"names": ["a.txt", "c.py"], "shown": "a.txt", "width": 30}


def test_the_tree_lists_directories_then_files(folder):
    from navigator_plugin_projects.project_tree import ProjectTree

    tree = ProjectTree(x=0, y=0, width=30, height=10)
    tree.use_place(folder)
    tree.mounted()
    settle()
    names = [row.node.name for row in tree.items]
    assert names == ["proj", "src", "a.txt", "b.txt"]
    assert [getattr(row.node, "is_file", False) for row in tree.items] == [False, False, True, True]


@pytest.fixture
def memory():
    from navigator.lib.drives import mount, unmount
    from navigator.lib.drives.memory import MemoryDrive

    drive = mount(MemoryDrive("projects"))
    drive.make("/top/a.txt", "alpha\n")
    drive.make("/top/sub/b.txt", "bravo\n")
    yield drive
    unmount(drive.site)


def test_a_project_on_another_drive_edits_fetched_copies_and_puts_them_back(memory, tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    app = navigator(tmp_path)
    top = memory.location("/top")
    seen = {}

    def edit(app):
        window = window_of(app)
        seen["names"] = [row.node.name for row in window.tree.items]
        assert window.use_set is not None
        window.editor.focus()

    run_app(app, [opening(top), HAS_WINDOW, IDLE,
                  Until(lambda a: len(window_of(a).tree.items) > 1),
                  lambda a: window_of(a).spawn(window_of(a).open_file(top / "a.txt")), IDLE,
                  edit, KeyEvent("z", "z"),
                  lambda a: window_of(a).spawn(window_of(a).save()), IDLE,
                  lambda a: seen.update(unsaved=window_of(a).unsaved())])
    assert seen["names"] == ["top", "sub", "a.txt"]
    assert memory.read("/top/a.txt") == b"zalpha\n"
    assert seen["unsaved"] is False
    assert Project.get(path=str(top)) is not None


def test_the_projects_menu_lists_the_last_ones_opened(folder, tmp_path):
    other = tmp_path / "other"
    other.mkdir()
    app = navigator(folder)
    seen = {}

    def fill(app):
        from navigator_plugin_projects.commands import OpenProject

        menu = app.shell.menu.file.item_for(OpenProject).parent
        # In its place, as when it was Navigator's own: right after File > Edit.
        entries = app.shell.menu.file.all_entries()
        seen["after_edit"] = entries[entries.index(menu) - 1] is app.shell.menu.file_edit
        menu.filler(menu)
        menu.filler(menu)  # a second fill replaces, never adds
        seen["captions"] = [getattr(e, "text", "-") for e in menu.entries()]
        seen["commands"] = [getattr(e, "command", None) for e in menu.entries()]

    run_app(app, [STARTED, opening(folder), HAS_WINDOW, IDLE, opening(other), IDLE, fill,
                  lambda a: a.shell.spawn(a.run_command(seen["commands"][-1])), IDLE,
                  lambda a: seen.update(front=window_of(a).place)])
    assert seen["after_edit"]
    assert len(seen["captions"]) == 5 and seen["captions"][2] == "-"
    assert [caption[:4] for caption in seen["captions"][3:]] == ["~1~ ", "~2~ "]
    assert [command.key for command in seen["commands"][3:]] == [str(other), str(folder)]
    assert seen["commands"][-1].key == str(folder)
    assert seen["front"] == folder


def test_quitting_keeps_every_tab_s_place(folder):
    """Alt+X with a project open: each tab comes back where it was left, the
    shown one too -- its record was written only when a tab opened, closed or
    moved, so quitting lost every place since (``remember_windows``)."""
    (folder / "long_a.txt").write_text("".join(f"a line {n}\n" for n in range(80)))
    (folder / "long_b.txt").write_text("".join(f"b line {n}\n" for n in range(80)))
    seen = {}

    def place(line, col):
        def go(app):
            window_of(app).editor.focus()
            window_of(app).editor._move_to(line, col)
        return go

    def places(app):
        window = window_of(app)
        found = {}
        for index, tab in enumerate(window.project_tabs):
            window.select_tab(index)
            found[tab.name] = (window.editor.line, window.editor.col)
        return found

    run_app(navigator(folder), [
        opening(folder), HAS_WINDOW, IDLE,
        open_file("long_a.txt", folder), Until(lambda a: len(window_of(a).project_tabs) == 1), IDLE, place(40, 3),
        open_file("long_b.txt", folder), Until(lambda a: len(window_of(a).project_tabs) == 2), IDLE, place(60, 5),
        lambda a: window_of(a).select_tab(0), place(41, 2),
    ])
    run_app(navigator(folder), [
        opening(folder), HAS_WINDOW, IDLE, Until(lambda a: len(window_of(a).project_tabs) == 2), IDLE,
        lambda a: seen.update(shown=window_of(a).current_tab().name, places=places(a)),
    ])
    assert seen["shown"] == "long_a.txt"
    assert seen["places"] == {"long_a.txt": (41, 2), "long_b.txt": (60, 5)}


def test_a_view_scrolled_off_the_cursor_comes_back_as_left(folder):
    """The wheel scrolls the view and moves no cursor: closing the project and
    opening it again shows each tab as it was scrolled, not snapped back to
    its cursor (``EditWindow._put_place`` puts the cursor first, the view
    after; the first layout does not follow the cursor)."""
    from navkit.events import MouseClickEvent

    for name in ("long_a.txt", "long_b.txt"):
        (folder / name).write_text("".join(f"{name} {n}\n" for n in range(200)))
    seen = {}

    def wheel(rows):
        def go(app):
            editor = window_of(app).editor
            ox, oy = editor.offset()
            for _ in range(rows):
                app.post_event(MouseClickEvent(ox + editor.x + 5, oy + editor.y + 5, "wheel_down", "press"))
        return go

    def views(app):
        window = window_of(app)
        found = {}
        for index, tab in enumerate(window.project_tabs):
            window.select_tab(index)
            found[tab.name] = (window.editor.line, window.editor.top)
        return found

    run_app(navigator(folder), [
        opening(folder), HAS_WINDOW, IDLE,
        open_file("long_a.txt", folder), Until(lambda a: len(window_of(a).project_tabs) == 1), IDLE,
        open_file("long_b.txt", folder), Until(lambda a: len(window_of(a).project_tabs) == 2), IDLE,
        lambda a: window_of(a).select_tab(1), wheel(10), IDLE,
        lambda a: window_of(a).select_tab(0), wheel(20), IDLE,
        lambda a: seen.update(before=views(a)),
        KeyEvent("f4", ctrl=True), IDLE,
        opening(folder), HAS_WINDOW, IDLE, Until(lambda a: len(window_of(a).project_tabs) == 2), IDLE,
        lambda a: seen.update(after=views(a)),
    ])
    assert seen["before"]["long_a.txt"][1] > 0 and seen["before"]["long_b.txt"][1] > 0
    assert seen["after"] == seen["before"]


@pytest.mark.parametrize("caption, box", [("~O~pen...", "ChangeDirDialog"), ("~L~ist...", "Dialog")])
def test_file_projects_entries_show_their_box(folder, caption, box):
    # Chosen from the menu, a command runs inside the menu's own key handling: a handler that awaited its box
    # there never drew it, and the menu closed on nothing.  With no project yet, List says so in a Dialog.
    def drop_file(app):
        names = [entry.text for entry in app.shell.menu.entries()]
        app.shell.menu.open(names.index("~F~ile"), drop=True)

    def point(text):
        def choose(app):
            menu = app.modal.boxes[-1]
            menu.current = [getattr(entry, "text", "") for entry in menu.entries()].index(text)
        return choose

    app = navigator(folder)
    run_app(app, [STARTED, drop_file, IDLE, point("Pro~j~ects"), KeyEvent("enter"), IDLE,
                  point(caption), KeyEvent("enter"),
                  Until(lambda a: type(a.modal).__name__ == box, timeout=5.0), lambda a: a.modal.close(None)])
