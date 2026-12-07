"""What a plugin can add to Navigator's domains: connections, archive formats, F3, ini data and panels."""

from __future__ import annotations

import asyncio
import io
import sys
import textwrap
from pathlib import Path

import pytest

from navkit.hooks import HOOKS

from navigator.__main__ import Navigator
from navigator.lib.plugins import PACKAGE, Plugins
from tests.conftest import FakeTerminal, Until, run_app


@pytest.fixture(autouse=True)
def _clean():
    """Nothing a test registers outlives it."""
    from navigator.lib.appearance import filetypes, panel_extras
    from navigator.lib.config import associations
    from navigator.lib.drives import archive, location, sessions
    from navigator.lib.viewer import registry

    before = {
        "schemes": dict(sessions.SCHEMES), "protocols": dict(sessions.PROTOCOLS), "hints": dict(sessions.EXTRA_HINT),
        "links": list(sessions.LINK_ENTRIES), "as_written": set(location.AS_WRITTEN),
        "readers": list(archive.READERS), "read_only": list(archive.READ_ONLY_KINDS),
        "extras": dict(filetypes._archive_extras), "layers": {k: list(v) for k, v in associations.LAYERS.items()},
        "viewers": list(registry.VIEWERS), "formats": dict(registry.MARKUP_FORMATS),
        "columns": dict(panel_extras.COLUMNS), "decorations": dict(panel_extras.DECORATIONS),
    }
    yield
    sessions.SCHEMES.clear(), sessions.SCHEMES.update(before["schemes"])
    sessions.PROTOCOLS.clear(), sessions.PROTOCOLS.update(before["protocols"])
    sessions.EXTRA_HINT.clear(), sessions.EXTRA_HINT.update(before["hints"])
    sessions.LINK_ENTRIES[:] = before["links"]
    location.AS_WRITTEN.clear(), location.AS_WRITTEN.update(before["as_written"])
    archive.READERS[:] = before["readers"]
    archive.READ_ONLY_KINDS[:] = before["read_only"]
    filetypes._archive_extras.clear(), filetypes._archive_extras.update(before["extras"])
    filetypes._reindex_archives()
    associations.LAYERS.clear(), associations.LAYERS.update(before["layers"])
    associations.layer_revision += 1
    registry.VIEWERS[:] = before["viewers"]
    registry.MARKUP_FORMATS.clear(), registry.MARKUP_FORMATS.update(before["formats"])
    panel_extras.COLUMNS.clear(), panel_extras.COLUMNS.update(before["columns"])
    panel_extras.DECORATIONS.clear(), panel_extras.DECORATIONS.update(before["decorations"])
    archive.close_all()
    for name in [n for n in sys.modules if n == PACKAGE or n.startswith(PACKAGE + ".")]:
        del sys.modules[name]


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
    with pytest.raises(ValueError, match="both a caption and a connect"):
        sessions.register_scheme("half", "x", caption="New ~H~alf link...")

    async def connect(shell, panel):
        return True

    with pytest.raises(TypeError, match="async def"):
        sessions.register_scheme("sync", "x", caption="New", connect=lambda shell, panel: True)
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


def test_highlight_and_lsp_layers_follow_the_users_file_and_invalidate_the_cache(tmp_path, monkeypatch):
    from navigator.lib import highlight
    from navigator.lib.config import associations
    from navigator.lib.editor.lsp import config

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    (tmp_path / "navigator").mkdir()
    (tmp_path / "navigator" / "highlight.ini").write_text("[*.mine]\nlexer = python\n")
    (tmp_path / "navigator" / "lsp.ini").write_text("[*.mine]\ncommand = my-server --stdio\n")
    before = highlight.read_rules()
    assert [masks for masks, _ in before.masks] == [("*.mine",)]
    associations.add_layer(associations.HIGHLIGHT, "[*.plug]\nlexer = rust\n", "p")
    associations.add_layer(associations.LSP, "[*.plug]\ncommand = plug-server\nlanguage = plug\n", "p")
    after = highlight.read_rules()
    assert [masks for masks, _ in after.masks] == [("*.mine",), ("*.plug",)]
    assert [spec.mask for spec in config.read()] == ["*.mine", "*.plug"]
    assert config.matching(config.read(), "x.plug").command == ("plug-server",)
    associations.remove_layers("p")
    assert [masks for masks, _ in highlight.read_rules().masks] == [("*.mine",)]
    assert [spec.mask for spec in config.read()] == ["*.mine"]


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
        seen["cells"] = panel.git_cells
        seen["decoration"] = panel.decoration_cells
        keep = next(e for e in panel.items if e.name == "keep.txt")
        skip = next(e for e in panel.items if e.name == "skip.txt")
        found = panel_extras.active(panel)
        seen["marks"] = [panel_extras.mark_of(found[0], panel, keep), panel_extras.mark_of(found[0], panel, skip)]
        panel_extras.unregister_decoration("plugin_p_flag")

    run_app(app, [Until(lambda a: a.manager.left.items), look, lambda a: seen.update(after=a.manager.left.git_cells)])
    assert seen["cells"] == seen["decoration"] == 1 and seen["marks"] == [("!", "modified"), None]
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
    (folder / "dom.py").write_text(textwrap.dedent('''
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
    found.register(folder)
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
