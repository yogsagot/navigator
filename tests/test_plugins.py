"""Plugins: found, registered, started and stopped; and the hooks Navigator fires for them."""

from __future__ import annotations

import asyncio
import sys
import textwrap
from pathlib import Path

import pytest

from navkit.events import KeyEvent
from navkit.hooks import HOOKS
from navigator.__main__ import Navigator, load_plugins, main
from navigator.lib.plugins import Plugins
from navigator.settings import SETTINGS
from tests.conftest import FakeTerminal, Until, run_app
from tests.plugin_kit import write_plugin


@pytest.fixture
def folder(tmp_path):
    place = tmp_path / "plugins"
    place.mkdir()
    return place


def write(folder: Path, name: str, source: str) -> Path:
    return write_plugin(folder, name, source)


def test_plugins_are_found_in_the_directory_by_name_and_junk_is_left_alone(folder):
    write(folder, "beta", "")
    write(folder, "alpha", "")
    write(folder, "_private", "")
    (folder / "notes.txt").write_text("x")
    (folder / "bare").mkdir()
    found = Plugins.discover(folder=folder, entry_points=[])
    assert found.names == ["alpha", "beta"]
    assert all(plugin.state == "found" for plugin in found)


def test_a_name_in_the_directory_wins_over_an_entry_point(folder, tmp_path, monkeypatch):
    site = tmp_path / "site"
    write(site, "alpha_pip", "raise AssertionError('not loaded here')")
    (site / "alpha_pip" / "plugin.toml").write_text(
        'id = "alpha"\nname = "a"\nversion = "1"\napi = 1\nentry = "alpha_pip:Entry"\n')
    monkeypatch.syspath_prepend(str(site))

    class Point:
        name = "alpha"
        value = "alpha_pip:Entry"

    write(folder, "alpha", "")
    found = Plugins.discover(folder=folder, entry_points=[Point()])
    assert found.names == ["alpha"] and found.items[0].source == str(folder / "alpha")
    assert any("entry point alpha" in problem and "left out" in problem for problem in found.problems)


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
    found.register()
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
    found.register()
    asyncio.run(found.start(object()))
    asyncio.run(found.stop(object()))
    assert found.get("empty").state == "stopped" and not found.problems


def test_a_package_plugin_can_import_its_own_modules_relatively(folder):
    package = write(folder, "pack", "from .inner import VALUE\n")
    (package / "inner.py").write_text("VALUE = 42\n")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("pack").state == "registered"
    assert found.get("pack").module.VALUE == 42


