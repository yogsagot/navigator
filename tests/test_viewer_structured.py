"""F3's structured view: a JSON, YAML, TOML or XML file's data as a tree (a
departure, asked for) -- the model in ``navigator/lib/viewer/structured.py``
and ``StructWindow``."""

from __future__ import annotations

import pytest

from conftest import FakeTerminal, IDLE, run_app, settle, Until
from navkit.events import KeyEvent
from navkit.screen import ScreenBuffer

from navigator.__main__ import Navigator
from navigator.lib.viewer import structured
from navigator.lib.viewer.structured import ParseFailed, find, kind_by_name, parse, path, walk


def keys(node):
    return [(child.key, child.kind, child.text) for child in node.children()]


# -- the model ---------------------------------------------------------------------


def test_json_keeps_order_and_duplicate_keys():
    root = parse(b'{"b": 1, "a": true, "b": null, "s": "x", "f": 1.5}', "json")
    assert keys(root) == [("b", "number", "1"), ("a", "bool", "true"), ("b", "null", "null"),
                          ("s", "string", "x"), ("f", "number", "1.5")]


def test_json_with_a_bom_and_json_lines():
    assert parse(b'\xef\xbb\xbf[1, 2]', "json").count == 2
    root = parse(b'{"a": 1}\n\n{"a": 2}\n', "jsonl")
    assert root.kind == "array" and [c.children()[0].text for c in root.children()] == ["1", "2"]


def test_toml_tables_and_dates():
    root = parse(b'[server]\nport = 8080\nwhen = 1979-05-27\n', "toml")
    assert keys(root.children()[0]) == [("port", "number", "8080"), ("when", "date", "1979-05-27")]


def test_yaml_keeps_tags_places_and_aliases():
    root = parse(b"base: &b\n  x: 1\ncopy: *b\nref: !Ref thing\n", "yaml")
    base, copy, ref = root.children()
    assert keys(base) == [("x", "number", "1")] and keys(copy) == [("x", "number", "1")]
    assert (ref.kind, ref.text) == ("tagged", "!Ref thing")
    assert ref.offset == len(b"base: &b\n  x: 1\ncopy: *b\n")
    # The alias is the node it names: a walk passes it, and does not open it again.
    assert len(list(walk(root))) == 5


def test_yaml_documents_become_a_list():
    root = parse(b"a: 1\n---\n- 2\n", "yaml")
    assert root.kind == "array" and root.count == 2


def test_a_yaml_alias_holding_itself_ends():
    root = parse(b"a: &a\n  - *a\n", "yaml")
    assert len(list(walk(root))) == 3


def test_xml_attributes_text_and_elements():
    root = parse(b'<cfg xmlns="urn:x"><s port="1">hi</s><s/><!-- no --></cfg>', "xml")
    assert root.key == "cfg" and root.count == 2
    first = root.children()[0]
    assert keys(first) == [("port", "attribute", "1"), ("#text", "text", "hi")]
    assert path(first.children()[0]) == "/cfg/s[1]/@port"
    assert path(root.children()[1]) == "/cfg/s[2]"


def test_paths_quote_what_is_not_a_name():
    root = parse(b'{"servers": [{"odd key": {"host": 1}}]}', "json")
    host = root.children()[0].children()[0].children()[0].children()[0]
    assert path(host) == '.servers[0]."odd key".host'
    assert path(root) == "."


def test_values_copy_as_their_formats_text():
    root = parse(b'{"a": {"b": [1, 2]}}', "json")
    assert root.children()[0].value().replace(" ", "").replace("\n", "") == '{"b":[1,2]}'
    xml = parse(b"<a><b x='1'/></a>", "xml")
    assert xml.children()[0].value() == '<b x="1" />'


@pytest.mark.parametrize("data, kind, line, column", [
    (b'{\n  "a": ,\n}', "json", 2, 8),
    (b"a: [1,\n", "yaml", 2, 1),
    (b"a = 1\nb = \n", "toml", 2, 5),
    (b"<a>\n<b></a>", "xml", 2, 6),
])
def test_parse_errors_say_where(data, kind, line, column):
    with pytest.raises(ParseFailed) as caught:
        parse(data, kind)
    assert (caught.value.line, caught.value.column) == (line, column)
    assert caught.value.offset == data.index(b"\n") + 1


