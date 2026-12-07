"""Plugins: found, registered, started and stopped; and the hooks Navigator fires for them."""

from __future__ import annotations

import asyncio
import sys
import textwrap
from pathlib import Path

import pytest

from navkit.hooks import HOOKS
from navigator.__main__ import Navigator, load_plugins, main
from navigator.lib.plugins import PACKAGE, Plugins
from navigator.settings import SETTINGS
from tests.conftest import FakeTerminal, Until, run_app


@pytest.fixture(autouse=True)
def _fresh_plugin_modules():
    """A plugin imported by one test is not found by the next."""
    before = {name for name in sys.modules if name == PACKAGE or name.startswith(PACKAGE + ".")}
    yield
    for name in [n for n in sys.modules if (n == PACKAGE or n.startswith(PACKAGE + ".")) and n not in before]:
        del sys.modules[name]
    sys.modules.pop(PACKAGE, None)


@pytest.fixture
def folder(tmp_path):
    place = tmp_path / "plugins"
    place.mkdir()
    return place


def write(folder: Path, name: str, source: str) -> Path:
    path = folder / (name if name.endswith(".py") else name + ".py")
    path.write_text(textwrap.dedent(source))
    return path


def test_plugins_are_found_in_the_directory_by_name_and_junk_is_left_alone(folder):
    write(folder, "beta", "")
    write(folder, "alpha", "")
    write(folder, "_private", "")
    write(folder, "not-a-name", "")
    (folder / "notes.txt").write_text("x")
    (folder / "pkg").mkdir()
    (folder / "pkg" / "__init__.py").write_text("")
    (folder / "bare").mkdir()
    found = Plugins.discover(folder=folder, entry_points=[])
    assert found.names == ["alpha", "beta", "pkg"]
    assert all(plugin.state == "found" for plugin in found)


def test_a_name_taken_by_an_entry_point_is_not_loaded_twice(folder):
    class Point:
        name = "alpha"
        value = "somewhere:alpha"

        def load(self):
            raise AssertionError("not loaded here")

    write(folder, "alpha", "")
    found = Plugins.discover(folder=folder, entry_points=[Point()])
    assert found.names == ["alpha"] and "entry point" in found.items[0].source
    assert any("name is taken" in problem for problem in found.problems)


def test_a_plugin_goes_through_register_start_stop(folder):
    write(folder, "life", """
        steps = []

        def register(host):
            steps.append(("register", host.name))

        async def start(app):
            steps.append(("start", type(app).__name__))

        def stop(app):
            steps.append(("stop", type(app).__name__))
        """)
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    plugin = found.get("life")
    assert plugin.state == "registered"
    steps = plugin.module.steps
    assert steps == [("register", "life")]

    class App:
        pass

    async def go():
        await found.start(App())
        assert plugin.state == "started"
        await found.stop(App())

    asyncio.run(go())
    assert steps == [("register", "life"), ("start", "App"), ("stop", "App")]
    assert plugin.state == "stopped"


def test_a_plugin_needs_none_of_the_three_functions(folder):
    write(folder, "empty", "x = 1")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    asyncio.run(found.start(object()))
    asyncio.run(found.stop(object()))
    assert found.get("empty").state == "stopped" and not found.problems


def test_a_package_plugin_can_import_its_own_modules_relatively(folder):
    package = folder / "pack"
    package.mkdir()
    (package / "__init__.py").write_text("from .inner import VALUE\n")
    (package / "inner.py").write_text("VALUE = 42\n")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    assert found.get("pack").state == "registered"
    assert found.get("pack").module.VALUE == 42


