"""What a plugin adds to Navigator's popups and to Options > Settings."""

from __future__ import annotations

import asyncio
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

import pytest

from navkit import commands
from navkit.commands import Command, extend
from navkit.events import KeyEvent
from navkit.hooks import HOOKS
from navkit.widget import Widget
from navml.widgets.dialog.control.control import parse_shortcut
from navml.widgets.menu.context_menu.context_menu import (
    CONTRIBUTIONS, ContextMenu, ContextMenuHost, contribute, withdraw,
)
from navml.widgets.menu.popup_menu import PopupMenu

from navigator.__main__ import Navigator
from navigator.lib.plugins import PACKAGE, Plugins
from tests.conftest import FakeTerminal, Until, run_app


@pytest.fixture(autouse=True)
def _clean():
    from navigator.lib.config import bookmarks, usermenu
    from navigator.widgets.setup.settings_dialog import settings_dialog

    before = (list(CONTRIBUTIONS), list(bookmarks.PLACE_PROVIDERS), list(usermenu.LAYERS),
              dict(settings_dialog.ADDED_PAGES), dict(commands.EXTENSIONS))
    yield
    CONTRIBUTIONS[:] = before[0]
    bookmarks.PLACE_PROVIDERS[:] = before[1]
    usermenu.LAYERS[:] = before[2]
    settings_dialog.ADDED_PAGES.clear()
    settings_dialog.ADDED_PAGES.update(before[3])
    commands.EXTENSIONS.clear()
    commands.EXTENSIONS.update(before[4])
    for name in [n for n in sys.modules if n == PACKAGE or n.startswith(PACKAGE + ".")]:
        del sys.modules[name]


@dataclass(frozen=True, slots=True)
class Zap(Command):
    title = "Zap"


def navigator(path: Path, width: int = 80) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(width, 24))


def popup(app) -> PopupMenu | None:
    return next((child for child in app.root.children if isinstance(child, PopupMenu)), None)


def captions(app) -> list[str]:
    return [parse_shortcut(entry.text)[0] for entry in popup(app).box.entries() if hasattr(entry, "text")]


BOX = Until(lambda app: popup(app) is not None)


# -- context menus -------------------------------------------------------------------------------


def test_a_contribution_joins_the_panels_menu_and_its_command_runs_from_the_panel(tmp_path):
    from navigator.widgets.manager.panel import Panel
    from navml.widgets.menu.commands import ShowContextMenu

    (tmp_path / "a.txt").write_text("a")
    ran = []

    async def zap(app, command):
        ran.append(command)

    extend(Zap, zap, owner="p")
    contribute(Panel, lambda panel, menu: menu.add_item("~Z~ap it", Zap, after="Copy..."), owner="p")
    app = navigator(tmp_path)
    seen = {}

    def open_menu(a):
        panel = a.manager.left
        # On a file: the copy, move and erase items are offered only for one.
        panel.cursor = next(i for i, e in enumerate(panel.items) if e.name == "a.txt")
        a.spawn(panel.emit(ShowContextMenu()))

    run_app(app, [Until(lambda a: a.manager.left.items), open_menu, BOX,
                  lambda a: seen.update(captions=captions(a)),
                  KeyEvent("z", char="z"), Until(lambda a: ran)])
    names = seen["captions"]
    assert "Zap it" in names and names.index("Zap it") == names.index("Copy...") + 1
    assert ran == [Zap()]


def test_what_was_contributed_to_a_menu_the_host_keeps_is_taken_out_when_it_closes(tmp_path):
    from navml.widgets.menu.commands import ShowContextMenu

    class Keeper(ContextMenuHost, Widget):
        can_focus = True

    host = Keeper()
    own = ContextMenu()
    own.add_item("~O~wn", Zap)
    host.add(own)
    contribute(Keeper, lambda h, menu: menu.add_item("~E~xtra", Zap), owner="p")
    app = navigator(tmp_path)
    seen = []

    def place(a):
        a.shell.desktop.add(host)

    def open_menu(a):
        a.spawn(host.emit(ShowContextMenu()))

    run_app(app, [place, open_menu, BOX, lambda a: seen.append(captions(a)), KeyEvent("escape"),
                  Until(lambda a: popup(a) is None), open_menu, BOX, lambda a: seen.append(captions(a)),
                  KeyEvent("escape")])
    assert seen[0] == ["Own", "Extra"] and seen[1] == ["Own", "Extra"]  # not "Extra" twice
    assert [parse_shortcut(e.text)[0] for e in own.entries()] == ["Own"]


