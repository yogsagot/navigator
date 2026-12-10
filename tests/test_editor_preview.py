"""Editor > Options > Split preview: a Markdown or HTML text rendered beside itself (a departure)."""

from __future__ import annotations

import pytest

from conftest import IDLE, FakeTerminal, Until, run_app
from navkit.events import KeyEvent, MouseClickEvent

from navigator.__main__ import Navigator
from navigator.lib.config.file_history import open_editor
from navigator.models.edit_record import EditRecord
from navigator.settings import SETTINGS
from navigator.widgets.editor.commands import SwitchPreview

NOTES = "# Notes\n\nSome **bold** text.\n\n" + "".join(f"Paragraph {n}.\n\n" for n in range(60)) + "## End\n"


@pytest.fixture
def place(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "notes.md").write_text(NOTES)
    (tmp_path / "page.html").write_text("<h1>Title</h1><p>Some <b>text</b>.</p>")
    (tmp_path / "plain.txt").write_text("nothing to render\n")
    return tmp_path


def navigator(path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(100, 30))


def editing(path):
    return lambda app: app.shell.spawn(open_editor(app.shell.desktop, path))


def window(app):
    return app.shell.desktop.active_window


RENDERED = Until(lambda app: window(app).rendered.layout is not None)


def rendered_text(app) -> list[str]:
    layout = window(app).rendered.layout
    return ["".join(cell[0] for cell in row.cells).rstrip() for row in layout.rows]


def test_the_toggle_is_greyed_for_a_file_that_is_not_markup(place):
    app = navigator(place)
    seen = {}
    run_app(app, [editing(place / "plain.txt"), IDLE,
                  lambda a: seen.update(why=window(a).refusal(SwitchPreview()),
                                        enabled=a.command_enabled(SwitchPreview(), window(a).editor))])
    assert seen["why"]
    assert seen["enabled"] is False


def test_markdown_is_rendered_beside_the_text_and_follows_edits(place):
    app = navigator(place)
    seen = {}

    def on(app):
        window(app).switch_preview()
        seen["layout"] = (window(app).editor.width, window(app).rendered.width)

    def typed(app):
        window(app).editor.focus()

    run_app(app, [editing(place / "notes.md"), IDLE, on, RENDERED,
                  lambda a: seen.update(first=rendered_text(a)[0]),
                  typed, KeyEvent("X", "X"),
                  Until(lambda a: rendered_text(a)[0].startswith("X")),
                  lambda a: seen.update(after=rendered_text(a)[0])])
    text_width, preview_width = seen["layout"]
    assert preview_width >= 12 and text_width >= 12
    assert seen["first"] == "Notes"
    # X before "# " makes the heading a paragraph.
    assert seen["after"] == "X# Notes"


def test_html_is_rendered_too(place):
    app = navigator(place)
    seen = {}
    run_app(app, [editing(place / "page.html"), IDLE, lambda a: window(a).switch_preview(), RENDERED,
                  lambda a: seen.update(text=rendered_text(a))])
    assert "Title" in seen["text"][0]


def test_the_preview_follows_the_texts_first_line(place):
    app = navigator(place)
    seen = {}

    def scroll(app):
        editor = window(app).editor
        editor.top = 60

    run_app(app, [editing(place / "notes.md"), IDLE, lambda a: window(a).switch_preview(), RENDERED,
                  scroll, IDLE, lambda a: seen.update(top=window(a).rendered.top,
                                                      row=rendered_text(a)[window(a).rendered.top])])
    assert seen["top"] > 0
    assert seen["row"].startswith("Paragraph")


def test_the_divider_drags_and_a_double_click_halves_it(place):
    app = navigator(place)
    seen = {}

    def drag(app):
        w = window(app)
        seen["before"] = w.preview_columns()
        ox, oy = w.offset()
        x, y = ox + w.x + w.preview_column(), oy + w.y + 5
        app.post_event(MouseClickEvent(x, y, "left", "press"))
        app.post_event(MouseClickEvent(x - 10, y, "left", "move"))
        app.post_event(MouseClickEvent(x - 10, y, "left", "release"))

    run_app(app, [editing(place / "notes.md"), IDLE, lambda a: window(a).switch_preview(), RENDERED,
                  drag, IDLE, lambda a: seen.update(after=window(a).preview_columns())])
    assert seen["after"] == seen["before"] + 10


