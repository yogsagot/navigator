"""Panes beside the editor's text (not DN's): ``navigator.widgets.editor.panes``, ``EditWindow``'s
divider and record, the option strip's added items, and the viewer's public Markup API they use.
"""

from __future__ import annotations

import pytest

from conftest import IDLE, FakeTerminal, Until, run_app
from navkit.reactive import reactive
from navkit.widget import Widget
from navml.widgets.option_strip import OptionItem

from navigator.__main__ import Navigator
from navigator.lib.config.file_history import open_editor
from navigator.lib.plugins import Host
from navigator.lib.viewer import markup, registry
from navigator.lib.viewer.markdown import render as markdown
from navigator.models.edit_record import EditRecord
from navigator.settings import SETTINGS
from navigator.widgets.editor import panes
from navkit.commands import Command
from navigator.widgets.viewer.layout_view import LayoutView


@pytest.fixture
def place(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "notes.md").write_text("# Notes\n\nSome text.\n")
    (tmp_path / "plain.txt").write_text("nothing to render\n")
    return tmp_path


def navigator(path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(100, 30))


def editing(path):
    return lambda app: app.shell.spawn(open_editor(app.shell.desktop, path))


def window(app):
    return app.shell.desktop.active_window


class Shout(Command):
    """A test's command."""


class Outline(Widget):
    """A test's pane: says which editor it was made for."""

    painted: int = reactive(0)

    def __init__(self, window) -> None:
        super().__init__()
        self.made_for = window.editor


def outline_host(replaces: str = "") -> tuple[Host, str]:
    host = Host("demo")
    name = host.register_editor_pane(
        "outline", Outline, replaces=replaces,
        refusal=lambda editor: "" if editor.path is not None and editor.path.suffix == ".md" else "Not here")
    host.register_editor_pane("other", Outline)
    return host, name


# -- a plugin's pane ---------------------------------------------------------------------------------


def test_a_plugins_pane_is_shown_one_at_a_time_and_greyed_where_it_cannot_be(place):
    host, name = outline_host()
    app = navigator(place)
    seen = {}

    def look(key):
        def read(app):
            w = window(app)
            widget = w._panes.get(name)
            seen[key] = (w.pane, widget is not None and widget.visible, w.pane_columns(),
                         widget.x if widget is not None else None)
        return read

    try:
        run_app(app, [editing(place / "notes.md"), IDLE,
                      lambda a: window(a).toggle_pane(name), IDLE, look("outline"),
                      lambda a: seen.update(made_for=window(a)._panes[name].made_for is window(a).editor),
                      lambda a: window(a).toggle_pane("plugin_demo_other"), IDLE, look("other"),
                      lambda a: window(a).toggle_pane("plugin_demo_other"), IDLE, look("none"),
                      lambda a: window(a).request_close(), IDLE,
                      editing(place / "plain.txt"), IDLE,
                      lambda a: seen.update(why=window(a).pane_refusal(name)),
                      lambda a: window(a).toggle_pane(name), lambda a: seen.update(plain=window(a).pane)])
    finally:
        host.close()
    pane, shown, columns, x = seen["outline"]
    assert (pane, shown) == (name, True) and columns >= 12 and x == 100 - 1 - columns
    assert seen["made_for"] is True
    assert seen["other"][0] == "plugin_demo_other" and seen["other"][1] is False  # the outline put away
    assert seen["none"][:3] == ("", False, 0)
    assert seen["why"] == "Not here" and seen["plain"] == ""
    assert name not in panes.PANES


def test_a_pane_comes_back_with_the_file_and_one_no_longer_there_does_not(place):
    SETTINGS.interface.track_editing = True
    host, name = outline_host()
    try:
        app = navigator(place)
        run_app(app, [editing(place / "notes.md"), IDLE, lambda a: window(a).toggle_pane(name),
                      lambda a: window(a).request_close(), IDLE])
        assert EditRecord.find(place / "notes.md").pane == name
        again = navigator(place)
        seen = {}
        run_app(again, [editing(place / "notes.md"), IDLE, lambda a: seen.update(pane=window(a).pane)])
        assert seen["pane"] == name
    finally:
        host.close()
    gone = navigator(place)
    seen = {}
    run_app(gone, [editing(place / "notes.md"), IDLE, lambda a: seen.update(pane=window(a).pane)])
    assert seen["pane"] == ""