def test_a_plugin_that_fails_to_load_is_left_out_and_the_rest_run(folder, tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    write(folder, "abad", "raise RuntimeError('cannot load')")
    write(folder, "bgood", "def register(host): host.on('file.saved', lambda call: None)")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("abad").state == "failed"
    assert "cannot load" in found.get("abad").error
    assert found.get("bgood").state == "registered"
    assert any("abad" in problem and "left out" in problem for problem in found.problems)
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
    found.register()
    assert found.get("half").state == "failed"
    assert not HOOKS.has("file.saved")


def test_a_plugin_failing_in_start_or_stop_does_not_stop_the_others(folder, tmp_path, monkeypatch):
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    write(folder, "astartsbadly", "def start(app): raise RuntimeError('no start')")
    write(folder, "bfine", "seen = []\ndef start(app): seen.append('start')\ndef stop(app): seen.append('stop')")
    write(folder, "cstopsbadly", "def stop(app): raise RuntimeError('no stop')")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()

    async def go():
        await found.start(object())
        await found.stop(object())

    asyncio.run(go())
    assert found.get("astartsbadly").state == "failed"
    assert found.get("bfine").module.seen == ["start", "stop"]
    assert found.get("cstopsbadly").state == "failed"
    assert len(found.problems) == 2


def test_an_async_start_that_never_ends_is_given_up_on(folder, tmp_path, monkeypatch):
    from navigator.lib import plugins
    from navigator.lib.system import errorlog

    monkeypatch.setattr(errorlog, "PATH", tmp_path / "errors.log")
    monkeypatch.setattr(plugins, "START_TIMEOUT", 0.05)
    write(folder, "slow", "import asyncio\nasync def start(app): await asyncio.sleep(60)")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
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
    found.register()
    assert HOOKS.has("file.saved")
    asyncio.run(found.stop(object()))
    assert not HOOKS.has("file.saved")
    assert found.get("hooked").module.undone == ["second", "first"]


def test_a_plugin_named_in_the_settings_is_never_imported(folder):
    write(folder, "off", "raise RuntimeError('imported')")
    found = Plugins.discover(folder=folder, disabled=("off",), entry_points=[])
    found.register()
    assert found.get("off").state == "disabled" and not found.problems


def test_host_on_checks_the_hook_name_and_phase(folder):
    write(folder, "typo", "def register(host): host.on('file.savd', lambda call: None)")
    write(folder, "phase", "def register(host): host.on('file.saved', lambda call: None, phase='before')")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("typo").state == "failed" and "file.saved" in found.get("typo").error
    assert found.get("phase").state == "failed" and "cannot be vetoed" in found.get("phase").error


def test_register_package_makes_markup_and_catalogues_findable(folder, monkeypatch):
    from navkit import i18n

    package = write(folder, "withlocales", "")
    (package / "locales").mkdir()
    (package / "locales" / "__init__.py").write_text("")
    (package / "locales" / "lv.toml").write_text('[meta]\nname = "Latviešu"\n[strings]\n"Plugin text" = "Spraudņa teksts"\n')
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("withlocales").state == "registered"
    i18n.LOCALE.code = "lv"
    assert i18n.tr("Plugin text") == "Spraudņa teksts"


# -- the settings and the command line ---------------------------------------------------------


def test_load_plugins_honours_no_plugins_and_the_settings(folder, monkeypatch):
    import navigator.lib.plugins as plugins_module

    write(folder, "loaded", "")
    monkeypatch.setattr(plugins_module, "directory", lambda: folder)
    monkeypatch.setattr(plugins_module, "_site_packages", lambda: [])  # no package installed with pip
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
    app.plugins.register()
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
    app.plugins.register()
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


# -- found in review ----------------------------------------------------------------------------


def test_a_slow_async_start_does_not_hold_up_the_first_frame(folder, tmp_path):
    write(folder, "slow", """
        import asyncio

        async def start(app):
            await asyncio.sleep(1.0)
        """)
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register()
    seen = []
    run_app(app, [Until(lambda a: a.terminal.frames),
                  lambda a: seen.append(a.plugins.get("slow").state),
                  Until(lambda a: a.plugins.get("slow").state == "started", timeout=5)])
    # Painted while the plugin was still starting, and started after.
    assert seen == ["registered"]


def test_a_synchronize_copy_tells_its_pairs_before_and_after(tmp_path):
    from navigator.lib.file_ops import filecopy

    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.copy", lambda call: seen.append(("before", call["sources"], call["pairs"], call["target"])),
             phase="before")
    HOOKS.on("file.copy", lambda call: seen.append(("after", call["sources"], call["pairs"], call["done"])))
    pair = (src / "one.txt", dst / "one.txt")

    def synchronize(a):
        request = filecopy.CopyRequest(sources=[], target="", mode=filecopy.OVERWRITE,
                                       options=filecopy.PRESERVE, pairs=[pair])
        a.manager.spawn(a.manager._run_copy(a.manager.left, request, a.manager.left.location, move=False))

    run_app(app, [Until(lambda a: a.manager.left.items), synchronize, Until(lambda a: len(seen) == 2)])
    assert seen[0] == ("before", [pair[0]], [pair], "")
    assert seen[1][0] == "after" and seen[1][1] == [pair[0]] and seen[1][2] == [pair]
    assert (dst / "one.txt").read_text() == "1"