def test_the_masks_and_the_extension_say_the_format():
    masks = "*.json;*.yml;*.toml;*.xml;*.svg;*.jsonl"
    assert [kind_by_name(n, masks) for n in ("a.JSON", "b.yml", "c.toml", "d.svg", "e.jsonl", "f.txt")] == [
        "json", "yaml", "toml", "xml", "jsonl", None]


def test_find_looks_in_keys_and_values_both_ways():
    root = parse(b'{"Host": "a", "list": ["myhost", {"host": 2}]}', "json")
    first = find(root, None, "host")
    assert path(first) == ".Host"
    second = find(root, first, "host")
    assert path(second) == ".list[0]"
    assert path(find(root, second, "host")) == ".list[1].host"
    assert path(find(root, None, "Host", case=True)) == ".Host"
    assert find(root, find(root, None, "Host", case=True), "Host", case=True) is None
    assert path(find(root, None, "host", backward=True)) == ".list[1].host"


# -- the window ----------------------------------------------------------------------


@pytest.fixture
def data_dir(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "a.json").write_text('{"servers": [{"host": "alpha", "port": 22}], "debug": false}\n')
    return tmp_path


def screen_text(app) -> str:
    buffer = ScreenBuffer(80, 24)
    app.shell.layout(80, 24)
    settle()
    app.shell.render_tree(buffer)
    return "\n".join("".join(buffer.get(x, y)[0] or " " for x in range(80)) for y in range(24))


def active(app):
    return app.shell.desktop.active_window


def test_shift_f3_shows_the_tree_and_back(data_dir):
    from navigator.widgets.viewer.file_window import FileWindow
    from navigator.widgets.viewer.struct_window import StructWindow

    app = Navigator(data_dir, data_dir, terminal=FakeTerminal(80, 24))
    copied = []
    app.copy_to_clipboard = copied.append
    seen = {}
    run_app(app, [
        KeyEvent("end"), KeyEvent("f3"), IDLE,
        lambda a: seen.update(mark=screen_text(a)),
        KeyEvent("shift+f3"),
        Until(lambda a: isinstance(active(a), StructWindow)),
        lambda a: seen.update(tree=screen_text(a)),
        KeyEvent("down"), KeyEvent("right"), KeyEvent("right"),
        KeyEvent("ctrl+insert"),
        lambda a: seen.update(path=screen_text(a)),
        KeyEvent("shift+f3"),
        Until(lambda a: isinstance(active(a), FileWindow)),
    ])
    assert "{Tree}" in seen["mark"]
    tree = seen["tree"]
    assert "servers [1]" in tree and 'debug: false' in tree
    assert copied == [".servers[0].host"]
    assert '.servers[0].host' in seen["path"] and 'host: "alpha"' in seen["path"]


def test_a_file_that_is_not_what_it_says_stays_text(data_dir):
    from navigator.widgets.viewer.file_window import FileWindow

    (data_dir / "a.json").write_text('{"a":\n  oops}\n')
    app = Navigator(data_dir, data_dir, terminal=FakeTerminal(80, 24))
    seen = {}
    run_app(app, [
        KeyEvent("end"), KeyEvent("f3"), IDLE, KeyEvent("shift+f3"),
        Until(lambda a: a.modal is not None),
        lambda a: seen.update(prompt=screen_text(a), window=active(a)),
    ])
    assert isinstance(seen["window"], FileWindow)
    assert "Line 2, column 3" in seen["prompt"]


# -- HTML, through View > Data tree ------------------------------------------------------


def tags(node, depth=0):
    """The tree as ``depth tag`` and ``depth #text`` lines, attributes left out."""
    lines = []
    for child in node.children():
        if child.kind == "element":
            lines.append(f"{depth} {child.key}")
            lines.extend(tags(child, depth + 1))
        elif child.kind == "text":
            lines.append(f"{depth} '{child.text}'")
    return lines


