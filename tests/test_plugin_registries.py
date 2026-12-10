"""What a plugin can register: commands, keys, settings, key tables, window kinds,
stylesheets and help -- and that stopping it takes them all away."""

from __future__ import annotations

import asyncio
import json
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

import pytest

from navkit import commands
from navkit.commands import Command, KeyTableError, add_keys, extend, key_table, remove_keys, unextend
from navkit.events import KeyEvent
from navkit.hooks import HOOKS
from navkit.widget import Widget

from navigator.__main__ import Navigator
from navigator.lib.plugins import Plugins
from tests.conftest import FakeTerminal, Until, run_app
from tests.plugin_kit import write_plugin


@dataclass(frozen=True, slots=True)
class Ping(Command):
    title = "Ping"


@dataclass(frozen=True, slots=True)
class Pong(Command):
    title = "Pong"


def navigator(path: Path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(80, 24))


# -- commands from outside ---------------------------------------------------------------------


def test_a_command_nobody_handles_is_run_by_its_extension_and_is_enabled(tmp_path):
    seen = []

    async def handler(app, command):
        seen.append((type(app).__name__, type(command).__name__))

    app = navigator(tmp_path)
    assert commands.target(app, Ping()) is None  # nobody has it
    extend(Ping, handler, owner="t")
    assert commands.enabled(app, Ping)
    run_app(app, [lambda a: a.shell.spawn(commands.run(a, Ping))])
    assert seen == [("Navigator", "Ping")]


def test_the_extension_answers_enables_refusal_and_checks(tmp_path):
    state = {"on": False}
    extend(Ping, _noop, enables=lambda app, command: state["on"],
           refusal=lambda app, command: "" if state["on"] else "Not now",
           checks=lambda app, command: state["on"], owner="t")
    app = navigator(tmp_path)
    assert not commands.enabled(app, Ping)
    assert commands.disabled_reason(app, Ping) == "Not now"
    assert commands.checked(app, Ping) is None  # disabled: neither
    state["on"] = True
    assert commands.enabled(app, Ping) and commands.checked(app, Ping) is True


async def _noop(app, command):
    return True


def test_a_widget_that_handles_the_command_beats_the_extension(tmp_path):
    seen = []

    async def handler(app, command):
        seen.append("extension")

    class Window(Widget):
        async def on_ping(self, event):
            seen.append("widget")
            return True

    extend(Ping, handler)
    app = navigator(tmp_path)
    window = Window()
    app.shell.desktop.add(window)
    assert commands.target(app, Ping(), start=window) is window


def test_an_extension_that_fails_is_reported_and_never_raised(tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append((str(error), context)))

    async def broken(app, command):
        raise RuntimeError("handler")

    extend(Ping, broken, enables=lambda app, command: 1 / 0, owner="p")
    extend(Pong, broken, owner="p")
    app = navigator(tmp_path)
    HOOKS.error_sink = errorlog.append
    assert not commands.enabled(app, Ping)  # the failing question is a no
    run_app(app, [lambda a: a.shell.spawn(commands.run(a, Pong))])
    assert [text for text, _ in reported if text == "handler"] and any("division" in text for text, _ in reported)
    assert all("p" in context for _, context in reported)


def test_extend_refuses_a_blocking_handler_a_non_command_and_a_second_owner():
    with pytest.raises(TypeError, match="async def"):
        extend(Ping, lambda app, command: None)
    with pytest.raises(TypeError, match="not a Command"):
        extend(int, _noop)
    extend(Ping, _noop, owner="one")
    with pytest.raises(ValueError, match="by one"):
        extend(Ping, _noop, owner="two")
    assert not unextend(Ping, owner="two") and unextend(Ping, owner="one") and not unextend(Ping)


# -- keys added to a class -----------------------------------------------------------------------


class Pad(Widget):
    keys = {"f7": Ping}


class Sub(Pad):
    keys = {"f8": Pong}


def test_added_keys_fill_free_keys_and_come_off_again():
    added = add_keys(Pad, {"alt+z": Pong, "ctrl+k z": Pong}, owner="p")
    assert added == ["alt+z", "ctrl+k z"]
    assert key_table(Pad)["alt+z"] is Pong and key_table(Sub)["alt+z"] is Pong
    assert remove_keys("p") == 2
    assert "alt+z" not in key_table(Pad)