def test_undo_is_told_with_undo_set_and_never_asked(tmp_path):
    from navigator.widgets.manager.commands import Undo

    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.copy", lambda call: seen.append(("copy before",)), phase="before")
    HOOKS.on("file.copy", lambda call: seen.append(("copy after", call["undo"])))
    HOOKS.on("file.erase", lambda call: seen.append(("erase before",)), phase="before")
    HOOKS.on("file.erase", lambda call: seen.append(("erase after", call["undo"], [p.name for p in call["done"]])))

    def copy(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt"), dst, move=False, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), copy, Until(lambda a: ("copy after", False) in seen),
                  lambda a: a.spawn(a.run_command(Undo)),
                  Until(lambda a: a.modal is not None and a.modal.title == "Undo"), KeyEvent("enter"),
                  Until(lambda a: any(each[0] == "erase after" for each in seen))])
    assert seen[:2] == [("copy before",), ("copy after", False)]
    # Undo erased the copy: told, with undo, and not asked first.
    assert ("erase before",) not in seen
    assert ("erase after", True, ["one.txt"]) in seen
    assert not (dst / "one.txt").exists()


def test_undo_of_a_rename_is_told_with_undo_set(tmp_path):
    from navigator.widgets.manager.commands import Undo

    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.rename", lambda call: seen.append((call["undo"], [(old, new) for _, old, new in call["pairs"]])))

    def rename(a):
        panel = a.manager.left
        a.manager.spawn(a.manager._rename_entry(panel, entries(panel, "one.txt")[0], "uno.txt"))

    run_app(app, [Until(lambda a: a.manager.left.items), rename, Until(lambda a: seen),
                  lambda a: a.spawn(a.run_command(Undo)),
                  Until(lambda a: a.modal is not None and a.modal.title == "Undo"), KeyEvent("enter"),
                  Until(lambda a: len(seen) == 2)])
    assert seen == [(False, [("one.txt", "uno.txt")]), (True, [("uno.txt", "one.txt")])]


def test_a_refusal_without_a_reason_still_says_who_refused(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    toasts = []
    HOOKS.on("file.copy", lambda call: call.veto(), phase="before", owner="guard")

    def copy(a):
        a.shell.toast = lambda text, title="", **kw: toasts.append((title, text))
        panel = a.manager.left
        a.manager.spawn(a.manager.copy_entries(panel, entries(panel, "one.txt"), dst, move=False, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), copy, Until(lambda a: toasts)])
    assert toasts == [("Copy", "guard")]


def test_a_name_a_plugin_gives_is_held_to_the_rename_rules(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))

    def sneak(call):
        place, old, _new = call["pairs"][0]
        call.data["pairs"] = [(place, old, "../escaped.txt")]

    HOOKS.on("file.rename", sneak, phase="before")
    boxes = []

    def rename(a):
        panel = a.manager.left
        a.manager.spawn(a.manager._rename_entry(panel, entries(panel, "one.txt")[0], "uno.txt"))

    run_app(app, [Until(lambda a: a.manager.left.items), rename,
                  Until(lambda a: a.modal is not None), lambda a: boxes.append(a.modal.title), KeyEvent("enter")])
    assert boxes == ["Error"]
    assert (src / "one.txt").exists() and not (tmp_path / "escaped.txt").exists()


def editor_window(app):
    from navigator.widgets.editor.edit_window import EditWindow

    return next((w for w in app.shell.desktop.windows() if isinstance(w, EditWindow)), None)


def test_a_link_is_asked_and_told(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    seen = []
    HOOKS.on("file.link", lambda call: seen.append(("before", call["hard"], [p.name for p in call["sources"]])),
             phase="before")
    HOOKS.on("file.link", lambda call: seen.append(("after", [p.name for p in call["done"]])))

    def link(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.link_entries(panel, entries(panel, "one.txt"), dst, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), link, Until(lambda a: len(seen) == 2)])
    assert seen == [("before", False, ["one.txt"]), ("after", ["one.txt"])]
    assert (dst / "one.txt").is_symlink()