def test_html_is_built_as_a_browser_forgives_it():
    root = parse(b"<!doctype html><html><body><ul><li>one<li>two <b>bold</b> tail</ul>"
                 b"<p>a<p>b<br>c<table><tr><td>1<td>2<tr><td>3</table></body></html>", "html")
    assert root.key == "html"
    assert tags(root) == [
        "0 body",
        "1 ul", "2 li", "3 'one'", "2 li", "3 'two'", "3 b", "4 'bold'", "3 'tail'",
        "1 p", "2 'a'",
        "1 p", "2 'b'", "2 br", "2 'c'",
        "1 table", "2 tr", "3 td", "4 '1'", "3 td", "4 '2'", "2 tr", "3 td", "4 '3'",
    ]


def test_html_attributes_entities_and_stray_end_tags():
    root = parse(b'<div id="x" hidden>a &amp; b</span></div>', "html")
    assert [(c.key, c.kind, c.text) for c in root.children()] == [
        ("id", "attribute", "x"), ("hidden", "attribute", ""), ("#text", "text", "a & b")]
    assert path(root.children()[0]) == "/div/@id"


def test_what_data_tree_reads_a_file_as():
    from navigator.lib.viewer.structured import kind_for

    assert kind_for("page.html") == "html" and kind_for("page.HTM") == "html"
    assert kind_for("notes", b"  {\"a\": 1}") == "json"
    assert kind_for("notes", b"<?xml version='1.0'?>") == "xml"
    assert kind_for("notes", b"<!DOCTYPE html>") == "html"
    assert kind_for("notes", b"key: value") == "yaml"


def test_the_view_menu_opens_an_html_page_as_a_tree(data_dir):
    from navigator.widgets.viewer.commands import ViewAsTree
    from navigator.widgets.viewer.file_window import FileWindow
    from navigator.widgets.viewer.struct_window import StructWindow

    (data_dir / "a.json").unlink()
    (data_dir / "page.html").write_text("<html><body><h1>Title</h1><p>text</body></html>")
    app = Navigator(data_dir, data_dir, terminal=FakeTerminal(80, 24))
    seen = {}

    def menu(a):
        window = active(a)
        assert isinstance(window, FileWindow)
        seen["enabled"] = a.command_enabled(ViewAsTree(), a.focused)
        a.spawn(window.viewer.emit(ViewAsTree()))

    run_app(app, [
        KeyEvent("end"), KeyEvent("f3"), IDLE, menu,
        Until(lambda a: isinstance(active(a), StructWindow)),
        lambda a: seen.update(screen=screen_text(a), kind=active(a).kind),
    ])
    assert seen["enabled"] and seen["kind"] == "html"
    assert "html <1>" in seen["screen"] and "body <2>" in seen["screen"]


# -- long values, wrapped ------------------------------------------------------------------


def test_wrap_line_breaks_at_a_blank_in_the_second_half_else_where_full():
    from navigator.widgets.viewer.struct_window.data_tree import wrap_line

    assert wrap_line("alpha beta gamma", 12, 12) == ["alpha beta ", "gamma"]
    assert wrap_line("x" * 25, 10, 8) == ["x" * 10, "x" * 8, "x" * 7]
    assert wrap_line("short", 10, 10) == ["short"]
    # A wide character is two columns, and never split.
    assert wrap_line("漢字漢字", 5, 5) == ["漢字", "漢字"]


def test_a_long_value_wraps_and_the_cursor_passes_its_rows(data_dir):
    import json

    from navigator.widgets.viewer.struct_window import StructWindow
    from navigator.widgets.viewer.struct_window.data_tree import ValueRow

    long = "word " * 40
    (data_dir / "a.json").write_text(json.dumps({"long": long.strip(), "next": 1}))
    app = Navigator(data_dir, data_dir, terminal=FakeTerminal(80, 24))
    seen = {}
    run_app(app, [
        KeyEvent("end"), KeyEvent("f3"), IDLE, KeyEvent("shift+f3"),
        Until(lambda a: isinstance(active(a), StructWindow)),
        lambda a: seen.update(screen=screen_text(a)),
        KeyEvent("down"), KeyEvent("down"),
        lambda a: seen.update(path=active(a).tree.path_text(),
                              more=sum(isinstance(row, ValueRow) for row in active(a).tree.items)),
    ])
    lines = seen["screen"].splitlines()
    first = next(index for index, line in enumerate(lines) if 'long: "word word' in line)
    # The rows more hang under the value, the rail carried down beside them.
    assert lines[first + 1].lstrip("║ ").startswith("│")
    assert "word word" in lines[first + 1] and "word" in lines[first + 2]
    assert seen["more"] >= 2
    # Two Downs: the root, then past every row of the long value, onto `next`.
    assert seen["path"] == ".next"


