"""What a plugin can add to Navigator's domains: connections, archive formats, F3, ini data and panels."""

from __future__ import annotations

import asyncio
import io
import sys
import textwrap
from pathlib import Path

import pytest

from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.__main__ import Navigator
from navigator.lib.plugins import Plugins
from tests.conftest import LISTED, FakeTerminal, Until, run_app
from tests.plugin_kit import write_plugin


def navigator(path: Path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(100, 24))


# -- connections ---------------------------------------------------------------------------------


def test_a_registered_scheme_is_spoken_named_and_taken_away_with_its_connections():
    from navigator.lib.drives import Drive, location, mounted, sessions
    from navigator.lib.drives.location import Location, Site

    class Fake(Drive):
        def __init__(self, site):
            self.site = site

        def close(self):
            pass

    module = type(sys)("fake_scheme_module")
    module.available = lambda: None
    module.connect = lambda site, answers: Fake(site)
    sys.modules["fake_scheme_module"] = module
    try:
        sessions.register_scheme("memfs", "fake_scheme_module", sign="MEMFS", name="Memory FS", hint="memfs-extra",
                                 as_written=True)
        assert sessions.module_name("memfs") == "fake_scheme_module"
        assert sessions.is_connection("memfs") and sessions.available("memfs") is None
        assert sessions.protocol_sign("memfs") == "MEMFS" and sessions.protocol_name("memfs") == "Memory FS"
        assert "memfs" in location.AS_WRITTEN
        assert Location.parse("memfs://My%20Host/dir").site.host == "My Host"
        site = Site("memfs", "", "My Host")
        sessions.SESSIONS.connect(site)
        assert sessions.SESSIONS.is_open(site)
        sessions.unregister_scheme("memfs")
        assert not sessions.SESSIONS.is_open(site) and not [d for d in mounted() if d.site == site]
        assert sessions.module_name("memfs") is None and "memfs" not in location.AS_WRITTEN
        assert "memfs" not in sessions.PROTOCOLS and "memfs" not in sessions.EXTRA_HINT
    finally:
        del sys.modules["fake_scheme_module"]


def test_a_scheme_must_be_new_and_a_link_entry_whole():
    from navigator.lib.drives import sessions

    for taken in ("sftp", "mtp", "webdav", "trash", "file"):
        with pytest.raises(ValueError, match="spoken already"):
            sessions.register_scheme(taken, "x")
    with pytest.raises(ValueError, match="not a URL scheme"):
        sessions.register_scheme("Not A Scheme", "x")
    with pytest.raises(ValueError, match="a connect function or a link manager"):
        sessions.register_scheme("half", "x", caption="New ~H~alf link...")
    with pytest.raises(ValueError, match="needs a caption"):
        sessions.register_scheme("nameless", "x", manager=True)

    async def connect(shell, panel):
        return True

    with pytest.raises(TypeError, match="async def"):
        sessions.register_scheme("sync", "x", caption="New", connect=lambda shell, panel: True)
    with pytest.raises(ValueError, match="link manager to pick the place"):
        sessions.register_scheme("shellonly", "x", caption="Shell only", connect=connect, shell=lambda l: ["sh"])
    sessions.register_scheme("whole", "x", caption="New ~W~hole link...", connect=connect, owner="p")
    with pytest.raises(ValueError, match="spoken already"):
        sessions.register_scheme("whole", "x")


def test_a_plugins_link_is_listed_in_the_box_and_runs_its_own_connect(tmp_path):
    from navigator.lib.drives import sessions
    from navigator.widgets.manager.manager.helpers import link_section
    from navml.widgets.menu.sub_menu import SubMenu

    asked = []

    async def connect(shell, panel):
        asked.append((type(shell).__name__, panel))
        return True

    module = type(sys)("faint_module")
    module.available = lambda: "needs the faint program"
    sys.modules["faint_module"] = module
    try:
        sessions.register_scheme("faint", "faint_module", sign="FAINT", hint="faint-cli",
                                 caption="New ~F~aint link...", connect=connect, owner="p")
        menu = SubMenu()
        found = link_section(menu)
        link = menu.entry("Link")
        item = next(each for each in link.entries() if getattr(each, "text", "").startswith("New ~F~aint"))
        assert found[id(item)] == "faint"
        assert item.disabled and item.key == "faint-cli" and "needs the faint program" in item.tooltip
        app = navigator(tmp_path)
        run_app(app, [lambda a: a.shell.spawn(a.shell.navy_link(a.manager.left, scheme="faint")),
                      Until(lambda a: asked)])
        assert asked == [("Shell", app.manager.left)]
    finally:
        del sys.modules["faint_module"]


# -- archives ------------------------------------------------------------------------------------


MAGIC = b"TOYARC1\n"


def make_toy(path: Path, members: dict[str, bytes]) -> Path:
    path.write_bytes(MAGIC + b"\n".join(f"{name}={len(data)}".encode() for name, data in members.items()) + b"\n"
                     + b"".join(members.values()))
    return path


def toy_reader():
    from navigator.lib.drives.arctool import ToolInfo
    from navigator.lib.drives.members import ListedArchive

    class Toy(ListedArchive):
        def __init__(self, path):
            raw = path.read_bytes()[len(MAGIC):]
            head, _, body = raw.partition(b"\n\n") if b"\n\n" in raw else (raw, b"", b"")
            lines = []
            for line in raw.split(b"\n"):
                if b"=" in line:
                    lines.append(line)
            sizes = [(line.split(b"=")[0].decode(), int(line.split(b"=")[1])) for line in lines]
            data = raw[sum(len(line) + 1 for line in lines):]
            self.data, members, at = {}, [], 0
            for name, size in sizes:
                self.data[name] = data[at:at + size]
                at += size
                members.append(ToolInfo(name, False, size=size, mtime=1.0, mode=0o644, ref=name))
            super().__init__(members)

        def open(self, info):
            return io.BytesIO(self.data[info.ref])

    return Toy


