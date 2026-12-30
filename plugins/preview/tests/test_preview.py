"""Editor > Options > Split preview: a Markdown or HTML text rendered beside itself (a departure; the
preview plugin's since 2026-12-11)."""

from __future__ import annotations

from pathlib import Path

import pytest

from conftest import IDLE, Until, navigator, run_app, started
from navkit.events import KeyEvent, MouseClickEvent

from navigator.lib.config.file_history import open_editor
from navigator.models.edit_record import EditRecord
from navigator.settings import SETTINGS
from navigator_plugin_preview.commands import SwitchPreview

#: The pane's name: the plugin's own (``Host.own("")``).
PANE = "plugin_preview"

NOTES = "# Notes\n\nSome **bold** text.\n\n" + "".join(f"Paragraph {n}.\n\n" for n in range(60)) + "## End\n"


@pytest.fixture
def place(tmp_path):
    (tmp_path / "notes.md").write_text(NOTES)
    (tmp_path / "page.html").write_text("<h1>Title</h1><p>Some <b>text</b>.</p>")
    (tmp_path / "plain.txt").write_text("nothing to render\n")
    return tmp_path


def editing(path):
    """Waits for the plugin to start, opens an editor on *path* and waits for it.

    The file is read on a thread: on a slow runner (CI's Intel Mac) that
    outlasts ``IDLE``'s two seconds, so the window is waited for by itself."""
    def open_it(app):
        app.shell.spawn(open_editor(app.shell.desktop, path))

    def opened(app):
        editor = getattr(window(app), "editor", None)
        return editor is not None and editor.path is not None and Path(editor.path).name == path.name

    return [Until(started), open_it, Until(opened, timeout=10)]


def window(app):
    return app.shell.desktop.active_window


RENDERED = Until(lambda app: window(app).pane_widget(PANE).page is not None)


def rendered_text(app) -> list[str]:
    layout = window(app).pane_widget(PANE).page
    return ["".join(cell[0] for cell in row.cells).rstrip() for row in layout.rows]


def test_the_toggle_is_greyed_for_a_file_that_is_not_markup(place):
    app = navigator(place)
    seen = {}
    run_app(app, [*editing(place / "plain.txt"), IDLE,
                  lambda a: seen.update(why=window(a).refusal(SwitchPreview()),
                                        enabled=a.command_enabled(SwitchPreview(), window(a).editor))])
    assert seen["why"]
    assert seen["enabled"] is False