def test_a_taken_key_is_refused_whatever_holds_it():
    with pytest.raises(KeyTableError, match="bound already"):
        add_keys(Pad, {"f7": Pong})
    with pytest.raises(KeyTableError, match="bound already"):
        add_keys(Sub, {"f7": Pong})  # an ancestor's
    with pytest.raises(KeyTableError, match="alone and as the start"):
        add_keys(Pad, {"alt+z": Pong, "alt+z x": Pong})
    assert "alt+z" not in key_table(Pad)  # nothing added by the refused table


def test_a_users_rebinding_keeps_its_keys_and_the_added_ones_stay():
    add_keys(Pad, {"alt+z": Pong}, owner="p")
    commands.override_keys(Pad, {"f9": Ping, "alt+z": Ping}, Widget)
    table = key_table(Pad)
    assert table["alt+z"] is Ping and table["f9"] is Ping and "f7" not in table
    commands.restore_keys(Pad)
    assert key_table(Pad)["alt+z"] is Pong


def test_an_added_key_runs_the_command_in_the_application(tmp_path):
    seen = []

    async def handler(app, command):
        seen.append(1)

    app = navigator(tmp_path)
    extend(Ping, handler)
    add_keys(type(app), {"alt+shift+q": Ping}, owner="p")
    run_app(app, [KeyEvent("q", "q", alt=True, shift=True), Until(lambda a: seen)])
    assert seen == [1]


# -- settings sections ---------------------------------------------------------------------------


def make_section(name="plug"):
    from navigator.settings import Section, Setting

    class PlugData(Section):
        title = "A plugin"
        count: int = Setting(3, doc="How many")
        label: str = Setting("x", doc="A label")

    PlugData.name = name
    return PlugData


def test_a_registered_section_reads_what_the_file_held_and_is_written_back(tmp_path):
    from navigator import settings

    ini = tmp_path / "navigator.ini"
    ini.write_text("[plug]\ncount = 9\nlabel = hello\nstray = 1\n")
    settings.SETTINGS.load(ini)
    assert settings.SETTINGS.extras["plug"]["count"] == "9"
    cls = make_section()
    assert settings.register_section(cls) == []
    assert settings.SETTINGS.plug.count == 9 and settings.SETTINGS.plug.label == "hello"
    assert settings.SETTINGS.extras["plug"] == {"stray": "1"}
    settings.SETTINGS.plug.count = 11
    settings.SETTINGS.save(tmp_path / "out.ini")
    text = (tmp_path / "out.ini").read_text()
    assert "[plug]" in text and "count = 11" in text and "stray = 1" in text


def test_a_value_that_will_not_parse_keeps_the_default_with_a_warning(tmp_path):
    from navigator import settings

    settings.SETTINGS.extras["plug"] = {"count": "many"}
    warnings = settings.register_section(make_section())
    assert settings.SETTINGS.plug.count == 3
    assert len(warnings) == 1 and "count" in warnings[0] and "[plug]" in warnings[0]


def test_an_unregistered_section_goes_back_to_the_file_as_text(tmp_path):
    from navigator import settings

    cls = make_section()
    settings.register_section(cls)
    settings.SETTINGS.plug.count = 5
    settings.unregister_section(cls)
    assert not hasattr(settings.SETTINGS, "plug")
    assert settings.SETTINGS.extras["plug"]["count"] == "5"
    settings.SETTINGS.save(tmp_path / "out.ini")
    assert "count = 5" in (tmp_path / "out.ini").read_text()


def test_a_section_may_not_take_a_name_that_is_in_use():
    from navigator import settings

    with pytest.raises(ValueError):
        settings.register_section(make_section("system"))  # a section
    with pytest.raises(ValueError):
        settings.register_section(make_section("extras"))  # an attribute
    with pytest.raises(ValueError):
        settings.register_section(make_section("not a name"))
    cls = make_section("once")
    settings.register_section(cls)
    with pytest.raises(ValueError):
        settings.register_section(make_section("once"))


# -- key tables ----------------------------------------------------------------------------------