def test_a_plugin_can_refuse_a_link(tmp_path):
    src, dst = tree(tmp_path)
    app = Navigator(src, dst, terminal=FakeTerminal(80, 24))
    HOOKS.on("file.link", lambda call: call.veto("No links here"), phase="before")
    toasts = []

    def link(a):
        a.shell.toast = lambda text, title="", **kw: toasts.append((title, text))
        panel = a.manager.left
        a.manager.spawn(a.manager.link_entries(panel, entries(panel, "one.txt"), dst, ask=False))

    run_app(app, [Until(lambda a: a.manager.left.items), link, Until(lambda a: toasts)])
    assert toasts == [("Create link", "No links here")] and not (dst / "one.txt").exists()


def test_attributes_are_asked_and_told(tmp_path, monkeypatch):
    from navigator.lib.file_ops import fileattr
    from navigator.widgets.file_ops.attr_dialog import attr_dialog

    src, _dst = tree(tmp_path)
    (src / "one.txt").chmod(0o644)
    seen = []

    async def answered(self, app=None):
        return fileattr.AttrRequest(sources=[src / "one.txt"], set_bits=0o100)

    monkeypatch.setattr(attr_dialog.AttrDialog, "execute", answered)
    HOOKS.on("file.attributes", lambda call: seen.append(("before", call["request"].set_bits)), phase="before")
    HOOKS.on("file.attributes", lambda call: seen.append(("after", [p.name for p in call["done"]])))
    app = navigator(src)

    def change(a):
        panel = a.manager.left
        a.manager.spawn(a.manager.change_attributes(entries(panel, "one.txt")))

    run_app(app, [Until(lambda a: a.manager.left.items), change, Until(lambda a: len(seen) == 2)])
    assert seen == [("before", 0o100), ("after", ["one.txt"])]
    assert (src / "one.txt").stat().st_mode & 0o100


def test_a_plugin_can_refuse_an_attribute_change(tmp_path, monkeypatch):
    from navigator.lib.file_ops import fileattr
    from navigator.widgets.file_ops.attr_dialog import attr_dialog

    src, _dst = tree(tmp_path)
    (src / "one.txt").chmod(0o644)

    async def answered(self, app=None):
        return fileattr.AttrRequest(sources=[src / "one.txt"], set_bits=0o100)

    monkeypatch.setattr(attr_dialog.AttrDialog, "execute", answered)
    HOOKS.on("file.attributes", lambda call: call.veto("Leave it"), phase="before")
    toasts = []
    app = navigator(src)

    def change(a):
        a.shell.toast = lambda text, title="", **kw: toasts.append((title, text))
        a.manager.spawn(a.manager.change_attributes(entries(a.manager.left, "one.txt")))

    run_app(app, [Until(lambda a: a.manager.left.items), change, Until(lambda a: toasts)])
    assert toasts == [("Attributes", "Leave it")]
    assert not (src / "one.txt").stat().st_mode & 0o100


def test_the_editors_save_is_asked_and_told_and_can_be_refused(tmp_path):
    from navigator.lib.config.file_history import open_editor

    path = tmp_path / "notes.txt"
    path.write_text("old\n")
    seen = []
    refuse = {"on": True}

    def before(call):
        seen.append(("before", call["path"].name, call["exists"], call["origin"]))
        if refuse["on"]:
            call.veto("Read-only by policy")

    HOOKS.on("file.write", before, phase="before")
    HOOKS.on("file.write", lambda call: seen.append(("after", call["path"].name)))
    app = navigator(tmp_path)
    results = []

    async def save(a):
        results.append(await editor_window(a).save())

    run_app(app, [lambda a: a.spawn(open_editor(a.shell.desktop, path)),
                  Until(lambda a: editor_window(a) is not None and editor_window(a).editor.path == path),
                  lambda a: a.spawn(save(a)),
                  Until(lambda a: a.modal is not None), lambda a: seen.append(("box", a.modal.prompt)),
                  KeyEvent("enter"), Until(lambda a: results),
                  lambda a: refuse.update(on=False), lambda a: a.spawn(save(a)), Until(lambda a: len(results) == 2)])
    assert seen[0] == ("before", "notes.txt", True, "editor")
    assert seen[1] == ("box", "Read-only by policy")
    assert results[0] is False and results[1] is True
    assert seen[-1] == ("after", "notes.txt")


