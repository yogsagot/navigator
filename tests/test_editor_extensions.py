"""The editor's extension API (not DN's): ``navigator.lib.editor.extensions``, ``FileEditor``'s
services for it, ``navkit.commands.extend_class`` and the plugin ``Host``'s calls over them.
"""

from __future__ import annotations

import pytest

from conftest import IDLE, FakeTerminal, Until, run_app
from navkit import commands
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.__main__ import Navigator
from navigator.lib.config.file_history import open_editor
from navigator.lib.editor import extensions
from navigator.lib.editor.buffer import EditBuffer
from navigator.lib.editor.document import Document, Pos
from navigator.lib.editor.extensions import EditorExtension, Mark, TextChange
from navigator.settings import SETTINGS
from navigator.widgets.editor.file_editor.file_editor import FileEditor


class Recorder(EditorExtension):
    """Every call it hears, in :data:`HEARD`; its marks are :data:`MARKS`."""

    def opened(self, editor):
        HEARD.append(("opened", self.path.name if self.path else None))

    def closed(self):
        HEARD.append(("closed",))

    def changed(self, change):
        HEARD.append(("changed", change))

    def typed(self, editor, char):
        HEARD.append(("typed", char))

    def saved(self, editor):
        HEARD.append(("saved",))

    def marks(self):
        return MARKS


HEARD: list[tuple] = []
MARKS: list[Mark] = []


