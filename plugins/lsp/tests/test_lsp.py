"""The editor's language servers (not DN's): the lsp plugin's protocol and what the editor does with it.

The server is ``lsp_fake_server.py`` beside this file: every ``XXX`` an error, every
``TODO`` a warning, reported with the text's version after each change.
"""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import pytest

from conftest import IDLE, PACKAGE, Until, plugin_app, run_app
from navkit.events import KeyEvent

from navigator.lib.config import associations
from navigator.lib.config.file_history import open_editor
from navigator.lib.editor.buffer import EditBuffer
from navigator.lib.editor.document import Document, Pos
from navigator.settings import SETTINGS
from navigator_plugin_lsp import config, protocol, servers
from navigator_plugin_lsp.commands import NextProblem, ShowProblems
from navigator_plugin_lsp.config import ServerSpec
from navigator_plugin_lsp.extension import switched, sync_of
from navigator_plugin_lsp.sync import ERROR, WARNING, Problem, TextSync
from navml.widgets.menu.context_menu.context_menu import _contribute

#: ``[plugin_lsp] enabled`` for the next ``navigator()``: the section is there once the plugin is.
ENABLED = {"on": False}

FAKE = Path(__file__).with_name("lsp_fake_server.py")


@pytest.fixture(autouse=True)
def _no_servers_left():
    servers.forget()
    ENABLED["on"] = False
    yield
    servers.forget()


@pytest.fixture
def log(tmp_path, monkeypatch) -> Path:
    path = tmp_path / "lsp.log"
    monkeypatch.setenv("FAKE_LSP_LOG", str(path))
    return path


def sent(log: Path) -> list[dict]:
    if not log.exists():
        return []
    return [json.loads(line) for line in log.read_text().splitlines()]


def methods(log: Path) -> list[str]:
    return [message.get("method", "") for message in sent(log)]


def spec(**changes) -> ServerSpec:
    values = dict(mask="*.py", command=(sys.executable, str(FAKE)), language="python")
    values.update(changes)
    return ServerSpec(**values)


# -- the wire -------------------------------------------------------------------------


def test_messages_are_framed_and_read_back_however_the_bytes_are_cut():
    data = protocol.encode({"id": 1, "result": "é"}) + protocol.encode({"method": "x"})
    reader = protocol.Reader()
    found = []
    for byte in data:
        found += reader.feed(bytes([byte]))
    assert found == [{"id": 1, "result": "é"}, {"method": "x"}]


def test_a_body_that_is_not_json_is_skipped_by_its_length():
    reader = protocol.Reader()
    junk = b"Content-Length: 3\r\n\r\n{{{"
    assert reader.feed(junk + protocol.encode({"ok": True})) == [{"ok": True}]


@pytest.mark.parametrize("encoding, expected", [("utf-32", 3), ("utf-16", 4), ("utf-8", 8)])
def test_a_place_is_counted_as_the_server_counts(encoding, expected):
    line = "€😀 TODO"
    assert protocol.to_character(line, 3, encoding) == expected
    assert protocol.from_character(line, expected, encoding) == 3


def test_a_byte_that_was_not_utf8_is_one_replacement_character():
    line = "a\udcffb"
    assert protocol.clean(line) == "a�b"
    assert protocol.to_character(line, 2, "utf-8") == 4  # U+FFFD is three bytes
    assert protocol.from_character(line, 4, "utf-8") == 2


def test_a_path_round_trips_as_a_file_uri(tmp_path):
    path = tmp_path / "a dir" / "x#1.py"
    uri = protocol.uri_of(path)
    assert uri.startswith("file:///") and " " not in uri and "#" not in uri
    assert protocol.path_of(uri) == path
    assert protocol.path_of("untitled:x") is None


# -- lsp.ini --------------------------------------------------------------------------


def test_the_first_mask_that_takes_the_name_wins_and_none_means_no_server():
    specs = config.parse("""
[*.py]
command = pylsp --verbose
[*.txt]
command = none
[*]
command = catch-all
roots = Makefile; .git
""")
    assert config.matching(specs, "A.PY").command == ("pylsp", "--verbose")
    assert config.matching(specs, "A.PY").language == "py"
    assert config.matching(specs, "notes.txt") is None
    assert config.matching(specs, "x.c").roots == ("Makefile", ".git")


def test_the_template_names_a_server_for_python_and_is_seeded(tmp_path):
    assert config.matching(config.default_specs(), "x.py").command == ("pylsp",)
    assert config.matching(config.default_specs(), "x.py").language == "python"
    associations.register_file(config.LSP, config.TEMPLATE.read_text())  # what the plugin's host does
    try:
        assert associations.seed(config.LSP)
        assert associations.path_of(config.LSP).read_text() == config.TEMPLATE.read_text()
        assert config.LSP in associations.LAYERABLE
    finally:
        associations.unregister_file(config.LSP)
    assert config.LSP not in associations.LAYERABLE