def test_a_contribution_that_fails_is_reported_and_the_menu_opens_without_it(tmp_path, monkeypatch):
    from navigator.lib.system import errorlog
    from navigator.widgets.manager.panel import Panel
    from navml.widgets.menu.commands import ShowContextMenu

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))

    def broken(panel, menu):
        menu.add_item("~H~alf", Zap)
        raise RuntimeError("half done")

    contribute(Panel, broken, owner="bad")
    app = navigator(tmp_path)
    seen = []

    def open_menu(a):
        a.spawn(a.manager.left.emit(ShowContextMenu()))

    run_app(app, [Until(lambda a: a.manager.left.items), open_menu, BOX,
                  lambda a: seen.append(captions(a)), KeyEvent("escape")])
    assert "Half" not in seen[0] and "Make directory" in seen[0]
    assert any("from bad" in context for context in reported)


def test_withdrawn_contributions_are_gone():
    from navigator.widgets.manager.panel import Panel

    found = contribute(Panel, lambda p, m: None)
    withdraw(found)
    assert found not in CONTRIBUTIONS


# -- the bookmarks box ---------------------------------------------------------------------------


def test_a_plugins_place_is_listed_and_goes_there(tmp_path, monkeypatch):
    from navigator.lib.config import bookmarks

    monkeypatch.setattr(bookmarks, "mounted_places", lambda *args, **kwargs: [])
    (tmp_path / "start").mkdir()
    (tmp_path / "there").mkdir()
    threads = []

    def provider():
        import threading

        threads.append(threading.current_thread().name)
        return [("~Q~uiet place", str(tmp_path / "there"))]

    bookmarks.register_places(provider, owner="p")
    app = navigator(tmp_path / "start")
    seen = []
    run_app(app, [KeyEvent("f1", alt=True), BOX, lambda a: seen.append(captions(a)),
                  KeyEvent("q", char="q"), Until(lambda a: a.manager.left.path == tmp_path / "there")])
    assert "Quiet place" in seen[0] and seen[0].index("Quiet place") < seen[0].index("Link")
    assert threads and threads[0] != "MainThread"


def test_a_failing_place_provider_costs_only_its_places(tmp_path, monkeypatch):
    from navigator.lib.config import bookmarks
    from navigator.lib.system import errorlog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    HOOKS.error_sink = errorlog.append
    bookmarks.register_places(lambda: 1 / 0, owner="bad")
    bookmarks.register_places(lambda: [("Good", "/")], owner="good")
    assert bookmarks.provided_places() == [("Good", "/")]
    assert any("of bad" in context for context in reported)


# -- F2's user menu ------------------------------------------------------------------------------


def test_a_user_menu_layer_follows_the_files_own_items(tmp_path):
    from navigator.lib.config import usermenu

    menu = usermenu.parse("Mine = echo mine\n", tmp_path / "menu.ini", True)
    usermenu.add_layer("[Plugin]\nTheirs = echo theirs\n", owner="p")
    path = tmp_path / "layer.ini"
    path.write_text("Also = echo also\n")
    usermenu.add_layer(path, owner="q")
    usermenu.add_layer("not a menu line\n", owner="bad")
    done = usermenu.layered(menu)
    shape = [(entry.caption, entry.is_line, [child.caption for child in entry.children]) for entry in done.items]
    assert shape == [("Mine", False, []), ("", True, []), ("Plugin", False, ["Theirs"]), ("Also", False, [])]
    assert usermenu.remove_layers("p") == 1
    assert usermenu.layered(usermenu.parse("", tmp_path / "menu.ini", True)).items[0].caption == "Also"


def test_f2_shows_the_plugins_items(tmp_path, monkeypatch):
    from navigator.lib.config import usermenu

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "cfg"))
    (tmp_path / "cfg" / "navigator").mkdir(parents=True)
    (tmp_path / "cfg" / "navigator" / "menu.ini").write_text("Mine = echo mine\n")
    (tmp_path / "work").mkdir()
    usermenu.add_layer("Plugin item = echo plugin\n", owner="p")
    app = navigator(tmp_path / "work")
    seen = []
    run_app(app, [lambda a: a.shell.spawn(a.shell.user_menu()), BOX, lambda a: seen.append(captions(a)),
                  KeyEvent("escape")])
    assert seen[0][0] == "Mine" and seen[0][-1] == "Plugin item"


# -- Options > Settings --------------------------------------------------------------------------


def make_page_class():
    from navml.widgets.dialog.check_boxes import CheckBoxes
    from navigator.widgets.setup.settings_page import SettingsPage

    class PlugPage(SettingsPage):
        section_name = "plug"
        title = "Plug"

        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.box = CheckBoxes(items=["~E~nabled"])
            self.add(self.box)
            self.box.value = 1 if self.section.on else 0

        def accept(self):
            return {"on": bool(self.box.value & 1)}

    return PlugPage