def test_a_plugin_that_fails_to_load_is_left_out_and_the_rest_run(folder, tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    write(folder, "a_bad", "raise RuntimeError('cannot load')")
    write(folder, "b_good", "def register(host): host.on('file.saved', lambda call: None)")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    assert found.get("a_bad").state == "failed"
    assert "cannot load" in found.get("a_bad").error
    assert found.get("b_good").state == "registered"
    assert any("a_bad" in problem and "left out" in problem for problem in found.problems)
    assert "cannot load" in (tmp_path / "errors.log").read_text()


def test_a_plugin_failing_in_register_loses_what_it_had_subscribed(folder, tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    write(folder, "half", """
        def register(host):
            host.on("file.saved", lambda call: None)
            raise RuntimeError("halfway")
        """)
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    assert found.get("half").state == "failed"
    assert not HOOKS.has("file.saved")


def test_a_plugin_failing_in_start_or_stop_does_not_stop_the_others(folder, tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    write(folder, "a_starts_badly", "def start(app): raise RuntimeError('no start')")
    write(folder, "b_fine", "seen = []\ndef start(app): seen.append('start')\ndef stop(app): seen.append('stop')")
    write(folder, "c_stops_badly", "def stop(app): raise RuntimeError('no stop')")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)

    async def go():
        await found.start(object())
        await found.stop(object())

    asyncio.run(go())
    assert found.get("a_starts_badly").state == "failed"
    assert found.get("b_fine").module.seen == ["start", "stop"]
    assert found.get("c_stops_badly").state == "failed"
    assert len(found.problems) == 2


def test_an_async_start_that_never_ends_is_given_up_on(folder, tmp_path, monkeypatch):
    from navigator.lib import plugins
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    monkeypatch.setattr(plugins, "START_TIMEOUT", 0.05)
    write(folder, "slow", "import asyncio\nasync def start(app): await asyncio.sleep(60)")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    asyncio.run(found.start(object()))
    assert found.get("slow").state == "failed"


def test_stopping_takes_a_plugins_hooks_and_closers_away(folder):
    write(folder, "hooked", """
        undone = []

        def register(host):
            host.on("file.saved", lambda call: None)
            host.on_close(lambda: undone.append("first"))
            host.on_close(lambda: undone.append("second"))
        """)
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    assert HOOKS.has("file.saved")
    asyncio.run(found.stop(object()))
    assert not HOOKS.has("file.saved")
    assert found.get("hooked").module.undone == ["second", "first"]


def test_a_plugin_named_in_the_settings_is_never_imported(folder):
    write(folder, "off", "raise RuntimeError('imported')")
    found = Plugins.discover(folder=folder, disabled=("off",), entry_points=[])
    found.register(folder)
    assert found.get("off").state == "disabled" and not found.problems


def test_host_on_checks_the_hook_name_and_phase(folder):
    write(folder, "typo", "def register(host): host.on('file.savd', lambda call: None)")
    write(folder, "phase", "def register(host): host.on('file.saved', lambda call: None, phase='before')")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    assert found.get("typo").state == "failed" and "file.saved" in found.get("typo").error
    assert found.get("phase").state == "failed" and "cannot be vetoed" in found.get("phase").error


def test_register_package_makes_markup_and_catalogues_findable(folder, monkeypatch):
    from navkit import i18n

    package = folder / "withlocales"
    (package / "locales").mkdir(parents=True)
    (package / "__init__.py").write_text(
        "def register(host):\n    host.register_package(__name__)\n")
    (package / "locales" / "__init__.py").write_text("")
    (package / "locales" / "lv.toml").write_text('[meta]\nname = "Latviešu"\n[strings]\n"Plugin text" = "Spraudņa teksts"\n')
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register(folder)
    assert found.get("withlocales").state == "registered"
    i18n.LOCALE.code = "lv"
    assert i18n.tr("Plugin text") == "Spraudņa teksts"


# -- the settings and the command line ---------------------------------------------------------


def test_load_plugins_honours_no_plugins_and_the_settings(folder, monkeypatch):
    import navigator.lib.plugins as plugins_module

    write(folder, "loaded", "")
    monkeypatch.setattr(plugins_module, "directory", lambda: folder)
    monkeypatch.setattr(plugins_module.importlib.metadata, "entry_points", lambda group: [])
    assert load_plugins().names == ["loaded"]
    assert load_plugins(disabled=True).names == []
    monkeypatch.setitem(SETTINGS.extras, "plugins", {"enabled": "no"})
    assert load_plugins().names == []
    monkeypatch.setitem(SETTINGS.extras, "plugins", {"disabled": "other, loaded"})
    assert load_plugins().get("loaded").state == "disabled"


def test_the_plugins_section_is_read_as_written():
    from navigator.lib.plugins import configured

    assert configured({}) == (True, ())
    assert configured({"enabled": " No ", "disabled": "a,, b "}) == (False, ("a", "b"))
    assert configured({"enabled": "perhaps"}) == (True, ())


def test_the_plugins_section_survives_a_save_though_no_dialog_owns_it(tmp_path):
    from navigator.settings import Settings

    path = tmp_path / "navigator.ini"
    path.write_text("[plugins]\nenabled = no\ndisabled = a, b\n")
    settings = Settings()
    settings.load(path)
    settings.save(path)
    assert "disabled = a, b" in path.read_text()
    assert settings.extras["plugins"] == {"enabled": "no", "disabled": "a, b"}


def test_no_plugins_is_a_command_line_flag():
    with pytest.raises(SystemExit):
        main(["--help"])


# -- a plugin in a running Navigator -----------------------------------------------------------


def navigator(path, **kwargs) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(80, 24), **kwargs)


def test_started_with_the_desktop_a_plugin_adds_a_menu_item_and_stopped_before_it_goes(folder, tmp_path):
    write(folder, "menu", """
        from navkit.commands import Command

        class Hello(Command):
            title = "Hello"

        log = []

        def start(app):
            app.shell.on_hello = hello
            app.shell.menu.file.add_item("~H~ello plugin", Hello)
            log.append(("start", len(app.shell.desktop.windows())))

        async def hello(self=None):
            log.append("hello")
            return True

        def stop(app):
            log.append(("stop", len(app.shell.desktop.windows())))
        """)
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register(folder)
    module = app.plugins.get("menu").module
    run_app(app, [Until(lambda a: ("start", 1) in module.log)])
    assert module.log[0] == ("start", 1)
    # Stopped on the way out, while the desktop was still up.
    assert module.log[-1] == ("stop", 1)
    assert app.plugins.get("menu").state == "stopped"


def test_a_plugin_that_fails_to_start_is_said_in_a_toast_and_navigator_runs(folder, tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    write(folder, "bad", "def start(app): raise RuntimeError('nope')")
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register(folder)
    said = []
    run_app(app, [Until(lambda a: app.plugins.get("bad").state == "failed"),
                  lambda a: said.extend(t for t in app.plugins.problems)])
    assert any("nope" in text for text in said)
    assert "nope" in (tmp_path / "errors.log").read_text()


def test_window_opened_and_closed_name_the_window(tmp_path):
    from navml.widgets import Window

    seen = []
    HOOKS.on("window.opened", lambda call: seen.append(("opened", call["window"])))
    HOOKS.on("window.closed", lambda call: seen.append(("closed", call["window"])))
    app = navigator(tmp_path)
    window = Window(title="Plugin window")

    run_app(app, [lambda a: a.shell.desktop.open(window),
                  lambda a: window.close()])
    assert ("opened", window) in seen and ("closed", window) in seen
    assert seen.index(("opened", window)) < seen.index(("closed", window))


# -- the file hooks, through the real pipelines --------------------------------------------------


def tree(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "dst").mkdir()
    (tmp_path / "src" / "one.txt").write_text("1")
    (tmp_path / "src" / "two.txt").write_text("2")
    return tmp_path / "src", tmp_path / "dst"


def entries(panel, *names):
    return [entry for entry in panel.items if entry.name in names]


def test_a_copy_asks_before_and_tells_after(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.copy", lambda call: seen.append(("before", [p.name for p in call["sources"]], call["target"])),
             phase="before")
    HOOKS.on("file.copy", lambda call: seen.append(("after", [p.name for p in call["done"]], call["stopped"])))
    HOOKS.on("file.move", lambda call: seen.append("move"), phase="before")

    def copy(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt"), dst, move=False, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), copy, Until(lambda a: len(seen) >= 2)])
    assert (dst / "one.txt").read_text() == "1"
    assert seen[0][0] == "before" and seen[0][1] == ["one.txt"]
    assert seen[1] == ("after", ["one.txt"], False)
    assert "move" not in seen


def test_a_plugin_can_refuse_a_copy_and_say_why(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    toasts = []
    HOOKS.on("file.copy", lambda call: call.veto("read-only today"), phase="before")
    after = []
    HOOKS.on("file.copy", lambda call: after.append(1))

    def copy(a):
        panel = a.manager.left
        a.shell.toast = lambda text, title="": toasts.append((title, text))
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt"), dst, move=False, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), copy, Until(lambda a: toasts)])
    assert toasts == [("Copy", "read-only today")]
    assert not (dst / "one.txt").exists() and not after


def test_a_plugin_can_change_what_is_copied(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))

    def only_two(call):
        call.data["sources"] = [p for p in call["sources"] if p.name == "two.txt"]

    HOOKS.on("file.copy", only_two, phase="before")
    finished = []
    HOOKS.on("file.copy", lambda call: finished.append(1))

    def copy(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt", "two.txt"), dst,
                                               move=False, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), copy, Until(lambda a: finished)])
    assert (dst / "two.txt").exists() and not (dst / "one.txt").exists()


def test_a_move_is_its_own_hook(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.move", lambda call: seen.append("before"), phase="before")
    HOOKS.on("file.move", lambda call: seen.append("after"))
    HOOKS.on("file.copy", lambda call: seen.append("copy"), phase="before")

    def move(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt"), dst, move=True, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), move, Until(lambda a: "after" in seen)])
    assert seen == ["before", "after"]


def test_erase_is_asked_and_can_be_refused(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.erase", lambda call: seen.append(("before", call["trash"])), phase="before", priority=0)
    HOOKS.on("file.erase", lambda call: call.veto() if call["sources"][0].name == "one.txt" else None,
             phase="before", priority=1)
    HOOKS.on("file.erase", lambda call: seen.append(("after", [p.name for p in call["done"]])))

    def erase(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.erase_entries(panel, entries(panel, "one.txt"), quiet=True))
        a.manager.spawn(a.manager.erase_entries(panel, entries(panel, "two.txt"), quiet=True))

    run_app(app, [Until(lambda a: a.manager.left.items), erase, Until(lambda a: ("after", ["two.txt"]) in seen)])
    assert (src / "one.txt").exists()
    assert ("after", ["two.txt"]) in seen and ("after", ["one.txt"]) not in seen


def test_mkdir_is_asked_and_told(tmp_path):
    from navigator.widgets.file_ops.make_directory import make_directory_in

    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.mkdir", lambda call: call.veto("no") if call["name"] == "denied" else seen.append(
        ("before", call["name"])), phase="before")
    HOOKS.on("file.mkdir", lambda call: seen.append(("after", [m.name for m in call["made"]])))
    results = []

    async def go(a):
        results.append(await make_directory_in(a, tmp_path, "a/b"))
        results.append(await make_directory_in(a, tmp_path, "denied"))

    run_app(app, [lambda a: a.shell.spawn(go(a)), Until(lambda a: len(results) == 2)])
    assert (tmp_path / "a" / "b").is_dir() and not (tmp_path / "denied").exists()
    assert results[1] is None
    assert seen == [("before", "a/b"), ("after", ["a", "b"])]


def test_a_rename_is_asked_and_told_and_can_be_given_another_name(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []

    def shout(call):
        place, old, new = call["pairs"][0]
        call.data["pairs"] = [(place, old, new.upper())]

    HOOKS.on("file.rename", shout, phase="before")
    HOOKS.on("file.rename", lambda call: seen.append([(old, new) for _, old, new in call["pairs"]]))

    def rename(a):
        panel = a.manager.left
        entry = entries(panel, "one.txt")[0]
        a.manager.spawn(a.manager._rename_entry(panel, entry, "uno.txt"))

    run_app(app, [Until(lambda a: a.manager.left.items), rename, Until(lambda a: seen)])
    assert (src / "UNO.TXT").exists() and not (src / "one.txt").exists()
    assert seen == [[("one.txt", "UNO.TXT")]]


def test_a_panel_says_when_it_came_to_a_directory(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    arrived = []
    HOOKS.on("panel.directory_changed", lambda call: arrived.append(
        (call["panel"], call["location"], call["previous"])))

    def go(a):
        a.manager.left.path = dst

    run_app(app, [Until(lambda a: a.manager.left.items), go,
                  Until(lambda a: any(loc.local == dst for _, loc, _ in arrived))])
    mine = [(loc.local, prev.local if prev else None) for panel, loc, prev in arrived if panel is app.manager.left]
    assert (dst, src) in mine


def test_a_reread_of_the_same_directory_is_not_a_change(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    arrived = []
    HOOKS.on("panel.directory_changed", lambda call: arrived.append(call["panel"]))

    def reread(a):
        arrived.clear()
        a.manager.left.reload()

    run_app(app, [Until(lambda a: a.manager.left.items), reread,
                  Until(lambda a: not a.manager.left.scanning)], timeout=10)
    assert app.manager.left not in arrived


def test_tagging_fires_the_selection_hook_once_per_batch(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    tagged = []
    HOOKS.on("panel.selection_changed", lambda call: tagged.append((call["panel"], len(call["marked"]))))

    def tag(a):
        panel = a.manager.left
        tagged.clear()
        panel.marked = frozenset(e.key for e in panel.items if e.name.endswith(".txt"))

    run_app(app, [Until(lambda a: a.manager.left.items), tag, Until(lambda a: tagged)])
    assert tagged == [(app.manager.left, 2)]


def test_saving_a_section_of_the_settings_fires_the_hook(tmp_path):
    from navigator.settings import Settings

    seen = []
    HOOKS.on("settings.saved", lambda call: seen.append(call["section"]))
    settings = Settings()
    settings.save(tmp_path / "navigator.ini", section="system")
    settings.save(tmp_path / "navigator.ini")
    assert seen == ["system", None]


def test_a_connection_made_and_lost_is_told(monkeypatch):
    from navigator.lib.drives import Drive, unmount
    from navigator.lib.drives import sessions
    from navigator.lib.drives.location import Site

    seen = []
    HOOKS.on("drive.connected", lambda call: seen.append(("connected", call["site"])))
    HOOKS.on("drive.lost", lambda call: seen.append(("lost", call["site"], call["why"])))
    site = Site("memtest", "host")

    class Fake(Drive):
        def __init__(self):
            self.site = site

        def close(self):
            pass

    class Module:
        @staticmethod
        def connect(wanted, answers):
            return Fake()

    monkeypatch.setattr(sessions, "scheme_module", lambda scheme: Module)
    try:
        sessions.SESSIONS.connect(site)
        sessions.SESSIONS.close(site, "lost")
    finally:
        unmount(site)
    assert seen == [("connected", site), ("lost", site, "lost")]


def test_a_job_that_ends_says_so(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("job.finished", lambda call: seen.append((call["title"], call["stopped"], call["failed"])))

    def copy(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt"), dst, move=False, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), copy, Until(lambda a: seen)])
    assert seen == [("Copy", False, False)]