def test_a_plugins_archive_format_is_listed_read_and_read_only(tmp_path):
    from navigator.lib.appearance import filetypes
    from navigator.lib.drives import Location, archive

    Toy = toy_reader()
    archive.register_reader("toy", lambda path, head: head.startswith(MAGIC), lambda path, job: Toy(path),
                            masks="*.toy", owner="p")
    path = make_toy(tmp_path / "a.toy", {"one.txt": b"first", "dir/two.txt": b"second!"})
    assert filetypes.group_of("a.toy") == "archive"
    drive = archive.open_archive(Location.of(path))
    assert drive.kind == "toy" and "toy" in archive.READ_ONLY_KINDS
    names = {name for name, _ in drive.children(drive.at("/"))}
    assert names == {"one.txt", "dir"}
    with drive.open_read(drive.at("/dir/two.txt")) as stream:
        assert stream.read() == b"second!"
    assert drive.capabilities == frozenset()  # read-only: nothing writes it
    archive.unregister_reader("toy")
    assert filetypes.group_of("a.toy") is None and "toy" not in archive.READ_ONLY_KINDS


def test_a_reader_that_says_no_or_fails_leaves_the_file_to_the_next(tmp_path, monkeypatch):
    from navigator.lib.drives import Location, archive
    from navigator.lib.system import errorlog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    HOOKS.error_sink = errorlog.append
    archive.register_reader("sniffs-badly", lambda path, head: 1 / 0, lambda path, job: None, owner="a")
    archive.register_reader("opens-badly", lambda path, head: head.startswith(MAGIC),
                            lambda path, job: (_ for _ in ()).throw(RuntimeError("cannot open")), owner="b")
    path = make_toy(tmp_path / "b.toy", {"x": b"y"})
    with pytest.raises(archive.NotAnArchive, match="cannot open"):
        archive.open_archive(Location.of(path))
    assert any("sniffing" in context for context in reported) and any("opening" in context for context in reported)
    # An ordinary zip is still a zip.
    import zipfile

    zipped = tmp_path / "ok.zip"
    with zipfile.ZipFile(zipped, "w") as file:
        file.writestr("a.txt", "a")
    assert archive.open_archive(Location.of(zipped)).kind == "zip"


def test_a_reader_may_not_take_a_kind_in_use():
    from navigator.lib.drives import archive

    for kind in ("zip", "tar", "deb", "7z", "stream", ""):
        with pytest.raises(ValueError):
            archive.register_reader(kind, lambda p, h: False, lambda p, j: None)
    archive.register_reader("fresh", lambda p, h: False, lambda p, j: None)
    with pytest.raises(ValueError):
        archive.register_reader("fresh", lambda p, h: False, lambda p, j: None)


# -- F3 ------------------------------------------------------------------------------------------


def test_a_plugin_viewer_is_asked_first_and_can_pass(tmp_path):
    from navigator.lib.viewer import registry

    (tmp_path / "a.zork").write_text("zork")
    (tmp_path / "b.zork").write_text("zork")
    seen = []

    async def passer(manager, place):
        seen.append(("passer", place.name))
        return False

    async def taker(manager, place):
        seen.append(("taker", place.name))
        return place.name == "a.zork"

    registry.register_viewer("*.ZORK", passer, owner="p")
    registry.register_viewer("*.zork", taker, owner="p")
    app = navigator(tmp_path)

    def view(name):
        def go(a):
            panel = a.manager.left
            panel.cursor = next(i for i, e in enumerate(panel.items) if e.name == name)
            a.manager.spawn(a.manager.view())
        return go

    run_app(app, [Until(lambda a: a.manager.left.items), view("a.zork"), Until(lambda a: len(seen) >= 2)])
    assert seen == [("passer", "a.zork"), ("taker", "a.zork")]
    from navigator.widgets.viewer.file_window import FileWindow

    # Taken: no text viewer opened for it.
    assert not [w for w in app.shell.desktop.windows() if isinstance(w, FileWindow)]
    seen.clear()
    run_app(navigator(tmp_path), [Until(lambda a: a.manager.left.items), view("b.zork"),
                                  Until(lambda a: len(seen) >= 2)])
    assert seen == [("passer", "b.zork"), ("taker", "b.zork")]


def test_a_failing_plugin_viewer_is_reported_and_the_file_opens_as_text(tmp_path, monkeypatch):
    from navigator.lib.system import errorlog
    from navigator.lib.viewer import registry
    from navigator.widgets.viewer.file_window import FileWindow

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    (tmp_path / "c.zork").write_text("zork")

    async def broken(manager, place):
        raise RuntimeError("viewer broke")

    registry.register_viewer("*.zork", broken, owner="p")
    app = navigator(tmp_path)

    def view(a):
        HOOKS.error_sink = errorlog.append
        panel = a.manager.left
        panel.cursor = next(i for i, e in enumerate(panel.items) if e.name == "c.zork")
        a.manager.spawn(a.manager.view())

    run_app(app, [Until(lambda a: a.manager.left.items), view,
                  Until(lambda a: any(isinstance(w, FileWindow) for w in a.shell.desktop.windows()))])
    assert any("viewer of p" in context for context in reported)