def test_the_root_is_the_nearest_directory_with_a_marker(tmp_path):
    (tmp_path / "proj" / "pkg").mkdir(parents=True)
    (tmp_path / "proj" / "pyproject.toml").write_text("")
    file = tmp_path / "proj" / "pkg" / "m.py"
    assert config.root_for(file, spec(roots=("pyproject.toml",))) == tmp_path / "proj"
    assert config.root_for(file, spec(roots=("nothing-here",))) == tmp_path / "proj" / "pkg"


# -- a text on a server ---------------------------------------------------------------


def test_problems_arrive_follow_edits_and_a_stale_report_is_dropped(tmp_path, log):
    seen = {}

    async def main():
        client = servers.client_for(spec(), tmp_path)
        buffer = EditBuffer(Document.from_bytes("a = 1\nb = XXX\n€😀 TODO\n".encode()))
        sync = TextSync(client, buffer, tmp_path / "m.py", "python")
        buffer.extensions["test"] = sync
        sync.open()
        assert await client.wait_started()
        for _ in range(100):
            if sync.problems:
                break
            await asyncio.sleep(0.02)
        seen["first"] = sync.problems
        buffer.begin((0, 0))
        buffer.insert(Pos(1, 0), "zz")
        buffer.end()
        seen["shifted"] = sync.problems
        # A report on the text before the edit is not this text's.
        sync.published({"uri": sync.uri, "version": sync.version - 1, "diagnostics": []})
        seen["kept"] = sync.problems
        sync.flush()
        sync.saved()
        await asyncio.sleep(0.3)
        sync.close()
        await servers.shutdown()

    asyncio.run(main())
    first = seen["first"]
    assert [(p.start, p.end, p.severity) for p in first] == [
        (Pos(1, 4), Pos(1, 7), ERROR),
        (Pos(2, 3), Pos(2, 7), WARNING),  # UTF-16's four units are three characters
    ]
    assert seen["shifted"][0].start == Pos(1, 6)
    assert seen["kept"] == seen["shifted"]
    names = methods(log)
    assert names[:3] == ["initialize", "initialized", "textDocument/didOpen"]
    assert "textDocument/didChange" in names and "textDocument/didSave" in names
    assert names[-3:] == ["textDocument/didClose", "shutdown", "exit"]
    change = next(m for m in sent(log) if m.get("method") == "textDocument/didChange")
    assert change["params"]["contentChanges"][0]["text"].startswith("a = 1\nzzb = XXX")


def test_a_server_choosing_code_points_is_given_them(tmp_path, log, monkeypatch):
    monkeypatch.setenv("FAKE_LSP_ENCODING", "utf-32")

    async def main():
        client = servers.client_for(spec(), tmp_path)
        assert await client.wait_started()
        encoding = client.encoding
        await servers.shutdown()
        return encoding

    assert asyncio.run(main()) == "utf-32"
    assert sent(log)[0]["params"]["capabilities"]["general"]["positionEncodings"][0] == "utf-32"


def test_a_server_that_is_not_installed_fails_once(tmp_path):
    async def main():
        client = servers.client_for(spec(command=("no-such-language-server-at-all",)), tmp_path)
        started = await client.wait_started()
        return started, client.failure, servers.first_failure(client), servers.first_failure(client)

    started, failure, first, again = asyncio.run(main())
    assert started is False and failure
    assert (first, again) == (True, False)


def test_an_empty_range_takes_the_character_it_stands_on():
    problem = Problem(Pos(0, 9), Pos(0, 9), ERROR, "eol")
    assert problem.covers(0, 2, 3)  # past the end: the line's last character
    assert not problem.covers(0, 1, 3)
    assert Problem(Pos(0, 1), Pos(1, 2), ERROR, "two lines").covers(1, 0, 5)


# -- in the editor ----------------------------------------------------------------------


@pytest.fixture
def place(tmp_path, monkeypatch, log):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "m.py").write_text("ok = 1\nbad = XXX\nok = 2\n# TODO later\n")
    ini = associations.path_of(config.LSP)
    ini.parent.mkdir(parents=True, exist_ok=True)
    ini.write_text(f"[*.py]\ncommand = {sys.executable} {FAKE}\nlanguage = python\n")
    ENABLED["on"] = True
    return tmp_path


def navigator(path):
    """Navigator with the plugin, a fake terminal 100 by 30, both panels on *path*, the switch as
    :data:`ENABLED` says."""
    app = plugin_app(PACKAGE, size=(100, 30), directory=path)
    SETTINGS.plugin_lsp.enabled = ENABLED["on"]
    return app


def editing(path):
    return lambda app: app.shell.spawn(open_editor(app.shell.desktop, path))


def editor(app):
    return app.shell.desktop.active_window.editor


REPORTED = Until(lambda app: len(editor(app).marks) == 2, timeout=10.0)