def test_a_plugins_key_table_is_a_section_the_user_can_rebind(tmp_path, monkeypatch):
    from navigator.lib.config import keybindings

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    (tmp_path / "navigator").mkdir()
    (tmp_path / "navigator" / "keybindings.ini").write_text("[plugin_demo]\nping = f12\n[plugin_gone]\nx = f1\n")
    assert keybindings.register_table("plugin_demo", "Demo", Pad) == []
    assert "f12" in key_table(Pad) and "f7" not in key_table(Pad)
    found = {section.name: section for section in keybindings.sections(Navigator)}
    assert found["plugin_demo"].cls is Pad
    # A section of a plugin that is not there is no warning.
    assert not any("plugin_gone" in warning for warning in keybindings.load(Navigator))
    keybindings.unregister_table("plugin_demo")
    assert "f7" in key_table(Pad) and "plugin_demo" not in {each for each, _, _ in keybindings.TABLES}


def test_a_key_table_needs_a_plugin_name_and_a_class_at_the_top_of_its_module():
    from navigator.lib.config import keybindings

    with pytest.raises(ValueError, match="plugin_NAME"):
        keybindings.register_table("demo", "Demo", Pad)
    with pytest.raises(ValueError, match="top of its module"):
        class Inner(Widget):
            pass

        keybindings.register_table("plugin_inner", "Inner", Inner)
    keybindings.register_table("plugin_twice", "Twice", Pad)
    with pytest.raises(ValueError, match="already"):
        keybindings.register_table("plugin_twice", "Again", Sub)


# -- windows kept with the desktop --------------------------------------------------------------


class Note(Widget):
    """Stands in for a plugin's window."""


def make_window_class():
    from navml.widgets import Window

    class NoteWindow(Window):
        text = "hello"

    return NoteWindow


def test_a_plugin_window_is_kept_and_made_again_with_the_desktop(tmp_path):
    from navigator.lib.config import desktop_state

    cls = make_window_class()
    desktop_state.register_kind("plugin_demo_note", cls,
                                save=lambda window: {"text": window.text},
                                make=lambda desktop, state: _made(cls, state))
    app = navigator(tmp_path)
    kept, restored = [], []

    def save(a):
        window = cls(title="Note")
        window.text = "kept text"
        a.shell.desktop.open(window)
        kept.append(json.loads(json.dumps(desktop_state.snapshot(a.shell.desktop))))

    run_app(app, [save])
    entries = [window for window in kept[0]["windows"] if window["kind"] == "plugin_demo_note"]
    assert entries and entries[0]["plugin"] == {"text": "kept text"}

    other = navigator(tmp_path)

    async def restore(a):
        restored.extend(await desktop_state.restore(a.shell.desktop, kept[0]))

    run_app(other, [lambda a: a.shell.spawn(restore(a)), Until(lambda a: restored)])
    assert [window.text for window in restored if isinstance(window, cls)] == ["kept text"]
    assert any(isinstance(window, cls) for window in other.shell.desktop.windows())


async def _made(cls, state):
    window = cls(title="Note")
    window.text = state["text"]
    return window


def test_a_plugin_window_that_cannot_be_kept_or_made_costs_only_itself(tmp_path, monkeypatch):
    from navigator.lib.config import desktop_state
    from navigator.lib.system import errorlog

    cls = make_window_class()
    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))

    def broken_save(window):
        raise RuntimeError("save")

    desktop_state.register_kind("plugin_demo_bad", cls, save=broken_save, make=lambda d, s: None)
    app = navigator(tmp_path)
    saved = []

    def save(a):
        a.shell.desktop.open(cls(title="Note"))
        saved.append(desktop_state.snapshot(a.shell.desktop))

    run_app(app, [save])
    assert all(window["kind"] != "plugin_demo_bad" for window in saved[0]["windows"])
    assert any("keeping a plugin_demo_bad" in context for context in reported)

    # A state that is not JSON is dropped too; a missing kind or a make that raises, likewise.
    desktop_state.unregister_kind("plugin_demo_bad")
    desktop_state.register_kind("plugin_demo_odd", cls, save=lambda w: {"x": object()}, make=lambda d, s: 1 / 0)
    other = navigator(tmp_path)
    again = []
    run_app(other, [lambda a: (a.shell.desktop.open(cls(title="Note")),
                               again.append(desktop_state.snapshot(a.shell.desktop)))])
    assert all(window["kind"] != "plugin_demo_odd" for window in again[0]["windows"])

    data = {"version": 1, "windows": [{"kind": "plugin_demo_odd", "plugin": {}, "rect": {}},
                                      {"kind": "plugin_nobody_there", "plugin": {}, "rect": {}}], "front": None}
    third = navigator(tmp_path)
    made = []

    async def restore(a):
        made.extend(await desktop_state.restore(a.shell.desktop, data))
        made.append("done")

    run_app(third, [lambda a: a.shell.spawn(restore(a)), Until(lambda a: made)])
    assert made == ["done"]