@pytest.fixture(autouse=True)
def _recorder(monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    SETTINGS.editor.language_servers = False
    HEARD.clear()
    MARKS.clear()
    extensions.register("recorder", Recorder)
    yield
    extensions.unregister("recorder")


def navigator(path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(100, 30))


def editing(path):
    return lambda app: app.shell.spawn(open_editor(app.shell.desktop, path))


def editor(app) -> FileEditor:
    return app.shell.desktop.active_window.editor


OPEN = Until(lambda app: getattr(app.shell.desktop.active_window, "editor", None) is not None
             and editor(app).extension("recorder") is not None, timeout=5.0)


# -- the model: a buffer tells its extensions -----------------------------------------------------


def test_every_edit_undo_and_redo_is_told_with_its_text():
    buffer = EditBuffer(Document.from_bytes(b"one\ntwo\n"))
    buffer.extensions["recorder"] = Recorder(buffer, None)
    buffer.begin((0, 0))
    buffer.insert(Pos(0, 3), "!\nnew")
    buffer.end()
    buffer.begin((0, 0))
    buffer.delete(Pos(0, 0), Pos(1, 1))
    buffer.end()
    buffer.undo()
    buffer.redo()
    changes = [entry[1] for entry in HEARD]
    assert changes == [
        TextChange("insert", Pos(0, 3), Pos(1, 3), "!\nnew"),
        TextChange("delete", Pos(0, 0), Pos(1, 1), "one!\nn"),
        TextChange("insert", Pos(0, 0), Pos(1, 1), "one!\nn"),
        TextChange("delete", Pos(0, 0), Pos(1, 1), "one!\nn"),
    ]


def test_an_extension_that_raises_is_reported_and_the_rest_still_hear(monkeypatch):
    reported = []
    monkeypatch.setattr(HOOKS, "report", lambda error, where="": reported.append(where))

    class Broken(EditorExtension):
        def changed(self, change):
            raise RuntimeError("no")

    buffer = EditBuffer(Document.from_bytes(b"x\n"))
    buffer.extensions["broken"] = Broken(buffer, None)
    buffer.extensions["recorder"] = Recorder(buffer, None)
    buffer.insert(Pos(0, 0), "a")
    assert reported and "changed" in reported[0]
    assert [entry[0] for entry in HEARD] == ["changed"]


def test_a_mark_covers_its_range_and_an_empty_one_its_character():
    assert Mark(Pos(0, 1), Pos(1, 2), "error", "two lines").covers(1, 0, 5)
    eol = Mark(Pos(0, 9), Pos(0, 9), "hint", "at the end")
    assert eol.covers(0, 2, 3) and not eol.covers(0, 1, 3)
    assert [extensions.rank(Mark(Pos(0, 0), Pos(0, 0), kind, "")) for kind in extensions.SEVERITIES] == [0, 1, 2, 3]


def test_a_name_is_registered_once():
    with pytest.raises(ValueError):
        extensions.register("recorder", Recorder)
    with pytest.raises(TypeError):
        extensions.register("other", object)  # type: ignore[arg-type]


# -- in the editor ----------------------------------------------------------------------------------


def test_made_for_a_text_told_of_typing_and_saving_and_dropped_with_the_window(tmp_path):
    (tmp_path / "a.txt").write_text("hello\n")
    app = navigator(tmp_path)
    seen = {}
    opened, closed = [], []
    HOOKS.on("editor.opened", lambda call: opened.append(call.data["path"].name), owner="test")
    HOOKS.on("editor.closed", lambda call: closed.append(call.data["path"].name), owner="test")
    try:
        run_app(app, [editing(tmp_path / "a.txt"), IDLE, OPEN,
                      lambda a: editor(a).focus(),
                      KeyEvent("x", "x"),
                      KeyEvent("f2"), Until(lambda a: ("saved",) in HEARD, timeout=5.0),
                      lambda a: seen.update(text=(tmp_path / "a.txt").read_text()),
                      KeyEvent("escape"), IDLE])
    finally:
        HOOKS.remove_owner("test")
    kinds = [entry[0] for entry in HEARD]
    assert kinds[0] == "opened" and HEARD[0][1] == "a.txt"
    assert ("typed", "x") in HEARD
    assert next(entry[1] for entry in HEARD if entry[0] == "changed") == TextChange("insert", Pos(0, 0), Pos(0, 1), "x")
    assert kinds[-1] == "closed"
    assert seen["text"] == "xhello\n"
    assert opened == ["a.txt"] and closed == ["a.txt"]


def test_one_for_a_text_shared_by_its_views(tmp_path):
    (tmp_path / "a.txt").write_text("hello\n")
    app = navigator(tmp_path)
    seen = {}

    def new_view(app):
        from navigator.commands import NewView

        app.spawn(app.run_command(NewView(), editor(app)))

    def windows(app):
        return [w for w in app.shell.desktop.windows() if getattr(w, "editor", None) is not None]

    run_app(app, [editing(tmp_path / "a.txt"), IDLE, OPEN,
                  new_view, Until(lambda a: len(windows(a)) == 2, timeout=5.0),
                  lambda a: seen.update(one=windows(a)[0].editor.extension("recorder")
                                        is windows(a)[1].editor.extension("recorder"))])
    assert seen["one"] is True
    assert [entry[0] for entry in HEARD].count("opened") == 1


def test_wants_no_makes_none(tmp_path):
    class Choosy(Recorder):
        @classmethod
        def wants(cls, editor):
            return editor.path is not None and editor.path.suffix == ".py"

    extensions.unregister("recorder")
    extensions.register("recorder", Choosy)
    (tmp_path / "a.txt").write_text("hello\n")
    app = navigator(tmp_path)
    seen = {}
    run_app(app, [editing(tmp_path / "a.txt"), IDLE,
                  Until(lambda a: getattr(a.shell.desktop.active_window, "editor", None) is not None, timeout=5.0),
                  lambda a: seen.update(found=editor(a).extension("recorder"))])
    assert seen["found"] is None and not HEARD


def test_marks_are_underlined_marked_in_the_gutter_and_said_over(tmp_path):
    SETTINGS.editor.line_numbers = True
    (tmp_path / "a.txt").write_text("one\nbad word\nthree\n")
    MARKS.append(Mark(Pos(1, 4), Pos(1, 8), "warning", "a word", "rec"))
    app = navigator(tmp_path)
    seen = {}

    def look(app):
        ed = editor(app)
        ed.extension("recorder").refresh()

    def read(app):
        ed = editor(app)
        ox, oy = ed.offset()
        seen["word"] = app._front.get(ox + ed.x + 4, oy + ed.y + 1)
        seen["bad"] = app._front.get(ox + ed.x, oy + ed.y + 1)
        gutter = app.shell.desktop.active_window.gutter
        gx, gy = gutter.offset()
        seen["gutter"] = app._front.get(gx + gutter.x + gutter.width - 1, gy + gutter.y + 1)[0]
        seen["tooltip"] = ed.tooltip_at(5, 1)
        seen["at"] = ed.mark_at(1, 5)

    try:
        run_app(app, [editing(tmp_path / "a.txt"), IDLE, OPEN, look, IDLE, read])
    finally:
        SETTINGS.editor.line_numbers = False
    assert seen["word"][0] == "w" and seen["word"][1].underline
    assert not seen["bad"][1].underline
    assert seen["gutter"] in ("●", "!")
    assert seen["tooltip"] == "2:5 a word (rec)"
    assert seen["at"] is MARKS[0]


def test_replace_is_one_undo_step_and_carries_the_cursor(tmp_path):
    (tmp_path / "a.txt").write_text("alpha beta\ngamma\n")
    app = navigator(tmp_path)
    seen = {}

    def edit(app):
        ed = editor(app)
        ed.go_to(Pos(1, 2))
        ed.replace([(Pos(0, 0), Pos(0, 5), "A"), (Pos(1, 0), Pos(1, 0), "> ")])
        seen["lines"] = ed.document.lines[:2]
        seen["at"] = ed.position()

    run_app(app, [editing(tmp_path / "a.txt"), IDLE, OPEN, edit,
                  KeyEvent("z", ctrl=True), lambda a: seen.update(undone=editor(a).document.lines[:2])])
    assert seen["lines"] == ["A beta", "> gamma"]
    assert seen["at"] == Pos(1, 4)
    assert seen["undone"] == ["alpha beta", "gamma"]


def test_show_beside_is_the_tooltip_at_the_cursor_until_it_moves(tmp_path):
    (tmp_path / "a.txt").write_text("alpha\n")
    app = navigator(tmp_path)
    seen = {}

    def show(app):
        ed = editor(app)
        ed.focus()
        ed.show_beside("said")
        x, y = ed.cursor_position()
        seen["here"] = ed.tooltip_at(x, y)

    run_app(app, [editing(tmp_path / "a.txt"), IDLE, OPEN, show, KeyEvent("right"),
                  lambda a: seen.update(moved=editor(a).beside_here())])
    assert seen == {"here": "said", "moved": ""}


# -- commands given to a class --------------------------------------------------------------------


class Shout(Command):
    """A test's command."""


def test_a_class_runs_a_command_given_to_it_greyed_and_ticked_by_its_answers(tmp_path):
    (tmp_path / "a.txt").write_text("alpha\n")
    ran, state = [], {"on": False, "why": "not yet"}

    async def shout(editor, command):
        ran.append(editor.path.name)

    commands.extend_class(FileEditor, Shout, shout, refusal=lambda e, c: state["why"],
                          checks=lambda e, c: state["on"], owner="test")
    try:
        with pytest.raises(ValueError):
            commands.extend_class(FileEditor, Shout, shout)
        app = navigator(tmp_path)
        seen = {}

        def ask(key):
            def look(app):
                ed = editor(app)
                seen[key] = (app.command_enabled(Shout(), ed), ed.refusal(Shout()), ed.checks(Shout()))
            return look

        def allow(app):
            state.update(on=True, why="")

        run_app(app, [editing(tmp_path / "a.txt"), IDLE, OPEN, ask("before"), allow, ask("after"),
                      lambda a: a.shell.spawn(editor(a).emit(Shout())), IDLE])
    finally:
        assert commands.unextend_class(FileEditor, Shout, "test")
    assert seen["before"] == (False, "not yet", False)
    assert seen["after"] == (True, "", True)
    assert ran == ["a.txt"]
    assert getattr(FileEditor, Shout.handler, None) is None


def test_a_handler_given_to_a_class_must_be_async():
    def plain(editor, command):
        return True

    with pytest.raises(TypeError):
        commands.extend_class(FileEditor, Shout, plain)  # type: ignore[arg-type]


# -- the plugin host ------------------------------------------------------------------------------------


def test_the_host_names_and_takes_back_what_it_registered():
    from navigator.lib.plugins import Host

    host = Host("demo")

    async def shout(editor, command):
        return True

    name = host.register_editor_extension("rec", Recorder)
    host.register_widget_command(FileEditor, Shout, shout)
    assert name == "plugin_demo_rec" and extensions.EXTENSIONS[name] is Recorder
    assert getattr(FileEditor, Shout.handler, None) is not None
    host.close()
    assert name not in extensions.EXTENSIONS
    assert getattr(FileEditor, Shout.handler, None) is None