def test_the_problems_are_underlined_and_alt_down_goes_to_them(place):
    app = navigator(place)
    seen = {}

    def look(app):
        ed = editor(app)
        ox, oy = ed.offset()
        x, y = ox + ed.x + 6, oy + ed.y + 1  # the X of "bad = XXX"
        seen["cell"] = app._front.get(x, y)
        seen["plain"] = app._front.get(ox + ed.x, oy + ed.y)
        seen["tooltip"] = ed.tooltip_at(6, 1)
        ed.focus()

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, lambda a: None, look,
                  KeyEvent("down", alt=True),
                  lambda a: seen.update(first=(editor(a).line, editor(a).col)),
                  KeyEvent("down", alt=True),
                  lambda a: seen.update(second=(editor(a).line, editor(a).col)),
                  KeyEvent("down", alt=True),
                  lambda a: seen.update(round=(editor(a).line, editor(a).col)),
                  KeyEvent("up", alt=True),
                  lambda a: seen.update(back=(editor(a).line, editor(a).col))])
    assert seen["cell"][0] == "X" and seen["cell"][1].underline
    assert not seen["plain"][1].underline
    assert seen["tooltip"] == "2:7 XXX found (fake)"
    assert seen["first"] == (1, 6)
    assert seen["second"] == (3, 2)
    assert seen["round"] == (1, 6)
    assert seen["back"] == (3, 2)


def test_typing_is_sent_and_reported_on(place, log):
    app = navigator(place)

    def type_at_start(app):
        editor(app).focus()

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, type_at_start,
                  KeyEvent("X", "X"), KeyEvent("X", "X"), KeyEvent("X", "X"),
                  Until(lambda a: len(editor(a).marks) == 3, timeout=10.0)])
    changes = [m for m in sent(log) if m.get("method") == "textDocument/didChange"]
    assert changes and changes[-1]["params"]["contentChanges"][0]["text"].startswith("XXXok = 1")


def test_the_gutter_marks_a_line_with_a_problem(place):
    SETTINGS.editor.line_numbers = True
    app = navigator(place)
    seen = {}

    def look(app):
        window = app.shell.desktop.active_window
        gutter = window.gutter
        ox, oy = gutter.offset()
        mark_x = ox + gutter.x + gutter.width - 1
        seen["marks"] = [app._front.get(mark_x, oy + gutter.y + row)[0] for row in range(4)]

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, lambda a: None, look])
    assert seen["marks"] == [" ", "●", " ", "●"]


def test_without_problems_the_commands_say_why(place):
    (place / "clean.py").write_text("ok = 1\n")
    app = navigator(place)
    seen = {}
    run_app(app, [editing(place / "clean.py"), IDLE,
                  Until(lambda a: sync_of(editor(a)) is not None
                        and sync_of(editor(a)).client.state == "ready", timeout=10.0),
                  lambda a: seen.update(next=editor(a).refusal(NextProblem()),
                                        show=a.command_enabled(ShowProblems(), editor(a)))])
    assert seen["next"]
    assert seen["show"] is False


def test_closing_the_window_closes_the_text_on_the_server(place, log):
    app = navigator(place)
    run_app(app, [editing(place / "m.py"), IDLE, REPORTED,
                  lambda a: a.shell.desktop.active_window.close(),
                  Until(lambda a: "textDocument/didClose" in methods(log), timeout=5.0)])
    assert "textDocument/didClose" in methods(log)
    # And leaving Navigator stops the server.
    assert methods(log)[-2:] == ["shutdown", "exit"]


def test_switched_off_the_text_is_closed_and_its_problems_go(place, log):
    app = navigator(place)
    seen = {}

    def off(app):
        editor(app).focus()
        editor(app).spawn(editor(app).on_switch_language_server(None))

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, off, IDLE,
                  lambda a: seen.update(problems=editor(a).marks, on=switched(editor(a)))])
    assert seen == {"problems": (), "on": False}
    assert "textDocument/didClose" in methods(log)


def test_off_by_default_no_server_is_started(place, log):
    ENABLED["on"] = False
    app = navigator(place)
    run_app(app, [editing(place / "m.py"), IDLE, lambda a: None])
    assert sent(log) == []
    assert servers.CLIENTS == {}


def test_a_missing_server_is_said_once(place, monkeypatch):
    associations.path_of(config.LSP).write_text("[*.py]\ncommand = no-such-language-server-at-all\n")
    (place / "n.py").write_text("x = 1\n")
    said = []
    app = navigator(place)

    def watch(app):
        original = app.shell.toast
        monkeypatch.setattr(app.shell, "toast", lambda text, **k: said.append(text) or original(text, **k))

    run_app(app, [watch, editing(place / "m.py"), IDLE,
                  Until(lambda a: said, timeout=5.0),
                  editing(place / "n.py"), IDLE, lambda a: None])
    assert len(said) == 1 and "no-such-language-server-at-all" in said[0]