def test_a_plugin_kind_is_named_plugin_something_and_only_once():
    from navigator.lib.config import desktop_state

    with pytest.raises(ValueError):
        desktop_state.register_kind("manager", Note, lambda w: {}, lambda d, s: None)
    desktop_state.register_kind("plugin_a_b", Note, lambda w: {}, lambda d, s: None)
    with pytest.raises(ValueError):
        desktop_state.register_kind("plugin_a_b", Note, lambda w: {}, lambda d, s: None)


# -- stylesheets and help ------------------------------------------------------------------------


def test_a_plugins_sheet_is_loaded_with_the_theme_and_a_broken_one_is_left_out(tmp_path):
    from navigator.lib.appearance import scheme

    scheme.register_sheet("good", "$plugin-accent: #123456;")
    path = tmp_path / "file.nss"
    path.write_text("$plugin-from-file: #abcdef;")
    scheme.register_sheet("file", path)
    scheme.register_sheet("bad", "this is { not a sheet")
    loaded = scheme.load_scheme()
    names = {name.lstrip("$") for name in loaded.variables}
    assert {"plugin-accent", "plugin-from-file"} <= names
    assert "bad" not in scheme.PLUGIN_SHEETS
    assert any(problem.startswith("stylesheet bad:") for problem in scheme.SHEET_PROBLEMS)
    # And the sheets of the Colors dialog are the same ones.
    assert {"good", "file"} <= {name for name, _ in scheme.theme_sources()}


def test_a_sheet_that_cannot_be_read_is_dropped(tmp_path):
    from navigator.lib.appearance import scheme

    scheme.register_sheet("missing", tmp_path / "nothing.nss")
    scheme.load_scheme()
    assert "missing" not in scheme.PLUGIN_SHEETS and scheme.SHEET_PROBLEMS


def test_a_plugins_help_pages_are_read_by_prefix_with_english_as_the_fallback(tmp_path):
    from navigator.lib.help import pages

    (tmp_path / "en").mkdir()
    (tmp_path / "lv").mkdir()
    (tmp_path / "en" / "intro.md").write_text("# Intro\n")
    (tmp_path / "en" / "more.md").write_text("# More\n")
    (tmp_path / "lv" / "intro.md").write_text("# Ievads\n")
    pages.register_root("plugin-demo", tmp_path)
    assert pages.read("plugin-demo/intro.md", "lv").data == b"# Ievads\n"
    assert pages.read("plugin-demo/more.md", "lv").language == "en"
    assert pages.exists("plugin-demo/intro.md#intro") and not pages.exists("plugin-demo/none.md")
    assert pages.follow("plugin-demo/intro.md", "more.md") == "plugin-demo/more.md"
    with pytest.raises(pages.PageNotFound):
        pages.read("plugin-demo", "en")
    with pytest.raises(ValueError):
        pages.register_root("plugin-demo", tmp_path)
    with pytest.raises(ValueError):
        pages.register_root("a/b", tmp_path)
    pages.unregister_root("plugin-demo")
    with pytest.raises(pages.PageNotFound):
        pages.read("plugin-demo/intro.md", "en")


# -- through the Host ----------------------------------------------------------------------------


def write(folder: Path, name: str, source: str) -> None:
    write_plugin(folder, name, source)