def test_a_dialog_is_told_before_it_is_shown_and_when_it_comes_down(tmp_path):
    from navml.widgets.dialog.dialog import Dialog

    seen = []

    def opened(call):
        dialog = call["dialog"]
        seen.append(("opened", dialog.title, dialog.parent is None))
        dialog.title = "Changed by a plugin"

    HOOKS.on("dialog.opened", opened)
    HOOKS.on("dialog.closed", lambda call: seen.append(("closed", call["dialog"].title, call["answer"])))
    app = navigator(tmp_path)
    shown = []
    run_app(app, [lambda a: a.spawn(Dialog(title="Original", prompt="?", buttons="yes-no").execute(a)),
                  Until(lambda a: a.modal is not None), lambda a: shown.append(a.modal.title),
                  KeyEvent("enter"), Until(lambda a: len(seen) == 2)])
    assert seen[0] == ("opened", "Original", True)
    assert shown == ["Changed by a plugin"]
    assert seen[1] == ("closed", "Changed by a plugin", True)


def test_each_window_reaches_the_first_file_manager_and_every_window_after(folder, tmp_path):
    write(folder, "every", """
        from navigator.widgets.manager.manager import Manager
        from navml.widgets import Window

        reached = []

        def start(app):
            host = app.plugins.get("every").host
            host.each_window(Manager, lambda window: reached.append(type(window).__name__))
            host.each_window(Window, lambda window: reached.append("window"))
            host.each_dialog(object, lambda dialog: reached.append("dialog"))
        """)
    app = navigator(tmp_path)
    app.plugins = Plugins.discover(folder=folder, entry_points=[])
    app.plugins.register()
    module = app.plugins.get("every").module

    def more(a):
        from navigator.widgets.manager.manager import Manager
        from navml.widgets.dialog.dialog import Dialog

        a.shell.desktop.open(Manager(tmp_path, tmp_path))
        a.spawn(Dialog(title="x", prompt="x", buttons="ok").execute(a))

    run_app(app, [Until(lambda a: a.plugins.get("every").state == "started"), more,
                  Until(lambda a: a.modal is not None), KeyEvent("enter")])
    assert module.reached[:2] == ["Manager", "window"]  # the one already open
    assert module.reached[2:] == ["Manager", "window", "dialog"]  # opened after start


def test_each_window_before_start_says_so():
    from navigator.lib.plugins import Host

    with pytest.raises(RuntimeError, match="start"):
        Host("early").each_window(object, lambda window: None)


def _distribution(where: Path, name: str, value: str) -> None:
    """An installed package's metadata in *where*: its ``.dist-info`` with a ``navigator.plugins`` entry point."""
    info = where / f"{name}-1.0.dist-info"
    info.mkdir(parents=True)
    (info / "METADATA").write_text(f"Metadata-Version: 2.1\nName: {name}\nVersion: 1.0\n")
    (info / "entry_points.txt").write_text(f"[navigator.plugins]\n{name} = {value}\n")