def test_the_problems_box_lists_them_and_goes_to_the_one_chosen(place):
    app = navigator(place)
    seen = {}

    def show(app):
        ed = editor(app)
        ed.focus()
        ed.spawn(ed.on_show_problems(ShowProblems()))

    def boxed(app):
        from navml.widgets.menu.popup_menu import PopupMenu

        return isinstance(app.modal, PopupMenu)

    def look(app):
        box = app.modal
        seen["items"] = [item.text for item in box.menu.children]

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, show, Until(boxed), look,
                  KeyEvent("down"), KeyEvent("enter"), IDLE,
                  lambda a: seen.update(at=(editor(a).line, editor(a).col))])
    assert seen["items"] == ["E 2:7 XXX found (fake)", "W 4:3 TODO found (fake)"]
    assert seen["at"] == (3, 2)


def test_views_share_the_text_on_the_server_and_the_last_to_close_closes_it(place, log):
    from navigator.commands import NewView
    from navigator.widgets.editor.edit_window import EditWindow

    def windows(app):
        return [w for w in app.shell.desktop.windows() if isinstance(w, EditWindow)]

    app = navigator(place)
    seen = {}

    def close_first(app):
        first = windows(app)[-1] if windows(app)[0] is app.shell.desktop.active_window else windows(app)[0]
        seen["kept"] = next(w for w in windows(app) if w is not first).editor
        first.close()

    def type_xxx(app):
        seen["kept"].focus()

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED,
                  lambda a: a.spawn(a.run_command(NewView(), editor(a))),
                  Until(lambda a: len(windows(a)) == 2), IDLE,
                  lambda a: seen.update(shared=sync_of(windows(a)[0].editor)
                                        is sync_of(windows(a)[1].editor)),
                  close_first, IDLE, type_xxx,
                  KeyEvent("X", "X"), KeyEvent("X", "X"), KeyEvent("X", "X"),
                  Until(lambda a: len(seen["kept"].marks) == 3, timeout=10.0),
                  lambda a: seen.update(painted=seen["kept"].marks_seen)])
    assert seen["shared"]
    assert seen["painted"] > 0
    assert methods(log).count("textDocument/didOpen") == 1
    # Closing the first view left the text open for the other; leaving
    # Navigator then stops the server.
    assert "textDocument/didClose" not in methods(log)
    assert methods(log)[-2:] == ["shutdown", "exit"]


# -- phase 2: hover, definition, references -----------------------------------------------

from navigator_plugin_lsp import requests  # noqa: E402
from navigator_plugin_lsp.commands import FindReferences, GoBack, GotoDefinition, SymbolInfo  # noqa: E402
from navigator_plugin_lsp import symbols  # noqa: E402


@pytest.fixture(autouse=True)
def _no_history():
    symbols.BACK.clear()
    yield
    symbols.BACK.clear()


def test_hover_markdown_is_made_plain_text():
    text = requests.hover_text({"contents": {"kind": "markdown",
                                             "value": "```python\ndef f(x)\n```\n---\nAdds \\*one\\*.\n\n\n"}})
    assert text == "def f(x)\n\nAdds *one*."
    assert requests.hover_text({"contents": ["first", {"language": "c", "value": "int x"}]}) == "first\n\nint x"
    assert requests.hover_text(None) == ""
    many = requests.hover_text({"contents": "\n".join(str(n) for n in range(100))})
    assert len(many.split("\n")) == requests.HOVER_LINES and many.endswith("…")


def test_every_shape_of_location_is_read_and_others_skipped(tmp_path):
    uri = protocol.uri_of(tmp_path / "a.py")
    span = {"start": {"line": 3, "character": 4}, "end": {"line": 3, "character": 9}}
    assert requests.locations({"uri": uri, "range": span}) == [requests.Location(tmp_path / "a.py", 3, 4)]
    assert requests.locations([
        {"targetUri": uri, "targetRange": span, "targetSelectionRange": span},
        {"uri": uri, "range": span},  # the same place again
        {"uri": "jdt://contents/x", "range": span},
        "nonsense",
    ]) == [requests.Location(tmp_path / "a.py", 3, 4)]
    assert requests.locations(None) == []


@pytest.fixture
def code(place):
    (place / "lib.py").write_text("def helper(first, second):\n    return 1\n")
    (place / "main.py").write_text("from lib import helper\n\nvalue = helper()\nprint(value)\n")
    return place


READY = Until(lambda app: sync_of(editor(app)) is not None
              and sync_of(editor(app)).client.state == "ready", timeout=10.0)


def at(line, index):
    def put(app):
        ed = editor(app)
        ed.focus()
        ed._go(Pos(line, index))
    return put


def place_of(app):
    ed = editor(app)
    return (ed.path.name, ed.line, ed.col)