def test_a_viewer_must_be_async():
    from navigator.lib.viewer import registry

    with pytest.raises(TypeError):
        registry.register_viewer("*.x", lambda manager, place: True)


def test_a_markup_format_is_found_after_ours_labelled_and_rendered(tmp_path):
    from navigator.lib.viewer import registry
    from navigator.widgets.viewer.file_viewer.helpers import _lay_out, _renderer
    from navigator.widgets.viewer.file_viewer.markup_view import MarkupView

    def render(data, width, *, codec="utf-8", unicode=True):
        from navigator.lib.viewer.markdown import render as markdown

        return markdown(b"# " + data, width, codec=codec, unicode=unicode)

    registry.register_markup_format("plugin_p_org", "*.org", render, label="Org", short="ORG", owner="p")
    assert MarkupView.format_by_name("notes.org") == "plugin_p_org"
    assert MarkupView.format_by_name("notes.md") == "markdown"  # ours first
    assert MarkupView.format_by_name("notes.txt") == ""
    assert _renderer("plugin_p_org") is render
    path = tmp_path / "n.org"
    path.write_bytes(b"Title")
    layout = _lay_out(str(path), None, 5, "utf-8", 40, True, format="plugin_p_org")
    assert layout.rows and "title" in layout.anchors  # the plugin's render ran: its "# " made a heading
    with pytest.raises(ValueError):
        registry.register_markup_format("markdown", "*.x", render, label="x")
    with pytest.raises(ValueError):
        registry.register_markup_format("plugin_p_org", "*.x", render, label="x")


def test_a_markup_formats_own_limit_is_what_greys_markup_view():
    """A zipped document with pictures is bigger than ``RENDER_LIMIT``; its format says how big it may be."""
    from types import SimpleNamespace

    from navigator.lib.viewer import registry
    from navigator.lib.viewer.layout import RENDER_LIMIT
    from navigator.widgets.viewer.file_viewer.markup_view import MarkupView

    def render(data, width, *, codec="utf-8", unicode=True):
        raise AssertionError("not rendered here")

    registry.register_markup_format("plugin_p_small", "*.small", render, label="Small", owner="p")
    registry.register_markup_format("plugin_p_big", "*.big", render, label="Big", owner="p", limit=64 << 20)
    size = RENDER_LIMIT + 1

    def can(format):
        return MarkupView.can_render.fget(SimpleNamespace(render_format=format, source=object(), size=size))

    assert not can("plugin_p_small")  # no limit given: the text formats'
    assert can("plugin_p_big")
    with pytest.raises(ValueError):
        registry.register_markup_format("plugin_p_bad", "*.bad", render, label="Bad", limit=-1)


# -- layered ini data ----------------------------------------------------------------------------


def test_a_layer_comes_after_the_users_own_sections(tmp_path, monkeypatch):
    from navigator.lib.config import associations

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    (tmp_path / "navigator").mkdir()
    (tmp_path / "navigator" / "extensions.ini").write_text("[*.mine]\nOpen = mine-open !.!\n")
    associations.add_layer(associations.EXTENSIONS, "[*.mine;*.plug]\nOpen = plugin-open !.!\n", "p")
    groups = associations.read(associations.EXTENSIONS)
    assert [group.name for group in groups] == ["*.mine", "*.mine;*.plug"]
    first = associations.for_file(groups, "a.mine")
    assert first.name == "*.mine"  # the user's wins
    assert associations.for_file(groups, "a.plug").name == "*.mine;*.plug"
    assert associations.remove_layers("p") == 1
    assert [group.name for group in associations.read(associations.EXTENSIONS)] == ["*.mine"]


def test_a_layer_may_be_a_path_and_a_broken_one_costs_only_itself(tmp_path, monkeypatch):
    from navigator.lib.config import associations
    from navigator.lib.system import errorlog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    HOOKS.error_sink = errorlog.append
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "cfg"))
    path = tmp_path / "viewers.ini"
    path.write_text("[*.vv]\nView = viewer !.!\n")
    associations.add_layer(associations.VIEWERS, path, "p")
    associations.add_layer(associations.VIEWERS, "[unclosed\n", "q")
    associations.add_layer(associations.VIEWERS, tmp_path / "missing.ini", "r")
    groups = associations.read(associations.VIEWERS)
    assert [group.name for group in groups] == ["*.vv"]
    assert len(reported) == 2
    with pytest.raises(ValueError, match="takes no layers"):
        associations.add_layer("menu.ini", "", "p")


def test_highlight_layers_follow_the_users_file_and_invalidate_the_cache(tmp_path, monkeypatch):
    from navigator.lib import highlight
    from navigator.lib.config import associations

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    (tmp_path / "navigator").mkdir()
    (tmp_path / "navigator" / "highlight.ini").write_text("[*.mine]\nlexer = python\n")
    before = highlight.read_rules()
    assert [masks for masks, _ in before.masks] == [("*.mine",)]
    associations.add_layer(associations.HIGHLIGHT, "[*.plug]\nlexer = rust\n", "p")
    after = highlight.read_rules()
    assert [masks for masks, _ in after.masks] == [("*.mine",), ("*.plug",)]
    associations.remove_layers("p")
    assert [masks for masks, _ in highlight.read_rules().masks] == [("*.mine",)]