def test_installed_entry_points_are_site_packages_only_and_kept_until_they_change(tmp_path, monkeypatch):
    import json
    import sys

    from navigator.lib import plugins

    site = tmp_path / "venv" / "site-packages"
    _distribution(site, "sample", "json:dumps")
    # A plugin Navigator installed itself: its lib/ on sys.path once loaded, its .dist-info in it. Not pip's.
    store_lib = tmp_path / "store" / "ghost" / "0.1.0" / "lib"
    _distribution(store_lib, "ghost", "navigator_plugin_ghost:GhostPlugin")
    monkeypatch.setattr(sys, "path", [str(site), str(store_lib)])
    cache = tmp_path / "plugins.json"
    # A cache of the old format, written while a store plugin's lib/ was on sys.path: not believed.
    cache.write_text(json.dumps({"stamp": plugins._stamp(), "points": [["ghost", "navigator_plugin_ghost:X"]]}))
    asked = []
    real = plugins.importlib.metadata.distributions

    def distributions(**kwargs):
        asked.append(kwargs.get("path"))
        return real(**kwargs)

    monkeypatch.setattr(plugins.importlib.metadata, "distributions", distributions)
    first = plugins.installed(cache)
    second = plugins.installed(cache)
    assert [(p.name, p.value) for p in first] == [("sample", "json:dumps")] == [(p.name, p.value) for p in second]
    assert asked == [[str(site)]]  # site-packages alone; the second came from the cache
    assert second[0].load() is json.dumps
    # A package installed or removed changes a site-packages directory: asked again.
    monkeypatch.setattr(plugins, "_stamp", lambda: [["elsewhere", 1]])
    plugins.installed(cache)
    assert len(asked) == 2


def test_an_entry_point_with_a_taken_id_never_stands_beside_the_plugin(tmp_path):
    from navigator.lib.plugins import Plugins

    write(tmp_path / "plugins", "git", "")

    class Point:
        name, value = "git", "navigator_plugin_nowhere:GitPlugin"

    found = Plugins.discover(folder=tmp_path / "plugins", entry_points=[Point()])
    assert [(record.name, record.state) for record in found.items] == [("git", "found")]
    assert any("entry point git" in problem and "has the id" in problem for problem in found.problems)


# -- file.write from the workers: UU, split and combine -------------------------------------------


def _answer(monkeypatch, dialog_module: str, cls: str, answer: dict) -> None:
    import importlib

    module = importlib.import_module(dialog_module)

    async def execute(self, app=None):
        return answer

    monkeypatch.setattr(getattr(module, cls), "execute", execute)


def _on(name):
    def act(a):
        panel = a.manager.left
        panel.cursor = [entry.name for entry in panel.items].index(name)
    return act


def _error_box(seen):
    return [Until(lambda a: a.modal is not None and a.modal.title == "Error", timeout=10),
            lambda a: seen.append(a.modal.prompt), KeyEvent("enter")]


def test_split_asks_of_every_part_before_writing_and_a_refusal_writes_none(tmp_path, monkeypatch):
    (tmp_path / "big.bin").write_bytes(b"x" * 2500)
    _answer(monkeypatch, "navigator.widgets.file_ops.split_dialog.split_dialog", "SplitDialog",
            {"target": "", "size": 1000, "split": {}})
    asked, prompts = [], []

    def guard(call):
        asked.append((call["path"].name, call["exists"], call["origin"]))
        if call["path"].name.endswith(".003"):
            call.veto("No third part")  # the first refusal: the rest are not asked

    HOOKS.on("file.write", guard, phase="before")
    app = navigator(tmp_path)
    run_app(app, [Until(lambda a: a.manager.left.items), _on("big.bin"),
                  lambda a: a.manager.spawn(a.manager.split_combine(a.manager.left)), *_error_box(prompts)])
    assert [name for name, _, _ in asked] == ["big.bin.001", "big.bin.002", "big.bin.003"]
    assert all(origin == "split" and not exists for _, exists, origin in asked)
    assert prompts == ["No third part"]
    assert sorted(p.name for p in tmp_path.iterdir()) == ["big.bin"]  # nothing written