def test_f12_goes_to_a_definition_in_the_same_text_and_back(code):
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE, READY, at(3, 7),
                  KeyEvent("f12"), IDLE, Until(lambda a: editor(a).line == 2, timeout=5.0),
                  lambda a: seen.update(there=place_of(a)),
                  KeyEvent("left", ctrl=True, alt=True), IDLE,
                  lambda a: seen.update(back=place_of(a))])
    assert seen["there"] == ("main.py", 2, 0)
    assert seen["back"] == ("main.py", 3, 7)


def test_f12_opens_the_file_a_definition_is_in(code):
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE, READY, at(2, 9),
                  KeyEvent("f12"), IDLE, Until(lambda a: editor(a).path.name == "lib.py", timeout=5.0), IDLE,
                  lambda a: seen.update(there=place_of(a)),
                  KeyEvent("left", ctrl=True, alt=True), IDLE,
                  Until(lambda a: editor(a).path.name == "main.py", timeout=5.0),
                  lambda a: seen.update(back=place_of(a))])
    assert seen["there"] == ("lib.py", 0, 4)
    assert seen["back"] == ("main.py", 2, 9)


def test_shift_f12_offers_every_use_and_goes_to_the_one_chosen(code):
    from navml.widgets.menu.popup_menu import PopupMenu

    app = navigator(code)
    seen = {}

    def look(app):
        seen["items"] = [item.text for item in app.modal.menu.children]

    run_app(app, [editing(code / "main.py"), IDLE, READY, at(2, 9),
                  KeyEvent("f12", shift=True), Until(lambda a: isinstance(a.modal, PopupMenu), timeout=5.0), look,
                  KeyEvent("enter"), IDLE, Until(lambda a: editor(a).path.name == "lib.py", timeout=5.0),
                  lambda a: seen.update(there=place_of(a))])
    assert seen["items"] == [
        "lib.py:1:5  def helper(first, second):",
        "main.py:1:17  from lib import helper",
        "main.py:3:9  value = helper()",
    ]
    assert seen["there"] == ("lib.py", 0, 4)


def test_symbol_info_shows_what_the_server_says_beside_the_cursor(code):
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE, READY, at(2, 9),
                  lambda a: a.spawn(a.run_command(SymbolInfo(), editor(a))),
                  Until(lambda a: a._tooltip is not None, timeout=5.0),
                  lambda a: seen.update(text=str(a._tooltip.text)),
                  KeyEvent("right"),
                  lambda a: seen.update(after=a._tooltip, hover=editor(a).beside_here())])
    assert seen["text"] == "helper\n\nThe name *helper*."
    assert seen["after"] is None and seen["hover"] == ""


def test_nothing_found_is_said(code):
    said = []
    app = navigator(code)

    def watch(app):
        original = app.shell.toast
        app.shell.toast = lambda text, **k: said.append(text) or original(text, **k)

    run_app(app, [watch, editing(code / "main.py"), IDLE, READY, at(3, 0),
                  KeyEvent("f12"), Until(lambda a: said, timeout=5.0)])
    assert said == ["No definition found"]


def test_without_a_server_the_commands_say_why(code):
    ENABLED["on"] = False
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE,
                  lambda a: seen.update(
                      definition=editor(a).refusal(GotoDefinition()),
                      references=a.command_enabled(FindReferences(), editor(a)),
                      back=editor(a).refusal(GoBack()))])
    assert seen["definition"] == "This text is not open on a language server"
    assert seen["references"] is False
    assert seen["back"] == "Nothing to go back to"


# -- phase 3: completion and the signature -------------------------------------------------

from navigator_plugin_lsp.commands import Complete  # noqa: E402


def test_a_snippet_is_made_the_text_it_would_type():
    assert requests.plain_snippet("print(${1:value}, ${2|a,b|})$0 \\$x") == "print(value, a) $x"
    assert requests.plain_snippet("f(${1:${2:nested}})") == "f(nested)"


def test_completions_are_read_sorted_and_narrowed():
    found = requests.completions({"items": [
        {"label": "beta", "sortText": "2"},
        {"label": "alpha", "insertText": "alpha(${1:x})", "insertTextFormat": 2, "sortText": "1",
         "detail": "def alpha(\n  x)"},
        {"label": "Alps", "filterText": "alps", "textEdit": {
            "newText": "Alps", "range": {"start": {"line": 1, "character": 2}, "end": {"line": 1, "character": 4}}}},
        {"label": "beta"},
        {"nonsense": True},
    ]})
    assert [(c.label, c.text, c.detail, c.start) for c in found] == [
        ("alpha", "alpha(x)", "def alpha( x)", None), ("beta", "beta", "", None), ("Alps", "Alps", "", (1, 2))]
    assert [c.label for c in requests.narrowed(found, "AL")] == ["alpha", "Alps"]
    assert requests.completions([{"label": "x"}])[0].text == "x"


def test_a_signature_sets_its_current_parameter_apart():
    help = {"signatures": [{"label": "f(a, bb)", "documentation": {"kind": "markdown", "value": "Does *f*.\n\nMore."},
                            "parameters": [{"label": "a"}, {"label": [5, 7]}]}], "activeParameter": 1}
    assert requests.signature(help) == ("f(a, bb)", (5, 7), "Does *f*.")
    help["activeParameter"] = 0
    assert requests.signature(help)[1] == (2, 3)
    assert requests.signature({"signatures": []}) == ("", None, "")