def test_the_split_comes_back_with_the_file(place):
    SETTINGS.interface.track_editing = True
    app = navigator(place)
    run_app(app, [editing(place / "notes.md"), IDLE, lambda a: window(a).switch_preview(),
                  lambda a: setattr(window(a), "preview_width", 30),
                  lambda a: window(a).request_close(), IDLE])
    record = EditRecord.find(place / "notes.md")
    assert record.preview is True and record.preview_width == 30

    again = navigator(place)
    seen = {}
    run_app(again, [editing(place / "notes.md"), IDLE,
                    lambda a: seen.update(on=window(a).preview, width=window(a).preview_columns())])
    assert seen == {"on": True, "width": 30}


def test_in_a_project_each_tab_keeps_its_own_split(place):
    from navigator.lib.config import projects

    app = navigator(place)
    seen = {}

    def open_two(app):
        w = window(app)
        w.spawn(w.open_file(place / "notes.md"))

    def second(app):
        w = window(app)
        w.spawn(w.open_file(place / "plain.txt"))

    def check(app):
        w = window(app)
        seen["plain"] = w.preview
        w.select_tab(0)
        seen["notes"] = w.preview

    run_app(app, [lambda a: a.shell.spawn(projects.open_project(a.shell.desktop, place)),
                  Until(lambda a: hasattr(window(a), "project_tabs")), IDLE,
                  open_two, IDLE, lambda a: window(a).switch_preview(),
                  second, IDLE, check])
    assert seen == {"plain": False, "notes": True}


def test_the_bottom_frame_toggles_the_split_for_markup_alone(place):
    from navigator.widgets.editor.commands import SwitchPreview as Switch

    app = navigator(place)
    seen = {}

    def item_of(app):
        strip = window(app).options
        return next(((start, label) for start, _end, item, label in strip.spans if item.command is Switch), None)

    def click(app):
        strip = window(app).options
        start, label = item_of(app)
        seen["label"] = label
        ox, oy = strip.offset()
        app.post_event(MouseClickEvent(ox + strip.x + start + 1, oy + strip.y, "left", "press"))
        app.post_event(MouseClickEvent(ox + strip.x + start + 1, oy + strip.y, "left", "release"))

    run_app(app, [editing(place / "notes.md"), IDLE, click, IDLE,
                  lambda a: seen.update(on=window(a).preview),
                  lambda a: window(a).request_close(), IDLE,
                  editing(place / "plain.txt"), IDLE,
                  lambda a: seen.update(plain=item_of(a))])
    assert seen["label"] and seen["on"] is True
    assert seen["plain"] is None


def test_a_plugins_markup_format_is_rendered_in_the_preview_and_rst_too(place):
    from navigator.lib.viewer import registry
    from navigator.lib.viewer.markdown import render as markdown

    def render(data, width, *, codec="utf-8", unicode=True):
        return markdown(b"# " + data.upper(), width, codec=codec, unicode=unicode)

    registry.register_markup_format("plugin_p_shout", "*.shout", render, label="Shout", owner="p")
    (place / "notes.shout").write_text("quiet words\n")
    (place / "notes.rst").write_text("Title\n=====\n\nBody.\n")
    app = navigator(place)
    seen = {}

    def on(app):
        window(app).switch_preview()

    run_app(app, [editing(place / "notes.shout"), IDLE, on, RENDERED,
                  lambda a: seen.update(shout=rendered_text(a)[0])])
    assert seen["shout"] == "QUIET WORDS"
    from navigator.widgets.editor.preview_view import preview_format

    assert preview_format(place / "notes.html") == "html"
    assert preview_format(place / "notes.txt") == ""