def test_a_record_from_before_panes_brings_back_the_pane_that_replaces_the_split_preview(place):
    SETTINGS.interface.track_editing = True
    host, name = outline_host(replaces="preview")
    app = navigator(place)
    run_app(app, [editing(place / "notes.md"), IDLE, lambda a: window(a).request_close(), IDLE])
    record = EditRecord.find(place / "notes.md")
    record.pane, record.pane_width, record.preview, record.preview_width = None, None, True, 30
    record.save()
    again = navigator(place)
    seen = {}
    try:
        run_app(again, [editing(place / "notes.md"), IDLE,
                        lambda a: seen.update(pane=window(a).pane, width=window(a).pane_columns())])
    finally:
        host.close()
    assert seen == {"pane": name, "width": 30}


def test_a_desktop_from_before_panes_brings_back_the_pane_that_replaces_the_split_preview(place):
    host, name = outline_host(replaces="preview")
    app = navigator(place)
    seen = {}

    def restore(app):
        window(app).restore_desktop_state({"preview": True, "preview_width": 25})
        seen.update(pane=window(app).pane, width=window(app).pane_columns())
        seen["state"] = {key: window(app).desktop_state()[key] for key in ("pane", "pane_width")}

    try:
        run_app(app, [editing(place / "notes.md"), IDLE, restore])
    finally:
        host.close()
    assert seen == {"pane": name, "width": 25, "state": {"pane": name, "pane_width": 25}}


def test_a_pane_named_twice_is_refused():
    panes.register_pane("twice", Outline)
    try:
        with pytest.raises(ValueError):
            panes.register_pane("twice", Outline)
    finally:
        panes.unregister_pane("twice")


# -- the option strip --------------------------------------------------------------------------------


def test_a_plugins_option_is_on_the_strip_before_the_file_type(place):
    host = Host("demo")
    host.add_editor_option(lambda editor: OptionItem(Shout, lambda: "Demo"))
    host.add_editor_option(lambda editor: None)
    app = navigator(place)
    seen = {}
    try:
        run_app(app, [editing(place / "plain.txt"), IDLE,
                      lambda a: seen.update(labels=[item.label() for item in window(a).options.items])])
    finally:
        host.close()
    labels = seen["labels"]
    assert "Demo" in labels and labels.index("Demo") == len(labels) - 2


# -- the viewer's Markup API ---------------------------------------------------------------------------


def test_markup_finds_the_format_renders_it_and_knows_its_limit():
    assert markup.format_for("Notes.MD") == "markdown"
    assert markup.format_for("page.html") == "html"
    assert markup.format_for("plain.txt") == ""
    layout = markup.render("markdown", b"# Title\n\nBody.\n", 30)
    assert "".join(cell[0] for cell in layout.rows[0].cells).strip().startswith("Title")
    registry.register_markup_format("plugin_p_big", "*.big", markdown, label="Big", owner="p", limit=10)
    assert markup.format_for("x.big") == "plugin_p_big" and markup.limit_for("plugin_p_big") == 10
    assert markup.limit_for("markdown") > 10
    assert markup.label_for("plugin_p_big") == "Big"
    assert markup.is_text_format("plugin_p_big") and not markup.is_text_format("image")


def test_a_layout_view_paints_and_scrolls_a_layout(place):
    app = navigator(place)
    view = LayoutView()
    seen = {}

    def show(app):
        view.page = markup.render("markdown", "".join(f"Line {n}\n\n" for n in range(50)).encode(), 40)
        view.x, view.y, view.width, view.height = 0, 0, 40, 10
        app.shell.add(view)

    def read(app):
        ox, oy = view.offset()
        seen["first"] = "".join(app._front.get(ox + view.x + x, oy + view.y)[0] for x in range(6))
        view.scroll_by(1000)
        seen["top"], seen["last"] = view.top, view.total - view.height

    run_app(app, [IDLE, show, IDLE, read])
    assert seen["first"] == "Line 0"
    assert seen["top"] == seen["last"] > 0