def test_a_plugins_own_file_is_seeded_takes_layers_and_goes_with_it(tmp_path, monkeypatch):
    from navigator.lib.config import associations
    from navigator.lib.plugins import Host

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    host = Host("demo")
    path = host.register_config_file("demo.ini", "[*.x]\nkey = template\n")
    assert path == tmp_path / "navigator" / "demo.ini" and path.read_text() == "[*.x]\nkey = template\n"
    path.write_text("[*.x]\nkey = mine\n")
    associations.add_layer("demo.ini", "[*.y]\nkey = layered\n", "other")
    assert [text for _, text in associations.layer_texts("demo.ini")] == ["[*.y]\nkey = layered\n"]
    with pytest.raises(ValueError):
        host.register_config_file("highlight.ini", "")
    host.close()
    associations.remove_layers("other")
    assert "demo.ini" not in associations.TEMPLATES and "demo.ini" not in associations.LAYERABLE
    assert path.read_text() == "[*.x]\nkey = mine\n"  # the user's, kept


# -- panels --------------------------------------------------------------------------------------


def test_a_plugin_column_is_shown_titled_dropped_first_and_taken_away(tmp_path):
    from navigator.lib.appearance import panel_extras

    (tmp_path / "alpha.txt").write_text("a")
    panel_extras.register_column("plugin_p_len", "Len", 4, lambda entry: str(len(entry.name)),
                                 description="The name's length", owner="p")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(160, 24))
    seen = {}

    def look(a):
        panel = a.manager.left
        panel.view_mode = "detailed"
        seen["keys"] = [key for key, _, _ in panel.detail_columns]
        seen["heading"] = panel.heading("plugin_p_len")
        seen["text"] = panel.column_text("plugin_p_len", next(e for e in panel.items if e.name == "alpha.txt"))
        seen["description"] = panel.column_description("plugin_p_len")
        seen["sort"] = panel.sort_by_column("plugin_p_len")
        panel_extras.unregister_column("plugin_p_len")

    run_app(app, [Until(lambda a: a.manager.left.items), look, lambda a: seen.update(
        after=[key for key, _, _ in a.manager.left.detail_columns])])
    assert "plugin_p_len" in seen["keys"] and seen["keys"][0] == "name"
    assert seen["heading"] == "Len" and seen["text"] == "9"
    assert seen["description"] == "The name's length" and seen["sort"] is False
    assert "plugin_p_len" not in seen["after"]


def test_a_narrow_panel_drops_the_plugins_column_before_ours(tmp_path):
    from navigator.lib.appearance import panel_extras

    panel_extras.register_column("plugin_p_wide", "Wide", 30, lambda entry: "x", owner="p")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(60, 20))
    seen = []

    def look(a):
        panel = a.manager.left
        panel.view_mode = "detailed"
        seen.extend(key for key, _, _ in panel.detail_columns)

    run_app(app, [Until(lambda a: a.manager.left.items), look])
    assert "plugin_p_wide" not in seen and "size" in seen


def test_a_failing_column_shows_a_blank_and_is_reported(tmp_path, monkeypatch):
    from navigator.lib.appearance import panel_extras
    from navigator.lib.system import errorlog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    HOOKS.error_sink = errorlog.append
    column = panel_extras.register_column("plugin_p_bad", "Bad", 4, lambda entry: 1 / 0, owner="p")
    assert panel_extras.column_text(column, object()) == ""
    assert any("panel column plugin_p_bad of p" in context for context in reported)
    with pytest.raises(ValueError):
        panel_extras.register_column("size", "x", 4, str)
    with pytest.raises(ValueError):
        panel_extras.register_column("plugin_p_narrow", "x", 0, str)


def test_a_decoration_takes_a_cell_where_it_applies_and_draws_its_mark(tmp_path):
    from navigator.lib.appearance import panel_extras

    (tmp_path / "keep.txt").write_text("a")
    (tmp_path / "skip.txt").write_text("a")
    panel_extras.register_decoration(
        "plugin_p_flag", lambda panel, entry: ("!", "modified") if entry.name == "keep.txt" else None,
        when=lambda panel: panel.location.is_local, owner="p")
    app = navigator(tmp_path)
    seen = {}

    def look(a):
        panel = a.manager.left
        seen["cells"] = panel.mark_cells
        seen["decoration"] = panel.decoration_cells
        keep = next(e for e in panel.items if e.name == "keep.txt")
        skip = next(e for e in panel.items if e.name == "skip.txt")
        found = panel_extras.active(panel)
        seen["marks"] = [panel_extras.mark_of(found[0], panel, keep), panel_extras.mark_of(found[0], panel, skip)]
        panel_extras.unregister_decoration("plugin_p_flag")

    run_app(app, [Until(lambda a: a.manager.left.items), look, lambda a: seen.update(after=a.manager.left.mark_cells)])
    # Its cell and a blank before the divider.
    assert seen["cells"] == seen["decoration"] == 2 and seen["marks"] == [("!", "modified"), None]
    assert seen["after"] == 0


def test_the_decoration_is_painted_at_the_end_of_the_name(tmp_path):
    from navigator.lib.appearance import panel_extras

    (tmp_path / "keep.txt").write_text("a")
    panel_extras.register_decoration("plugin_p_flag", lambda panel, entry: ("#", "modified"), owner="p")
    app = navigator(tmp_path)
    terminal = app.terminal
    run_app(app, [Until(lambda a: a.manager.left.items), Until(lambda a: any("#" in frame for frame in terminal.frames))])
    assert any("#" in frame for frame in terminal.frames)


# -- through the Host ----------------------------------------------------------------------------