def typed(text):
    return [KeyEvent(char, char) for char in text]


CTRL_SPACE = KeyEvent("space", " ", ctrl=True)


def line_of(app, number):
    return editor(app).document.lines[number]


def test_ctrl_space_puts_a_single_completion_in_at_once(code):
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE, READY, at(1, 0), *typed("hel"), CTRL_SPACE,
                  Until(lambda a: line_of(a, 1) != "hel", timeout=5.0),
                  lambda a: seen.update(line=line_of(a, 1), col=editor(a).col),
                  KeyEvent("z", ctrl=True),
                  lambda a: seen.update(undone=line_of(a, 1))])
    assert seen["line"] == "helper(first, second)"
    assert seen["col"] == len("helper(first, second)")
    assert seen["undone"] == "hel"


def test_several_completions_are_offered_in_a_box_that_narrows_as_typed(code):
    from navml.widgets.menu.popup_menu import PopupMenu

    app = navigator(code)
    seen = {}

    def look(app):
        seen["first"] = [item.text for item in app.modal.menu.children][:3]
        ed = editor(app)
        ox, oy = ed.offset()
        seen["below"] = app.modal.boxes[-1].y > oy + ed.y + 1

    run_app(app, [editing(code / "main.py"), IDLE, READY, at(1, 0), CTRL_SPACE,
                  Until(lambda a: isinstance(a.modal, PopupMenu), timeout=5.0), look,
                  *typed("pri"), KeyEvent("enter"), IDLE,
                  lambda a: seen.update(line=line_of(a, 1))])
    assert seen["first"] == ["helper  def helper(first, second)", "bad", "def"]
    assert seen["below"]
    assert seen["line"] == "print"


def test_a_trigger_character_offers_completions_by_itself(code):
    from navml.widgets.menu.popup_menu import PopupMenu

    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE, READY, at(1, 0), *typed("value."),
                  Until(lambda a: isinstance(a.modal, PopupMenu), timeout=5.0),
                  lambda a: seen.update(items=[item.text for item in a.modal.menu.children]),
                  KeyEvent("down"), KeyEvent("enter"), IDLE,
                  lambda a: seen.update(line=line_of(a, 1))])
    assert seen["items"] == ["lower  method", "strip  method", "upper  method"]
    assert seen["line"] == "value.strip"


def test_the_signature_follows_the_typing_from_parameter_to_parameter(code):
    app = navigator(code)
    seen = {}

    def shown(key):
        def look(app):
            seen[key] = str(app._tooltip.text) if app._tooltip is not None else None
        return look

    def showing(text):
        return Until(lambda a: a._tooltip is not None and str(a._tooltip.text).startswith(text), timeout=5.0)

    run_app(app, [editing(code / "main.py"), IDLE, READY, at(1, 0), *typed("helper("),
                  showing("helper(~first~"), shown("first"),
                  *typed("1,"), showing("helper(first, ~second~"), shown("second"),
                  *typed(" 2)"), Until(lambda a: not symbols.state(editor(a)).signature_on, timeout=5.0)])
    assert seen["first"] == "helper(~first~, second)\nCalls it."
    assert seen["second"] == "helper(first, ~second~)\nCalls it."


def test_without_a_server_completion_says_why(code):
    ENABLED["on"] = False
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "main.py"), IDLE,
                  lambda a: seen.update(why=editor(a).refusal(Complete()))])
    assert seen["why"] == "This text is not open on a language server"


# -- phase 4: formatting, renaming, code actions, a completion's import ---------------------


def test_a_workspace_edit_is_read_by_file_and_what_cannot_be_made_counted(tmp_path):
    a, b = protocol.uri_of(tmp_path / "a.py"), protocol.uri_of(tmp_path / "b.py")
    span = {"start": {"line": 0, "character": 1}, "end": {"line": 0, "character": 2}}
    files, skipped = requests.workspace_edit({"documentChanges": [
        {"textDocument": {"uri": a, "version": 3}, "edits": [{"range": span, "newText": "x"}]},
        {"kind": "rename", "oldUri": a, "newUri": b},
        {"textDocument": {"uri": "untitled:1", "version": None}, "edits": [{"range": span, "newText": "y"}]},
        {"textDocument": {"uri": a, "version": 3}, "edits": [{"range": span, "newText": "z", "annotationId": "q"}]},
    ]})
    assert files == {tmp_path / "a.py": [requests.TextEdit((0, 1), (0, 2), "x"), requests.TextEdit((0, 1), (0, 2), "z")]}
    assert skipped == 2
    assert requests.workspace_edit({"changes": {b: [{"range": span, "newText": ""}]}}) == (
        {tmp_path / "b.py": [requests.TextEdit((0, 1), (0, 2), "")]}, 0)
    assert requests.workspace_edit(None) == ({}, 0)