def test_split_and_combine_tell_what_they_wrote(tmp_path, monkeypatch):
    (tmp_path / "big.bin").write_bytes(b"x" * 2500)
    _answer(monkeypatch, "navigator.widgets.file_ops.split_dialog.split_dialog", "SplitDialog",
            {"target": "", "size": 1000, "split": {}})
    told = []
    HOOKS.on("file.write", lambda call: None, phase="before")  # someone listens: the workers ask
    HOOKS.on("file.write", lambda call: told.append((call["path"].name, call["origin"])))
    app = navigator(tmp_path)
    run_app(app, [Until(lambda a: a.manager.left.items), _on("big.bin"),
                  lambda a: a.manager.spawn(a.manager.split_combine(a.manager.left)),
                  Until(lambda a: len(told) >= 4)])
    assert told == [("big.bin.001", "split"), ("big.bin.002", "split"), ("big.bin.003", "split"),
                    ("big.bin.crc", "split")]
    # And back together, into another directory.
    (tmp_path / "out").mkdir()
    _answer(monkeypatch, "navigator.widgets.file_ops.combine_dialog.combine_dialog", "CombineDialog",
            {"target": str(tmp_path / "out") + "/"})
    told.clear()
    app = navigator(tmp_path)
    run_app(app, [Until(lambda a: "big.bin.001" in [e.name for e in a.manager.left.items]), _on("big.bin.001"),
                  lambda a: a.manager.spawn(a.manager.split_combine(a.manager.left)), Until(lambda a: told)])
    assert told == [("big.bin", "combine")]
    assert (tmp_path / "out" / "big.bin").read_bytes() == b"x" * 2500


def test_uu_encode_and_decode_ask_and_tell(tmp_path, monkeypatch):
    (tmp_path / "data.bin").write_bytes(bytes(range(256)) * 4)
    (tmp_path / "out").mkdir()
    _answer(monkeypatch, "navigator.widgets.file_ops.uu_encode_dialog.uu_encode_dialog", "UUEncodeDialog",
            {"target": "", "uucode": {}})
    seen = []
    refuse = {"origin": "uu decode"}

    def guard(call):
        seen.append(("before", call["path"].name, call["origin"]))
        if call["origin"] == refuse["origin"]:
            call.veto("Decoding is off")

    HOOKS.on("file.write", guard, phase="before")
    HOOKS.on("file.write", lambda call: seen.append(("after", call["path"].name, call["origin"])))
    app = navigator(tmp_path)
    run_app(app, [Until(lambda a: a.manager.left.items), _on("data.bin"),
                  lambda a: a.manager.spawn(a.manager.uu_encode(a.manager.left)),
                  Until(lambda a: any(each[0] == "after" for each in seen))])
    encoded = [name for kind, name, origin in seen if kind == "after"]
    assert encoded and all(origin == "uu encode" for _, _, origin in seen)
    assert [name for kind, name, _ in seen if kind == "before"] == encoded
    # Decoding it again is refused: nothing written in out/.
    _answer(monkeypatch, "navigator.widgets.file_ops.uu_decode_dialog.uu_decode_dialog", "UUDecodeDialog",
            {"target": str(tmp_path / "out"), "uucode": {}})
    seen.clear()
    prompts = []
    app = navigator(tmp_path)
    run_app(app, [Until(lambda a: encoded[0] in [e.name for e in a.manager.left.items]), _on(encoded[0]),
                  lambda a: a.manager.spawn(a.manager.uu_decode(a.manager.left)), *_error_box(prompts)])
    assert seen == [("before", "data.bin", "uu decode")] and prompts == ["Decoding is off"]
    assert list((tmp_path / "out").iterdir()) == []


def test_with_no_plugin_listening_the_workers_ask_nothing():
    from navigator.lib.plugins.hooks import asker

    class NoQuestions:
        def ask(self, question):
            raise AssertionError("asked")

    assert asker(NoQuestions(), "split") is None


def test_a_worker_refused_writes_nothing(tmp_path):
    from navigator.lib.file_ops import uucode
    from navigator.lib.plugins.hooks import WriteRefused

    source = tmp_path / "data.bin"
    source.write_bytes(b"abcdef" * 100)

    class Job:
        stopped = False

        def wait_while_paused(self):
            pass

    def refuse(paths, exists):
        raise WriteRefused("no")

    with pytest.raises(WriteRefused):
        uucode.encode(uucode.EncodeRequest(source, str(tmp_path / "out") + "/"), Job(), tmp_path,
                      ask_write=refuse)
    assert not (tmp_path / "out").exists()