def test_everything_a_plugin_registered_goes_when_it_stops(tmp_path):
    from navigator import settings
    from navigator.lib.appearance import scheme
    from navigator.lib.config import desktop_state, keybindings
    from navigator.lib.help import pages

    folder = tmp_path / "plugins"
    folder.mkdir()
    write(folder, "full", """
        from dataclasses import dataclass

        from navkit.commands import Command
        from navkit.widget import Widget
        from navigator.settings import Section, Setting
        from navml.widgets import Window

        @dataclass(frozen=True, slots=True)
        class Hello(Command):
            title = "Hello"

        class FullData(Section):
            name = "plugin_full"
            title = "Full"
            level: int = Setting(1, doc="A level")

        class FullKeys(Widget):
            keys = {"f9": Hello}

        class FullWindow(Window):
            pass

        ran = []

        async def hello(app, command):
            ran.append(1)

        def register(host):
            host.register_section(FullData)
            host.register_command(Hello, hello)
            host.register_key_table("Full", FullKeys)
            host.register_window_kind("w", FullWindow, lambda w: {}, lambda d, s: FullWindow(title="W"))
            host.register_stylesheet("sheet", "$plugin-full: #101010;")
            host.register_help(host_docs)

        def start(app):
            host = app.plugins.get("full").host
            host.add_menu_item(app.shell.menu.file, "~H~ello", Hello)
            host.register_keys(type(app), {"alt+shift+h": Hello})
        """)
    docs = tmp_path / "docs"
    (docs / "en").mkdir(parents=True)
    (docs / "en" / "intro.md").write_text("# Hi\n")
    source = (folder / "full" / "__init__.py").read_text().replace("host_docs", f"__import__('pathlib').Path({str(docs)!r})")
    (folder / "full" / "__init__.py").write_text(source)

    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register()
    plugin = app.plugins.get("full")
    assert plugin.state == "registered", plugin.error
    module = plugin.module
    assert hasattr(settings.SETTINGS, "plugin_full") and module.Hello in commands.EXTENSIONS
    assert "plugin_full" in {name for name, _, _ in keybindings.TABLES}
    assert "plugin_full_w" in desktop_state.KINDS and "plugin_full_sheet" in scheme.PLUGIN_SHEETS
    assert pages.exists("plugin_full/intro.md")

    seen = {}

    def look(a):
        seen["item"] = a.shell.menu.file.item_for(module.Hello)
        seen["key"] = key_table(type(a)).get("alt+shift+h")

    run_app(app, [Until(lambda a: plugin.state == "started"), look,
                  KeyEvent("h", "h", alt=True, shift=True), Until(lambda a: module.ran)])
    assert seen["item"] is not None and seen["key"] is module.Hello and module.ran == [1]
    # Stopped on the way out: all of it taken away again.
    assert plugin.state == "stopped"
    assert not hasattr(settings.SETTINGS, "plugin_full") and module.Hello not in commands.EXTENSIONS
    assert "plugin_full" not in {name for name, _, _ in keybindings.TABLES}
    assert "plugin_full_w" not in desktop_state.KINDS and "plugin_full_sheet" not in scheme.PLUGIN_SHEETS
    assert not pages.exists("plugin_full/intro.md")
    assert "alt+shift+h" not in key_table(Navigator)
    assert app.shell.menu.file.item_for(module.Hello) is None


def test_plugins_share_one_plugins_submenu_and_games_go_under_games(tmp_path):
    folder = tmp_path / "plugins"
    folder.mkdir()
    for name in ("one", "two"):
        write(folder, name, f"""
            from dataclasses import dataclass

            from navkit.commands import Command

            @dataclass(frozen=True, slots=True)
            class Tool{name.title()}(Command):
                title = "{name}"

            @dataclass(frozen=True, slots=True)
            class Game{name.title()}(Command):
                title = "{name} game"

            async def nothing(app, command):
                pass

            def register(host):
                host.register_command(Tool{name.title()}, nothing)
                host.register_command(Game{name.title()}, nothing)

            def start(app):
                host = app.plugins.get("{name}").host
                host.add_menu_item(app.shell.menu.utilities, "~{name[0].upper()}~ool {name}", Tool{name.title()})
                host.add_game("{name.title()} g~a~me" if "{name}" == "one" else "{name.title()} ga~m~e", Game{name.title()})
            """)
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register()
    seen = {}

    def caption(entry):
        return getattr(entry, "text", "-")

    def look(a):
        utilities = a.shell.menu.utilities
        seen["utilities_tail"] = [caption(e) for e in utilities.all_entries()[-2:]]
        plugins = utilities.all_entries()[-1]
        seen["plugins"] = [caption(e) for e in plugins.all_entries()]
        shown = a.shell.menu.system.entries()
        seen["system_tail"] = caption(shown[-1])
        seen["games"] = [caption(e) for e in shown[-1].all_entries()]
        seen["game_hidden"] = a.shell.menu.game_item.hidden

    run_app(app, [Until(lambda a: all(p.state == "started" for p in app.plugins)), look])
    # One entry on Utilities (under a line) for both plugins; each game in ≡ > Games after Navigator's own.
    assert seen["utilities_tail"] == ["-", "Plu~g~ins"]
    assert seen["plugins"] == ["~O~ool one", "~T~ool two"]
    # ≡'s Game gives way to a Games submenu: Navigator's own game first, then the plugins'.
    assert seen["system_tail"] == "~G~ames" and seen["game_hidden"] is True
    assert seen["games"] == ["Navigator's ~g~ame", "One g~a~me", "Two ga~m~e"]
    # Stopped: the submenu and its line go with the last plugin's item, the games with theirs.
    utilities = app.shell.menu.utilities
    assert not any(getattr(e, "plugin_items", False) or getattr(e, "plugin_items_line", False)
                   for e in utilities.all_entries())
    # ... and with the last plugin game gone, ≡ has DN's Game again.
    assert caption(app.shell.menu.system.entries()[-1]) == "~G~ame" and not app.shell.menu.game_item.hidden
    assert not any(getattr(e, "game_items", False) for e in app.shell.menu.system.all_entries())