def test_code_actions_put_the_preferred_first_and_leave_out_the_disabled():
    actions = requests.code_actions([
        {"title": "run", "command": "x.run", "arguments": [1]},
        {"title": "fix", "isPreferred": True, "edit": {"changes": {}}},
        {"title": "not now", "disabled": {"reason": "no"}},
        {"title": "later", "data": 1},
    ])
    assert [(a.title, a.edit is not None, a.command is not None) for a in actions] == [
        ("fix", True, False), ("run", False, True), ("later", False, False)]
    assert actions[1].command == {"title": "run", "command": "x.run", "arguments": [1]}


def lines_of(app):
    return list(editor(app).document.lines)


@pytest.fixture
def messy(code):
    (code / "messy.py").write_text("a=1\nb  =   2   \nc = 3\n")
    return code


def test_format_lays_the_text_out_as_the_server_does_in_one_undo_step(messy):
    app = navigator(messy)
    seen = {}
    run_app(app, [editing(messy / "messy.py"), IDLE, READY, at(1, 3),
                  KeyEvent("l", ctrl=True, alt=True), Until(lambda a: lines_of(a)[0] == "a = 1", timeout=5.0),
                  lambda a: seen.update(after=lines_of(a), at=(editor(a).line, editor(a).col)),
                  KeyEvent("z", ctrl=True), lambda a: seen.update(undone=lines_of(a))])
    assert seen["after"][:3] == ["a = 1", "b = 2", "c = 3"]
    assert seen["at"][0] == 1
    assert seen["undone"][:3] == ["a=1", "b  =   2   ", "c = 3"]


def test_with_a_block_only_its_lines_are_formatted(messy):
    app = navigator(messy)
    seen = {}

    def mark(app):
        ed = editor(app)
        ed.focus()
        ed._set_block(Pos(1, 0), Pos(1, 3))

    run_app(app, [editing(messy / "messy.py"), IDLE, READY, mark,
                  KeyEvent("l", ctrl=True, alt=True), Until(lambda a: lines_of(a)[1] == "b = 2", timeout=5.0),
                  lambda a: seen.update(after=lines_of(a))])
    assert seen["after"][:2] == ["a=1", "b = 2"]


def test_rename_changes_every_use_in_every_file_and_leaves_them_unsaved(code):
    from navigator.widgets.editor.edit_window import EditWindow
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    app = navigator(code)
    seen = {}

    def windows(app):
        return {w.editor.path.name: w for w in app.shell.desktop.windows() if isinstance(w, EditWindow)}

    def asked(app):
        seen["offered"] = app.modal.line.value

    run_app(app, [editing(code / "main.py"), IDLE, READY, at(2, 9),
                  KeyEvent("f6", shift=True), Until(lambda a: isinstance(a.modal, EditLineDialog), timeout=5.0), asked,
                  *typed("assist"), KeyEvent("enter"),
                  Until(lambda a: "lib.py" in windows(a) and "assist" in windows(a)["main.py"].editor.document.lines[2],
                        timeout=5.0), IDLE,
                  lambda a: seen.update(main=list(windows(a)["main.py"].editor.document.lines),
                                        lib=list(windows(a)["lib.py"].editor.document.lines),
                                        unsaved=windows(a)["lib.py"].editor.modified,
                                        front=a.shell.desktop.active_window.editor.path.name)])
    assert seen["offered"] == "helper"
    assert seen["main"][:3] == ["from lib import assist", "", "value = assist()"]
    assert seen["lib"][0] == "def assist(first, second):"
    assert seen["unsaved"] is True
    assert seen["front"] == "main.py"
    assert (code / "lib.py").read_text().startswith("def helper")


def choose_action(index):
    from navml.widgets.menu.popup_menu import PopupMenu

    return [KeyEvent("enter", alt=True), Until(lambda a: isinstance(a.modal, PopupMenu), timeout=5.0),
            *[KeyEvent("down")] * index, KeyEvent("enter")]


def test_a_quick_fix_makes_its_edit(place):
    app = navigator(place)
    seen = {}

    def look(app):
        seen["items"] = [item.text for item in app.modal.menu.children]

    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, at(1, 7),
                  KeyEvent("enter", alt=True),
                  Until(lambda a: a.modal is not None and hasattr(a.modal, "menu"), timeout=5.0), look,
                  KeyEvent("enter"), Until(lambda a: lines_of(a)[1] == "bad = 0", timeout=5.0)])
    assert seen["items"] == ["Replace XXX with 0", "Add a TODO above", "Upper-case this line"]


def test_a_command_action_s_edit_comes_back_from_the_server_and_is_made(place, log):
    app = navigator(place)
    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, at(1, 7), *choose_action(1),
                  Until(lambda a: lines_of(a)[1] == "# TODO", timeout=5.0), IDLE, lambda a: None])
    answer = next(m for m in sent(log) if m.get("id") == "apply-1")
    assert answer["result"] == {"applied": True}
    assert any(m.get("method") == "workspace/executeCommand" for m in sent(log))