def test_the_tree_s_scroll_bar_shows_only_while_its_rows_go_past_the_view(data_dir):
    """As the viewer's, the editor's and Compare files': the list's bar, only
    while there are more rows -- wrapped values' rows counted -- than show."""
    import json

    from navigator.widgets.viewer.struct_window import StructWindow

    (data_dir / "b.json").write_text(json.dumps({f"key{n}": n for n in range(40)}))
    (data_dir / "c.json").write_text(json.dumps({"long": "word " * 400}))
    app = Navigator(data_dir, data_dir, terminal=FakeTerminal(80, 24))
    seen = {}

    def tree_of(name):
        def open_it(a):
            panel = a.manager.active_panel
            panel.cursor = next(i for i, item in enumerate(panel.items) if item.name == name)
        return [open_it, KeyEvent("f3"), IDLE, KeyEvent("shift+f3"),
                Until(lambda a: isinstance(active(a), StructWindow)),
                lambda a: seen.update({name: active(a).tree.bar.visible}),
                KeyEvent("escape"), IDLE]

    run_app(app, [*tree_of("a.json"), *tree_of("b.json"), *tree_of("c.json")], timeout=15)
    assert seen == {"a.json": False, "b.json": True, "c.json": True}


def test_on_a_mirrored_screen_a_key_and_its_value_read_as_one_text():
    from conftest import mounted
    from navigator.widgets.viewer.struct_window import StructWindow

    root = parse(b'{"name": "navigator", "port": 22}', "json")
    window = mounted(StructWindow(root, "a.json", "json", x=0, y=0, width=40, height=8))
    settle()
    window.tree.cursor = 1
    settle()
    rows = []
    for rtl in (False, True):
        buffer = ScreenBuffer(40, 8)
        buffer.rtl = rtl
        window.render_tree(buffer)
        if rtl:
            buffer = buffer.mirrored()
        rows.append(["".join(buffer.get(x, y)[0] or " " for x in range(40)) for y in range(8)])
    left, right = rows
    # The cursor's row (``name``) keeps its highlight's blank by the branch.
    assert any('├── name: "navigator"' in row for row in left)
    assert any("└───port: 22" in row for row in left)
    # Drawn apart, the value was a paragraph of its own: ``: "navigator"name``.
    assert any('name: "navigator" ──├' in row for row in right)
    assert any("port: 22───└" in row for row in right)


# -- a plugin's tree of Python values --------------------------------------------------------


def test_from_python_makes_branches_when_opened_and_paths_as_jq():
    root = structured.from_python({"Header": {"Machine": "x86-64"}, "Symbols": ["main", "printf"]})
    assert root.kind == "object" and root.count == 2 and root._children is None
    header, symbols = root.children()
    assert symbols.count == 2 and symbols._children is None
    printf = symbols.children()[1]
    assert printf.text == "printf" and structured.path(printf) == ".Symbols[1]"
    assert '"Machine": "x86-64"' in header.value()
    with pytest.raises(ValueError):
        structured.from_python({}, "yaml")


def test_a_struct_window_of_another_kind_is_listed_by_its_own_name():
    from navigator.widgets.viewer.struct_window.struct_window import StructWindow

    window = StructWindow(structured.from_python({"a": 1}), "/bin/true", "json", kind_name="ELF")
    assert window.list_name() == "ELF View - /bin/true"
    assert StructWindow(structured.from_python({}), "/x.json", "json").list_name() == "JSON View - /x.json"