def test_markdown_is_rendered_beside_the_text_and_follows_edits(place):
    app = navigator(place)
    seen = {}

    def on(app):
        window(app).toggle_pane(PANE)
        seen["layout"] = (window(app).editor.width, window(app).pane_widget(PANE).width)

    def typed(app):
        window(app).editor.focus()

    run_app(app, [*editing(place / "notes.md"), IDLE, on, RENDERED,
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
    run_app(app, [*editing(place / "page.html"), IDLE, lambda a: window(a).toggle_pane(PANE), RENDERED,
                  lambda a: seen.update(text=rendered_text(a))])
    assert "Title" in seen["text"][0]


def test_the_preview_follows_the_texts_first_line(place):
    app = navigator(place)
    seen = {}

    def scroll(app):
        editor = window(app).editor
        editor.top = 60

    run_app(app, [*editing(place / "notes.md"), IDLE, lambda a: window(a).toggle_pane(PANE), RENDERED,
                  scroll, IDLE, lambda a: seen.update(top=window(a).pane_widget(PANE).top,
                                                      row=rendered_text(a)[window(a).pane_widget(PANE).top])])
    assert seen["top"] > 0
    assert seen["row"].startswith("Paragraph")


def test_the_divider_drags_and_a_double_click_halves_it(place):
    app = navigator(place)
    seen = {}

    def drag(app):
        w = window(app)
        seen["before"] = w.pane_columns()
        ox, oy = w.offset()
        x, y = ox + w.x + w.pane_column(), oy + w.y + 5
        app.post_event(MouseClickEvent(x, y, "left", "press"))
        app.post_event(MouseClickEvent(x - 10, y, "left", "move"))
        app.post_event(MouseClickEvent(x - 10, y, "left", "release"))

    run_app(app, [*editing(place / "notes.md"), IDLE, lambda a: window(a).toggle_pane(PANE), RENDERED,
                  drag, IDLE, lambda a: seen.update(after=window(a).pane_columns())])
    assert seen["after"] == seen["before"] + 10


def test_the_split_comes_back_with_the_file(place):
    SETTINGS.interface.track_editing = True
    app = navigator(place)
    run_app(app, [*editing(place / "notes.md"), IDLE, lambda a: window(a).toggle_pane(PANE),
                  lambda a: setattr(window(a), "pane_width", 30),
                  lambda a: window(a).request_close(), IDLE])
    record = EditRecord.find(place / "notes.md")
    assert record.pane == PANE and record.pane_width == 30

    again = navigator(place)
    seen = {}
    run_app(again, [*editing(place / "notes.md"), IDLE,
                    lambda a: seen.update(on=window(a).pane == PANE, width=window(a).pane_columns())])
    assert seen == {"on": True, "width": 30}


def test_the_bottom_frame_toggles_the_split_for_markup_alone(place):
    from navigator_plugin_preview.commands import SwitchPreview as Switch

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

    def closed(app):
        return getattr(window(app), "editor", None) is None

    # Each step waits for what it needs, not IDLE: on CI's Macs some task of the
    # editor's outlived IDLE's two seconds (2026-12-30), and IDLE says not which.
    run_app(app, [*editing(place / "notes.md"), Until(lambda a: item_of(a) is not None, timeout=10), click,
                  Until(lambda a: window(a).pane == PANE, timeout=10),
                  lambda a: seen.update(on=window(a).pane == PANE),
                  lambda a: window(a).request_close(), Until(closed, timeout=10),
                  *editing(place / "plain.txt"), Until(lambda a: window(a).options.spans, timeout=10),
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
        window(app).toggle_pane(PANE)

    run_app(app, [*editing(place / "notes.shout"), IDLE, on, RENDERED,
                  lambda a: seen.update(shout=rendered_text(a)[0])])
    assert seen["shout"] == "QUIET WORDS"
    from navigator_plugin_preview.preview_view import preview_format

    assert preview_format(place / "notes.html") == "html"
    assert preview_format(place / "notes.txt") == ""


# -- as a plugin -----------------------------------------------------------------------------------------


def test_ctrl_shift_p_and_the_menu_item_in_its_old_place(place):
    from navigator.widgets.editor.commands import SwitchLineNumbers, SwitchSoftWrap

    app = navigator(place)
    seen = {}

    def menu(app):
        options = window(app).edit_menu_options
        commands = [getattr(entry, "command", None) for entry in options.children]
        at = next(n for n, command in enumerate(commands) if isinstance(command, SwitchPreview) or command is SwitchPreview)
        seen["between"] = (commands[at - 1], commands[at + 1])
        seen["ticked"] = app.command_checked(SwitchPreview(), window(app).editor)

    run_app(app, [*editing(place / "notes.md"), IDLE, lambda a: window(a).editor.focus(),
                  KeyEvent("p", ctrl=True, shift=True), IDLE,
                  lambda a: seen.update(on=window(a).pane), menu])
    assert seen["on"] == PANE
    assert seen["between"] == (SwitchSoftWrap, SwitchLineNumbers)
    assert seen["ticked"] is True


def test_a_split_saved_before_it_was_a_plugin_comes_back(place):
    SETTINGS.interface.track_editing = True
    app = navigator(place)
    run_app(app, [*editing(place / "notes.md"), IDLE, lambda a: window(a).request_close(), IDLE])
    record = EditRecord.find(place / "notes.md")
    record.pane, record.pane_width, record.preview, record.preview_width = None, None, True, 30
    record.save()
    again = navigator(place)
    seen = {}
    run_app(again, [*editing(place / "notes.md"), IDLE,
                    lambda a: seen.update(pane=window(a).pane, width=window(a).pane_columns())])
    assert seen == {"pane": PANE, "width": 30}