def test_a_plugins_right_click_items_are_in_the_menus_plugins_submenu(tmp_path):
    from navml.widgets.menu.context_menu.context_menu import _contribute, _take_out
    from navigator.widgets.manager.panel import Panel

    folder = tmp_path / "plugins"
    folder.mkdir()
    write(folder, "clicky", """
        def register(host):
            from navigator.widgets.manager.panel import Panel

            def add(panel, menu):
                if panel.selected is not None and panel.selected.name == "keep.txt":
                    # As a plugin written before the Plugins submenu might: a line first, an anchor among the
                    # panel's own entries.  Neither may cost it its item.
                    menu.add_line()
                    menu.add_item("~K~eep it", after="Paste from clip~b~oard")

            host.contribute_context_menu(Panel, add)
        """)
    (tmp_path / "keep.txt").write_text("k")
    (tmp_path / "other.txt").write_text("o")
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register()
    seen = {}

    def look(a):
        panel = a.manager.left
        for name in ("keep.txt", "other.txt"):
            panel.cursor = next(i for i, e in enumerate(panel.items) if e.name == name)
            menu = panel.context_menu()
            added = _contribute(panel, menu)
            top = [getattr(e, "text", "-") for e in menu.entries()]
            inner = [getattr(e, "text", "-") for e in menu.entries()[-1].entries()] if added else []
            seen[name] = (top[-2:], inner)
            _take_out(menu, added)

    run_app(app, [Until(lambda a: a.manager.left.items), look])
    assert seen["keep.txt"] == (["-", "Plugi~n~s"], ["~K~eep it"])
    assert "Plugi~n~s" not in seen["other.txt"][0]  # no plugin item for it: no submenu either


def test_a_plugin_may_register_only_under_its_own_name(tmp_path):
    folder = tmp_path / "plugins"
    folder.mkdir()
    write(folder, "mine", """
        from navigator.settings import Section, Setting

        class Other(Section):
            name = "other"
            x: int = Setting(1, doc="x")

        class Mine(Section):
            name = "plugin_mine_things"
            x: int = Setting(1, doc="x")

        def register(host):
            host.register_section(Mine)
            host.register_section(Other)
        """)
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    plugin = found.get("mine")
    assert plugin.state == "failed" and "plugin_mine_things" not in {n for n in dir(__import__("navigator.settings").settings.SETTINGS)}
    assert "plugin_mine or plugin_mine_NAME" in plugin.error


# -- found in review ----------------------------------------------------------------------------


def test_a_kind_for_a_base_class_does_not_take_navigators_own_windows(tmp_path):
    from navigator.lib.config import desktop_state
    from navml.widgets import Window

    desktop_state.register_kind("plugin_greedy_any", Window, save=lambda window: {"greedy": True},
                                make=lambda desktop, state: None)
    app = navigator(tmp_path)
    kept = []
    run_app(app, [lambda a: kept.append(desktop_state.snapshot(a.shell.desktop))])
    kinds = [window["kind"] for window in kept[0]["windows"]]
    assert kinds == ["manager"]