def test_the_host_registers_and_takes_all_of_it_away(tmp_path):
    from navigator.lib.appearance import filetypes, panel_extras
    from navigator.lib.config import associations
    from navigator.lib.drives import archive, sessions
    from navigator.lib.viewer import registry

    folder = tmp_path / "plugins"
    folder.mkdir()
    write_plugin(folder, "dom", textwrap.dedent('''
        import io, sys

        async def connect(shell, panel):
            return True

        async def view(manager, place):
            return False

        def render(data, width, *, codec="utf-8", unicode=True):
            raise NotImplementedError

        def register(host):
            host.register_scheme("domfs", __name__, sign="DOM", name="Dom", caption="New ~D~om link...", connect=connect)
            host.register_archive_reader("domarc", lambda path, head: False, lambda path, job: None, masks="*.dom")
            host.register_viewer("*.dom", view)
            host.fmt = host.register_markup_format("dom", "*.domdoc", render, label="Dom")
            host.add_config_layer("highlight.ini", "[*.dom]\\nlexer = python\\n")
            host.column = host.register_panel_column("len", "Len", 4, lambda entry: "1")
            host.deco = host.register_panel_decoration("flag", lambda panel, entry: None)

        available = lambda: None
        '''))
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    plugin = found.get("dom")
    assert plugin.state == "registered", plugin.error
    host = plugin.host
    assert host.fmt == "plugin_dom_dom" and host.column == "plugin_dom_len" and host.deco == "plugin_dom_flag"
    assert "domfs" in sessions.SCHEMES and sessions.link_entry("domfs") is not None
    assert "domarc" in archive.READ_ONLY_KINDS and filetypes.group_of("x.dom") == "archive"
    assert registry.viewers_for("x.dom") and "plugin_dom_dom" in registry.MARKUP_FORMATS
    assert associations.layer_texts("highlight.ini")
    assert host.column in panel_extras.COLUMNS and host.deco in panel_extras.DECORATIONS
    asyncio.run(found.stop(object()))
    assert "domfs" not in sessions.SCHEMES and sessions.link_entry("domfs") is None
    assert "domarc" not in archive.READ_ONLY_KINDS and filetypes.group_of("x.dom") is None
    assert not registry.viewers_for("x.dom") and not registry.MARKUP_FORMATS
    assert not associations.layer_texts("highlight.ini")
    assert not panel_extras.COLUMNS and not panel_extras.DECORATIONS


# -- columns the user hides and shows, orders, per-entry data -----------------------------------


def wide(path: Path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(220, 24))


def detail_keys(panel) -> list[str]:
    return [key for key, _, _ in panel.detail_columns]


def test_columns_setup_lists_a_plugin_column_and_unticking_keeps_it_hidden(tmp_path):
    from navigator.lib.appearance import panel_extras

    (tmp_path / "a.txt").write_text("a")
    panel_extras.register_column("plugin_p_len", "Len", 4, lambda entry: str(len(entry.name)),
                                 caption="~N~ame length", owner="p")
    panel_extras.register_column("plugin_p_off", "Off", 3, lambda entry: "x", default=False, owner="p")
    app = wide(tmp_path)
    seen = {}

    def look(a):
        box = a.modal
        seen["items"] = list(box.show.items)[-2:]
        seen["value"] = box.show.value
        box.show.value &= ~(1 << (len(box.keys_shown) - 2))  # untick *Name length*
        box.show.value |= 1 << (len(box.keys_shown) - 1)     # tick *Off*

    run_app(app, [lambda a: setattr(a.manager.left, "view_mode", "detailed"),
                  KeyEvent("k", alt=True), Until(lambda a: a.modal is not None), look, KeyEvent("enter"),
                  lambda a: seen.update(keys=detail_keys(a.manager.left), stored=a.manager.left.columns),
                  KeyEvent("k", alt=True), Until(lambda a: a.modal is not None), KeyEvent("f", alt=True),
                  lambda a: seen.update(full=detail_keys(a.manager.left))])
    assert seen["items"] == ["~N~ame length", "Off"]
    # Navigator's five boxes, then the plugins': *Name length* ticked (shown by
    # default), *Off* not (hidden by default).
    assert seen["value"] >> 5 == 0b01
    assert "plugin_p_len" not in seen["keys"] and "plugin_p_off" in seen["keys"]
    assert "-plugin_p_len" in seen["stored"] and "plugin_p_off" in seen["stored"]
    # *Full*: every plugin column, the one hidden by default too.
    assert {"plugin_p_len", "plugin_p_off"} <= set(seen["full"])


def test_an_unticked_plugin_column_is_kept_with_the_desktop_while_the_plugin_is_away(tmp_path):
    from navigator.lib.appearance import panel_extras
    from navigator.lib.config import desktop_state

    panel_extras.register_column("plugin_p_len", "Len", 4, lambda entry: "1", owner="p")
    app = wide(tmp_path)
    kept = []

    def hide(a):
        a.manager.left.columns = a.manager.left.columns | {"-plugin_p_len"}
        kept.append(desktop_state.snapshot(a.shell.desktop))

    run_app(app, [hide])
    panel_extras.unregister_column("plugin_p_len")  # the plugin away
    left = kept[0]["windows"][0]["left"]
    assert "-plugin_p_len" in left["columns"]
    other, restored = wide(tmp_path), []

    async def restore(a):
        restored.extend(await desktop_state.restore(a.shell.desktop, kept[0]))

    run_app(other, [lambda a: a.shell.spawn(restore(a)), Until(lambda a: restored)])
    assert "-plugin_p_len" in restored[0].left.columns