def test_an_action_without_an_edit_is_resolved_first(place):
    app = navigator(place)
    run_app(app, [editing(place / "m.py"), IDLE, REPORTED, at(2, 0), *choose_action(1),
                  Until(lambda a: lines_of(a)[2] == "OK = 2", timeout=5.0)])


def test_a_completion_brings_its_import_in_the_same_undo_step(code):
    (code / "other.py").write_text("x = 1\n")
    app = navigator(code)
    seen = {}
    run_app(app, [editing(code / "other.py"), IDLE, READY, at(1, 0), *typed("hel"), CTRL_SPACE,
                  Until(lambda a: lines_of(a)[0].startswith("from"), timeout=5.0),
                  lambda a: seen.update(lines=lines_of(a), at=(editor(a).line, editor(a).col)),
                  KeyEvent("z", ctrl=True), lambda a: seen.update(undone=lines_of(a))])
    assert seen["lines"][:3] == ["from lib import helper", "x = 1", "helper(first, second)"]
    assert seen["at"] == (2, len("helper(first, second)"))
    assert seen["undone"][:2] == ["x = 1", "hel"]


def test_the_context_menu_offers_the_language_server_s_commands(code):
    app = navigator(code)
    seen = {}

    def look(app):
        ed = editor(app)
        menu = ed.context_menu()
        _contribute(ed, menu)
        server = next(entry for entry in menu.children if getattr(entry, "text", "") == "Language server t~o~ols")
        seen["items"] = [item.text for item in server.children if getattr(item, "command", None) is not None]
        seen["enabled"] = {item.text: app.command_enabled(item.command, ed)
                           for item in server.children if getattr(item, "command", None) is not None}

    run_app(app, [editing(code / "main.py"), IDLE, READY, at(2, 9), look])
    assert seen["items"] == ["Go to ~d~efinition", "Find ~r~eferences...", "Go ~b~ack", "Symbol ~i~nfo",
                             "Re~n~ame...", "~A~ctions...", "~F~ormat", "~C~omplete", "Para~m~eter info",
                             "Ne~x~t problem", "~P~revious problem", "Probl~e~ms..."]
    enabled = seen["enabled"]
    assert enabled["Go to ~d~efinition"] and enabled["Re~n~ame..."] and enabled["~F~ormat"]
    assert not enabled["Go ~b~ack"]  # nothing to go back to yet
    assert not enabled["Ne~x~t problem"]  # main.py has no problems




# -- as a plugin -----------------------------------------------------------------------------------------


def test_its_menus_are_where_they_were(place):
    from conftest import started
    from navigator.widgets.editor.commands import SwitchHiLine, SwitchLineNumbers
    from navigator.widgets.shell.commands import EditMacros
    from navigator_plugin_lsp import EditLSP
    from navigator_plugin_lsp.commands import SwitchLanguageServer

    app = navigator(place)
    seen = {}

    def look(app):
        window = app.shell.desktop.active_window
        entries = window.edit_menu.children
        at = next(n for n, entry in enumerate(entries) if entry is window.edit_menu_paragraph)
        seen["before_paragraph"] = getattr(entries[at - 1], "text", "")
        options = [getattr(entry, "command", None) for entry in window.edit_menu_options.children]
        at = options.index(SwitchLanguageServer)
        seen["switch"] = (options[at - 1], options[at + 1])
        top = [getattr(entry, "command", None) for entry in app.shell.menu.options.children]
        seen["file_edit"] = top[top.index(EditLSP) - 1]

    run_app(app, [Until(started), editing(place / "m.py"), IDLE, look])
    assert seen["before_paragraph"] == "Language ser~v~er"
    assert seen["switch"] == (SwitchLineNumbers, SwitchHiLine)
    assert seen["file_edit"] is EditMacros


def test_an_old_key_binding_line_is_read_without_a_word(tmp_path):
    """``keybindings.ini`` was written whole when these were Navigator's: its lines for them say nothing."""
    from navigator.__main__ import Navigator
    from navigator.lib.config import keybindings

    file = tmp_path / "keybindings.ini"
    file.write_text("[editor]\ngoto_definition = f12\ncode_actions = alt+enter\nno_such_thing = f9\n")
    _assignments, warnings = keybindings.read(file, keybindings.sections(Navigator))
    assert len(warnings) == 1 and "no_such_thing" in warnings[0]


def test_the_switch_for_new_editors_is_the_plugins_own(place):
    app = navigator(place)
    seen = {}
    run_app(app, [lambda a: seen.update(section=type(SETTINGS.plugin_lsp).name,
                                        enabled=SETTINGS.plugin_lsp.enabled)])
    assert seen == {"section": "plugin_lsp", "enabled": True}