def test_a_refusal_or_enables_that_raises_disables_the_command(tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "append", lambda error, context="": None)
    extend(Ping, _noop, refusal=lambda app, command: 1 / 0, owner="shaky")
    extend(Pong, _noop, enables=lambda app, command: 1 / 0, owner="shaky")
    app = navigator(tmp_path)
    assert not commands.enabled(app, Ping) and commands.disabled_reason(app, Ping) == "shaky"
    assert not commands.enabled(app, Pong)


def test_a_sheet_that_breaks_another_sheet_is_found_and_dropped(tmp_path, monkeypatch):
    from navigator.lib.appearance import scheme
    from navkit.stylesheet import StylesheetError, load as real_load

    # A sheet whose error is reported against another sheet's line: here, a
    # parse that fails whenever the culprit is in, naming the theme.
    def load(sheets):
        sheets = list(sheets)
        if any(name == "culprit" for name, _ in sheets):
            raise StylesheetError("a colour no rule can take", 1, str(scheme.SCHEME_PATH))
        return real_load(sheets)

    monkeypatch.setattr(scheme, "load", load)
    scheme.register_sheet("innocent", "$plugin-ok: #010101;")
    scheme.register_sheet("culprit", "$plugin-bad: #020202;")
    loaded = scheme.load_scheme()
    assert "culprit" not in scheme.PLUGIN_SHEETS and "innocent" in scheme.PLUGIN_SHEETS
    assert any(problem.startswith("stylesheet culprit:") for problem in scheme.SHEET_PROBLEMS)
    assert any(name.lstrip("$") == "plugin-ok" for name in loaded.variables)


def test_a_sheet_error_no_plugin_caused_is_raised_as_before(monkeypatch):
    from navigator.lib.appearance import scheme
    from navkit.stylesheet import StylesheetError

    def load(sheets):
        raise StylesheetError("broken theme", 1, "theme")

    monkeypatch.setattr(scheme, "load", load)
    scheme.register_sheet("fine", "$plugin-fine: #030303;")
    with pytest.raises(StylesheetError, match="broken theme"):
        scheme.load_scheme()
    assert "fine" in scheme.PLUGIN_SHEETS  # the theme is broken without it: not its fault


def test_the_key_bindings_file_keeps_a_section_of_a_plugin_not_loaded(tmp_path, monkeypatch):
    from navigator.lib.config import keybindings

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    (tmp_path / "navigator").mkdir()
    file = tmp_path / "navigator" / "keybindings.ini"
    file.write_text("[plugin_gone]\nzap = ctrl+shift+z\n[global]\n")
    found = keybindings.sections(Navigator)
    keybindings.write(found, {})
    text = file.read_text()
    assert "[plugin_gone]" in text and "zap = ctrl+shift+z" in text
    assert "[global]" in text
    # Loaded again, written again: still once.
    keybindings.write(keybindings.sections(Navigator), {})
    assert file.read_text().count("[plugin_gone]") == 1


def test_an_item_added_in_place_goes_into_the_bars_menu_itself_and_leaves_with_the_plugin(tmp_path):
    folder = tmp_path / "plugins"
    folder.mkdir()
    write(folder, "moved", """
        from dataclasses import dataclass

        from navkit.commands import Command

        @dataclass(frozen=True, slots=True)
        class Moved(Command):
            title = "moved"

        async def nothing(app, command):
            pass

        def register(host):
            host.register_command(Moved, nothing)

        def start(app):
            host = app.plugins.get("moved").host
            first = app.shell.menu.disk.all_entries()[0]
            host.add_menu_item(app.shell.menu.disk, "~Q~ moved", Moved, after=first, in_place=True)
        """)
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register()
    module = app.plugins.get("moved").module
    seen = {}

    def look(a):
        entries = a.shell.menu.disk.all_entries()
        seen["second"] = getattr(entries[1], "command", None)
        seen["plugins"] = any(getattr(e, "plugin_items", False) for e in entries)

    run_app(app, [Until(lambda a: app.plugins.get("moved").state == "started"), look])
    # Right after the first entry, with no Plugins submenu made for it ...
    assert seen["second"] is module.Moved and seen["plugins"] is False
    # ... and gone once the plugin stopped.
    assert app.shell.menu.disk.item_for(module.Moved) is None