def test_a_plugin_order_sorts_by_its_key_from_alt_b_and_the_columns_title(tmp_path):
    from navigator.lib.appearance import panel_extras

    for name, size in (("a.txt", 3), ("b.txt", 1), ("c.txt", 2)):
        (tmp_path / name).write_text("x" * size)
    panel_extras.register_column("plugin_p_rev", "Rev", 4, lambda entry: entry.name[::-1][:3], owner="p")
    # The column's title sorts by size, smallest first: b, c, a.
    panel_extras.register_sort("plugin_p_bysize", "By ~b~ytes", lambda entry: entry.size,
                               column="plugin_p_rev", owner="p")
    app = wide(tmp_path)
    seen = {}

    def names(a):
        return [e.name for e in a.manager.left.items if e.name != ".."]

    def click_title(a):
        panel = a.manager.left
        panel.view_mode = "detailed"
        seen["clicked"] = panel.sort_by_column("plugin_p_rev")

    from navigator.widgets.manager.manager.helpers import sort_order_captions, sort_orders

    seen["alt_b"] = [caption for caption in sort_order_captions()][-2:]
    seen["orders"] = sort_orders()[-2:]
    run_app(app, [Until(lambda a: a.manager.left.items), click_title,
                  Until(lambda a: a.manager.left.sort_mode == "plugin_p_bysize"
                        and names(a) == ["b.txt", "c.txt", "a.txt"]),
                  lambda a: seen.update(arrow=a.manager.left.sort_arrow("plugin_p_rev"))])
    assert seen["clicked"] is True and seen["arrow"]
    assert seen["alt_b"] == ["By ~b~ytes", "By bytes"]
    assert seen["orders"] == [("plugin_p_bysize", False), ("plugin_p_bysize", True)]


def test_a_plugin_order_is_kept_while_the_plugin_is_away_and_alt_s_opens_on_it(tmp_path):
    from navigator.lib.appearance import panel_extras
    from navigator.lib.config import directory_settings

    (tmp_path / "a.txt").write_text("a")
    app = wide(tmp_path)
    seen = {}

    def away(a):
        panel = a.manager.left
        # A directory's record naming a plugin's order whose plugin is not loaded.
        directory_settings.assign(panel, {"sort_mode": "plugin_gone_order"})
        seen["mode"] = panel.sort_mode

    def answer(a):
        seen["title"] = a.modal.title
        seen["answer"] = a.modal.accept()

    run_app(app, [Until(lambda a: a.manager.left.items), away, KeyEvent("s", alt=True),
                  Until(lambda a: a.modal is not None), answer, KeyEvent("escape")])
    assert seen["mode"] == "plugin_gone_order"
    assert seen["answer"][0] == "plugin_gone_order"  # OK leaves the plugin's order as it is
    assert not panel_extras.known_sort("bogus") and panel_extras.known_sort("plugin_gone_order")


def test_an_annotators_data_reaches_a_column_and_a_failing_one_costs_only_itself(tmp_path, monkeypatch):
    from navigator.lib.appearance import panel_extras
    from navigator.lib.system import errorlog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    (tmp_path / "a.txt").write_text("hello")
    threads = []

    def annotate(location, entries):
        import threading

        threads.append(threading.current_thread().name)
        for entry in entries:
            entry.extra = entry.extra or {}
            entry.extra["plugin_p_first"] = entry.name[:1].upper()

    def broken(location, entries):
        raise RuntimeError("annotator broke")

    panel_extras.register_annotator("plugin_p_first", annotate, owner="p")
    panel_extras.register_annotator("plugin_q_broken", broken, owner="q")
    panel_extras.register_column("plugin_p_first", "1st", 3,
                                 lambda entry: (entry.extra or {}).get("plugin_p_first", ""), owner="p")
    # Before the app: its panels' first read is while it is built.
    HOOKS.error_sink = errorlog.append
    app = wide(tmp_path)
    seen = {}

    def look(a):
        panel = a.manager.left
        entry = next(e for e in panel.items if e.name == "a.txt")
        seen["text"] = panel.column_text("plugin_p_first", entry)

    run_app(app, [Until(lambda a: any(e.name == "a.txt" for e in a.manager.left.items)), look])
    assert seen["text"] == "A"
    assert threads and "MainThread" not in threads
    assert any("plugin_q_broken" in context for context in reported)


def test_an_annotator_with_needs_runs_only_for_a_panel_showing_its_column(tmp_path):
    """An annotator that opens each file (a picture's EXIF) runs only where its column is ticked or its
    order chosen; ticking the column reads the directory again, so the column gets its data."""
    from navigator.lib.appearance import panel_extras

    (tmp_path / "a.txt").write_text("hello")
    calls = []

    def annotate(location, entries):
        calls.append(location)
        for entry in entries:
            entry.extra = entry.extra or {}
            entry.extra["plugin_p_costly"] = "x"

    panel_extras.register_column("plugin_p_costly", "Costly", 6,
                                 lambda entry: (entry.extra or {}).get("plugin_p_costly", ""), owner="p",
                                 default=False)
    panel_extras.register_sort("plugin_p_costly_order", "Costly", lambda e: 0, owner="p")
    panel_extras.register_annotator("plugin_p_costly", annotate, owner="p",
                                    needs=("plugin_p_costly", "plugin_p_costly_order"))
    annotator = panel_extras.ANNOTATORS["plugin_p_costly"]
    assert not annotator.wanted(frozenset({"size"}), "name")
    assert annotator.wanted(frozenset({"plugin_p_costly"}), "name")
    assert annotator.wanted(frozenset(), "plugin_p_costly_order")
    assert annotator.wanted(None, None)  # not known: run
    app = wide(tmp_path)
    seen = {}

    def before(a):
        seen["before"] = len(calls)
        panel = a.manager.left
        panel.shown_columns = panel.shown_columns | {"plugin_p_costly"}

    def look(a):
        entry = next(e for e in a.manager.left.items if e.name == "a.txt")
        seen["text"] = a.manager.left.column_text("plugin_p_costly", entry)

    run_app(app, [Until(lambda a: any(e.name == "a.txt" for e in a.manager.left.items)), before,
                  Until(lambda a: len(calls) > seen["before"]), LISTED, look])
    assert seen["before"] == 0
    assert seen["text"] == "x"