@pytest.fixture
def plug_section():
    from navigator import settings
    from navigator.settings import Section, Setting

    class PlugData(Section):
        name = "plug"
        title = "Plug"
        on: bool = Setting(False, doc="On")

    settings.register_section(PlugData)
    yield PlugData
    settings.unregister_section(PlugData)


def test_a_plugins_settings_page_opens_and_ok_saves_its_section(tmp_path, monkeypatch, plug_section):
    from navigator.settings import SETTINGS
    from navigator.widgets.setup.settings_dialog import settings_dialog

    monkeypatch.setattr(SETTINGS, "path", tmp_path / "navigator.ini")
    PlugPage = make_page_class()
    settings_dialog.register_page("plugin_plug", PlugPage, ("plug",), owner="p")
    assert "plug" in settings_dialog.all_sections()
    app = navigator(tmp_path, 100)
    seen = {}

    def dialog(a):
        return next((c for c in a.root.children if isinstance(c, settings_dialog.SettingsDialog)), None)

    def tick(a):
        page = dialog(a).page("plugin_plug")
        seen["title"] = page.title
        seen["front"] = dialog(a).tabs.pages[dialog(a).tabs.current] is page
        page.box.value = 1

    run_app(app, [lambda a: a.shell.spawn(a.shell.settings(tab="plugin_plug")),
                  Until(lambda a: dialog(a) is not None), tick, KeyEvent("enter"),
                  Until(lambda a: dialog(a) is None and SETTINGS.plug.on)])
    assert seen["title"] == "Plug" and seen["front"]
    assert SETTINGS.plug.on is True
    assert "[plug]" in (tmp_path / "navigator.ini").read_text()


def test_a_page_that_cannot_be_built_is_left_out_and_the_dialog_still_opens(tmp_path, monkeypatch, plug_section):
    from navigator.lib.system import errorlog
    from navigator.widgets.setup.settings_dialog import settings_dialog

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))

    def broken():
        raise RuntimeError("no page")

    settings_dialog.register_page("plugin_broken", broken, ("plug",), owner="bad")
    app = navigator(tmp_path, 100)
    seen = []

    def dialog(a):
        return next((c for c in a.root.children if isinstance(c, settings_dialog.SettingsDialog)), None)

    run_app(app, [lambda a: a.shell.spawn(a.shell.settings()), Until(lambda a: dialog(a) is not None),
                  lambda a: seen.append(dialog(a).accept()), KeyEvent("escape")])
    assert "plug" not in seen[0] and "system" in seen[0]
    assert any("plugin_broken of bad" in context for context in reported)


def test_a_page_id_must_be_new():
    from navigator.widgets.setup.settings_dialog import settings_dialog

    with pytest.raises(ValueError):
        settings_dialog.register_page("system", lambda: None, ("system",))
    with pytest.raises(ValueError):
        settings_dialog.register_page("plugin_x", lambda: None, ())


# -- through the Host ----------------------------------------------------------------------------


def test_the_host_adds_and_takes_away_its_popups_and_page(tmp_path):
    from navigator.lib.config import bookmarks, usermenu
    from navigator.widgets.setup.settings_dialog import settings_dialog

    folder = tmp_path / "plugins"
    folder.mkdir()
    (folder / "pop.py").write_text(textwrap.dedent('''
        from navigator.widgets.manager.panel import Panel

        def register(host):
            host.contribute_context_menu(Panel, lambda panel, menu: None)
            host.register_places(lambda: [])
            host.add_user_menu("Item = echo item\\n")
            host.page = host.register_settings_page("", lambda: None, "system")
        '''))
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    plugin = found.get("pop")
    assert plugin.state == "registered", plugin.error
    assert plugin.host.page == "plugin_pop" and "plugin_pop" in settings_dialog.ADDED_PAGES
    assert any(each.owner == "pop" for each in CONTRIBUTIONS)
    assert any(owner == "pop" for _, owner in bookmarks.PLACE_PROVIDERS)
    assert any(owner == "pop" for owner, _ in usermenu.LAYERS)
    asyncio.run(found.stop(object()))
    assert "plugin_pop" not in settings_dialog.ADDED_PAGES
    assert not any(each.owner == "pop" for each in CONTRIBUTIONS)
    assert not any(owner == "pop" for _, owner in bookmarks.PLACE_PROVIDERS)
    assert not any(owner == "pop" for owner, _ in usermenu.LAYERS)