def test_a_sort_key_that_raises_or_does_not_compare_still_lists(tmp_path, monkeypatch):
    from navigator.lib.appearance import panel_extras
    from navigator.lib.drives.listing import DirEntry, order_entries
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "append", lambda error, context="": None)
    HOOKS.error_sink = errorlog.append
    entries = [DirEntry(name, False, size) for name, size in (("b", 1), ("a", 2), ("c", 3))]
    panel_extras.register_sort("plugin_p_mixed", "Mixed", lambda e: "x" if e.name == "a" else 1, owner="p")
    assert [e.name for e in order_entries(entries, "plugin_p_mixed")] == ["a", "b", "c"]
    panel_extras.register_sort("plugin_p_raises", "Raises", lambda e: 1 / 0 if e.name == "c" else e.size,
                               owner="p")
    # c raised: None, last.
    assert [e.name for e in order_entries(entries, "plugin_p_raises")] == ["b", "a", "c"]


def test_request_repaint_moves_the_revision():
    from navigator.lib.appearance import panel_extras

    before = panel_extras.REVISION.n
    panel_extras.request_repaint()
    assert panel_extras.REVISION.n == before + 1


# -- a plugin's protocol in the Link menu, Saved links, the link manager and Remote shell --------


def _fake_module(name: str, why=None):
    module = type(sys)(name)
    module.available = lambda: why
    sys.modules[name] = module
    return module


def test_a_plugins_protocol_is_in_utilities_link_and_runs_its_manager(tmp_path, monkeypatch):
    from navigator.lib.drives import profiles, sessions
    from navigator.widgets.drives.link_manager.link_manager import FAMILIES, family_of
    from navigator.widgets.shell.commands import PluginLink

    _fake_module("fake_zz_module")
    sessions.register_scheme("zz", "fake_zz_module", sign="ZZ", name="ZZ protocol", caption="~Z~Z link...",
                             manager=True, owner="p")
    assert FAMILIES["zz"].schemes == ("zz",) and family_of("zz") == "zz"
    app = navigator(tmp_path)
    opened, seen = [], {}

    async def manager(panel, family):
        opened.append(family)
        return False

    def look(a):
        menu = a.shell.menu.utilities_link
        seen["commands"] = [getattr(e, "command", None) for e in menu.entries()][-1:]
        seen["enabled"] = a.command_enabled(PluginLink("zz"))
        a.shell.link_manager = manager
        a.spawn(a.run_command(PluginLink("zz")))

    run_app(app, [look, Until(lambda a: opened)])
    assert seen["commands"] == [PluginLink("zz")] and seen["enabled"]
    assert opened == ["zz"]
    sessions.unregister_scheme("zz")
    assert "zz" not in FAMILIES
    del sys.modules["fake_zz_module"]


def test_with_no_plugin_the_link_and_shell_menus_are_navigators_alone(tmp_path):
    from navigator.widgets.shell.commands import PluginLink, PluginShell

    app = navigator(tmp_path)
    seen = {}

    def look(a):
        for name in ("utilities_link", "utilities_shell"):
            seen[name] = [type(getattr(e, "command", None)) for e in getattr(a.shell.menu, name).entries()]

    run_app(app, [look])
    for commands in seen.values():
        assert PluginLink not in commands and PluginShell not in commands


def test_saved_links_add_lists_the_plugin_and_edits_through_its_box(tmp_path):
    from navigator.lib.drives import profiles, sessions
    from navigator.widgets.drives.links_dialog.links_dialog import NO_PLUGIN_BOX, ask_plugin_profile

    _fake_module("fake_yy_module")
    asked = []

    async def connect(shell, panel):
        return True

    async def edit(app, entry):
        asked.append(entry)
        return profiles.Entry("box", "yy", "host.example", "me", 0, "/srv")

    sessions.register_scheme("yy", "fake_yy_module", caption="~Y~Y link...", connect=connect, edit=edit, owner="p")
    import asyncio as _asyncio

    answer = _asyncio.run(ask_plugin_profile(None, None, "yy"))
    assert answer.host == "host.example" and asked == [None]
    assert _asyncio.run(ask_plugin_profile(None, None, "sftp")) is NO_PLUGIN_BOX
    from navigator.widgets.drives.connect_dialog.connect_dialog import titles

    assert titles("yy") == ("YY link", "YY link")
    assert titles("dav")[1].startswith("Edit GVfs/KIO link")  # GVfs/KIO's own title kept
    sessions.unregister_scheme("yy")
    del sys.modules["fake_yy_module"]


def test_remote_shell_runs_the_plugins_words_and_lists_it(tmp_path):
    from navigator.lib.drives import remote_shell, sessions
    from navigator.lib.drives.location import Location, Site
    from navigator.widgets.shell.commands import PluginShell

    _fake_module("fake_ww_module")
    sessions.register_scheme("ww", "fake_ww_module", sign="WW", caption="~W~W shell...", manager=True,
                             shell=lambda location: ["ww-shell", "--to", location.site.host, str(location.path)],
                             owner="p")
    place = Location(Site("ww", "me", "box"), "/srv/app")
    assert remote_shell.command(place) == "ww-shell --to box /srv/app"
    assert remote_shell.title(place.site) == "ww me@box"
    app = navigator(tmp_path)
    seen = {}

    def look(a):
        seen["shell"] = [getattr(e, "command", None) for e in a.shell.menu.utilities_shell.entries()][-1:]

    run_app(app, [look])
    assert seen["shell"] == [PluginShell("ww")]
    sessions.unregister_scheme("ww")
    del sys.modules["fake_ww_module"]


def test_a_plugins_live_list_and_shell_exit_rule():
    """``register_scheme(live=, closes=)``: what is there now listed in the scheme's link manager (Docker's
    way), and the plugin saying which exit statuses of its shell's program are its own failures."""
    import os

    from navigator.lib.drives import profiles, remote_shell, sessions
    from navigator.widgets.drives.link_manager import link_manager

    async def connect(shell, panel):
        return True

    rows = [("pod-a  default", profiles.Entry("pod-a", "kube", "ctx", path="/default/pod-a/app"))]
    sessions.register_scheme("kube", "x", caption="~K~ube...", manager=True, shell=lambda location: ["true"],
                             closes=lambda code: code not in (1, 126, 127), live=lambda: rows, owner="p")
    assert link_manager.FAMILIES["kube"].live
    assert link_manager.live_targets("kube") == rows
    exited = lambda code: code << 8  # a wait status for an exit with *code*
    assert remote_shell.ended_well(exited(0), "kube") and remote_shell.ended_well(exited(2), "kube")
    assert not remote_shell.ended_well(exited(1), "kube")
    assert os.WIFEXITED(exited(1))
    sessions.unregister_scheme("kube")
    assert "kube" not in link_manager.LIVE_PROVIDERS and "kube" not in link_manager.FAMILIES
    with pytest.raises(ValueError, match="give shell"):
        sessions.register_scheme("half2", "x", caption="H", manager=True, closes=lambda code: True)
    with pytest.raises(ValueError, match="manager=True"):
        sessions.register_scheme("half3", "x", caption="H", connect=connect, live=lambda: [])


def test_an_exec_drive_is_told_where_each_command_is_for():
    """``ExecDrive.argv(..., where=)``: a drive whose other end depends on the path (a Kubernetes pod) picks it."""
    from pathlib import PurePosixPath

    from navigator.lib.drives.execdrive import ExecDrive
    from navigator.lib.drives.location import Location, Site

    seen = []

    class Picky(ExecDrive):
        def argv(self, words, *, stdin=False, where=None):
            seen.append(None if where is None else str(where.path))
            return ["sh", "-c", 'printf "%s\\n" "$@"', "sh", *words[3:]] if words[:2] == ["sh", "-c"] else ["true"]

    drive = Picky(Site("picky", "", "h"))
    place = Location(drive.site, PurePosixPath("/ns/pod/x"))
    drive._run(["true"], where=place)
    with drive.open_read(place) as stream:
        stream.read()
    assert seen == ["/ns/pod/x", "/ns/pod/x"]


def test_an_opener_takes_enter_on_its_files_first(tmp_path):
    """``Host.register_opener``: Enter on a matching file goes to the plugin's opener before extensions.ini;
    False passes it on."""
    from navigator.lib.config import openers

    (tmp_path / "secret.vault").write_text("x")
    (tmp_path / "other.vault").write_text("x")
    asked = []

    async def opener(manager, path):
        asked.append((type(manager).__name__, path.name))
        return path.name == "secret.vault"

    openers.register_opener("*.VAULT", opener, owner="p")
    with pytest.raises(TypeError):
        openers.register_opener("*.x", lambda manager, path: True)
    passed = []

    async def fallback(table, name, *args, **kwargs):
        passed.append(name)
        return True

    app = navigator(tmp_path)

    def on(name):
        def act(a):
            panel = a.manager.active_panel
            panel.cursor = [entry.name for entry in panel.items].index(name)
        return act

    def stub(a):
        a.shell.run_associated = fallback

    run_app(app, [Until(lambda a: any(e.name == "secret.vault" for e in a.manager.active_panel.items)), stub,
                  on("secret.vault"), KeyEvent("enter"), Until(lambda a: asked),
                  on("other.vault"), KeyEvent("enter"), Until(lambda a: passed)])
    assert asked == [("Manager", "secret.vault"), ("Manager", "other.vault")]
    assert passed == ["other.vault"]  # declined: on to extensions.ini


def test_a_title_piece_follows_the_path_and_gives_way_before_the_path_does(tmp_path):
    from navigator.lib.appearance import panel_extras

    deep = tmp_path / "a-rather-long-directory-name" / "and-another-one-below-it"
    deep.mkdir(parents=True)
    panel_extras.register_title("plugin_p_branch", lambda panel: "main ↑2", owner="p")
    app = navigator(deep)
    seen = {}

    def look(a):
        panel = a.manager.left
        seen["wide"] = panel.title_text()
        panel.width = 30  # the path would be cut under a dozen cells to keep it
        seen["narrow"] = panel.title_text()
        panel_extras.unregister_title("plugin_p_branch")
        seen["gone"] = panel.title_text()

    try:
        run_app(app, [Until(lambda a: a.manager.left.items), look])
    finally:
        panel_extras.unregister_title("plugin_p_branch")
    assert seen["wide"].rstrip().endswith("  main ↑2")
    assert "main" not in seen["narrow"] and "main" not in seen["gone"]
