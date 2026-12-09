"""Options > Plugins: what it lists (this run beside the next start), what its
buttons write, the catalogue, *Restart now*, and plugins on F1's contents page."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from navigator.__main__ import Navigator
from navigator.lib.plugins import Plugins, index, overview, store
from navigator.settings import SETTINGS
from tests.conftest import FakeTerminal, Until, run_app
from tests.plugin_kit import write_plugin
from tests.test_plugin_store import plugin_wheel


@pytest.fixture(autouse=True)
def xdg(tmp_path, monkeypatch):
    for name in ("DATA", "CONFIG", "CACHE", "STATE"):
        monkeypatch.setenv(f"XDG_{name}_HOME", str(tmp_path / name.lower()))
    monkeypatch.setattr(store, "environment", lambda: {})
    monkeypatch.setattr(index, "shipped_key", lambda: None)
    monkeypatch.setattr(SETTINGS, "path", tmp_path / "config" / "navigator" / "navigator.ini")
    import navigator.lib.plugins as plugins_module

    monkeypatch.setattr(plugins_module, "directory", lambda: tmp_path / "plugins")
    monkeypatch.setattr(plugins_module, "installed", lambda cache=None: [])
    (tmp_path / "plugins").mkdir()


def loaded(tmp_path: Path) -> Plugins:
    found = Plugins.discover(folder=tmp_path / "plugins", entry_points=[], store=store.active())
    found.register()
    return found


def gather(running: Plugins) -> dict[str, overview.Row]:
    rows = overview.gather(running, SETTINGS.path, entry_points=[])
    return {row.id: row for row in rows}


# -- what it lists -------------------------------------------------------------------------------------


def test_rows_show_this_run_beside_what_the_next_start_does(tmp_path):
    write_plugin(tmp_path / "plugins", "alpha")
    write_plugin(tmp_path / "plugins", "beta")
    store.install_wheels(plugin_wheel(tmp_path / "w1", "gamma", "1.0"), have={})
    store.install_wheels(plugin_wheel(tmp_path / "w2", "delta", "1.0"), have={})
    running = loaded(tmp_path)
    rows = gather(running)
    assert {row.id: (row.now, row.next, row.kind) for row in rows.values()} == {
        "alpha": ("running", "on", "folder"), "beta": ("running", "on", "folder"),
        "gamma": ("running", "on", "store"), "delta": ("running", "on", "store")}
    assert not any(row.pending for row in rows.values())
    store.set_enabled("alpha", False, SETTINGS.path)
    store.mark_removal("gamma")
    store.install_wheels(plugin_wheel(tmp_path / "w3", "delta", "1.1"), have={})
    store.install_wheels(plugin_wheel(tmp_path / "w4", "epsilon", "1.0"), have={})
    rows = gather(running)
    assert rows["alpha"].pending == "off" and rows["alpha"].removable is False
    assert rows["gamma"].pending == "removed" and rows["gamma"].next == "removed"
    assert rows["delta"].pending == "version" and (rows["delta"].version, rows["delta"].running_version) == ("1.1",
                                                                                                         "1.0")
    assert rows["epsilon"].now == "absent" and rows["epsilon"].pending == "on" and rows["epsilon"].removable
    assert rows["beta"].pending == ""


def test_the_state_column_says_the_change_waiting_else_the_state_now():
    from navigator.widgets.setup.plugins_dialog import state_text

    def row(now, next_, version="1", running_version=""):
        return overview.Row("x", "X", version, now, next_, "store", running_version=running_version)

    assert state_text(row("running", "on")) == "Running"
    assert state_text(row("running", "off")) == "Off after a restart"
    assert state_text(row("off", "off")) == "Off"
    assert state_text(row("absent", "on")) == "On after a restart"
    assert state_text(row("running", "removed")) == "Removed after a restart"
    assert state_text(row("running", "on", "2", "1")) == "2 after a restart"
    assert state_text(row("failed", "failed")) == "Failed"
    assert state_text(row("incompatible", "incompatible")) == "Not for this Navigator"


# -- the box in a running Navigator --------------------------------------------------------------------


def navigator(path: Path, running: Plugins) -> Navigator:
    app = Navigator(path, path, terminal=FakeTerminal(100, 30))
    app.plugins = running
    return app


def box(a):
    from navigator.widgets.setup.plugins_dialog import PluginsDialog

    return a.modal if isinstance(a.modal, PluginsDialog) else None


def test_the_box_lists_the_plugins_and_disable_writes_the_settings_file(tmp_path):
    from navigator.widgets.shell.commands import PluginManager

    write_plugin(tmp_path / "plugins", "alpha")
    app = navigator(tmp_path, loaded(tmp_path))
    seen = {}

    def look(a):
        dialog = box(a)
        seen["rows"] = list(dialog.plugins.items)
        seen["toggle"] = dialog.toggle.text
        seen["restart"] = dialog.restart.disabled
        a.spawn(dialog.toggle_plugin())

    def after(a):
        dialog = box(a)
        seen["after"] = list(dialog.plugins.items)
        seen["toggle_after"] = dialog.toggle.text
        seen["waiting"] = dialog.waiting.text
        seen["restart_after"] = dialog.restart.disabled

    run_app(app, [lambda a: a.spawn(a.run_command(PluginManager)), Until(lambda a: box(a) is not None), look,
                  Until(lambda a: "after a restart" in box(a).plugins.items[0]), after])
    assert "alpha" in seen["rows"][0] and "Running" in seen["rows"][0]
    assert seen["toggle"] == "~D~isable" and seen["restart"] is True
    assert "Off after a restart" in seen["after"][0] and seen["toggle_after"] == "~E~nable"
    assert seen["waiting"] == "Changes take effect when Navigator restarts." and seen["restart_after"] is False
    assert "disabled = alpha" in SETTINGS.path.read_text()
    assert SETTINGS.extras["plugins"]["disabled"] == "alpha"


def test_a_failed_plugins_reason_comes_first_and_why_shows_its_logged_report(tmp_path, monkeypatch):
    from navigator.lib.system import errorlog
    from navigator.widgets.shell.commands import PluginManager

    log = tmp_path / "errors.log"
    monkeypatch.setattr(errorlog, "PATH", log)
    package = write_plugin(tmp_path / "plugins", "broken", "raise ImportError('libfoo.so.3: cannot open shared object file')\n")
    # A description long enough to fill the lines under the list by itself.
    (package / "plugin.toml").write_text((package / "plugin.toml").read_text()
                                         + 'description = "' + "A very useful plugin. " * 12 + '"\n')
    app = navigator(tmp_path, loaded(tmp_path))
    seen = {}

    def look(a):
        dialog = box(a)
        seen["row"] = dialog.plugins.items[0]
        seen["about"] = dialog.about.text
        seen["why"] = dialog.why.disabled
        a.spawn(dialog.why_failed())

    def report(a):
        from navigator.widgets.setup.plugin_report_dialog import PluginReportDialog

        return a.modal if isinstance(a.modal, PluginReportDialog) else None

    def read_report(a):
        dialog = report(a)
        seen["title"], seen["summary"] = dialog.title, dialog.summary.text
        seen["trace"] = "\n".join(dialog.trace.items)
        seen["logged"] = dialog.logged.text
        dialog.close(None)

    run_app(app, [lambda a: a.spawn(a.run_command(PluginManager)), Until(lambda a: box(a) is not None), look,
                  Until(lambda a: report(a) is not None), read_report])
    assert "Failed" in seen["row"]
    assert seen["about"].startswith("Failed: loading: ImportError: libfoo.so.3")  # before the description
    assert seen["why"] is False
    assert seen["title"] == "Why broken failed" and "libfoo.so.3" in seen["summary"]
    assert "Traceback (most recent call last)" in seen["trace"] and "while: plugin broken: loading" in seen["trace"]
    assert str(log) in seen["logged"]


def test_the_last_logged_entry_of_a_plugin_is_found(tmp_path):
    from navigator.lib.system import errorlog

    log = tmp_path / "errors.log"
    log.write_text("=== 1 nav\nargv: nav\nwhile: plugin git: loading\nTraceback: first\n\n"
                   "=== 2 nav\nargv: nav\nwhile: plugin tags: starting\nTraceback: tags\n\n"
                   "=== 3 nav\nargv: nav\nwhile: plugin git: registering\nTraceback: second\n")
    assert errorlog.last_entry("plugin git: ", log).endswith("Traceback: second")
    assert errorlog.last_entry("plugin tags: ", log).startswith("=== 2 nav")
    assert errorlog.last_entry("plugin mines: ", log) == ""
    assert errorlog.last_entry("plugin git: ", tmp_path / "none.log") == ""


def test_remove_asks_twice_and_marks_the_plugin_for_the_next_start(tmp_path):
    from navkit.events import KeyEvent

    from navigator.widgets.shell.commands import PluginManager

    store.install_wheels(plugin_wheel(tmp_path / "w", "gamma"), have={})
    app = navigator(tmp_path, loaded(tmp_path))
    prompts = []

    def remove(a):
        a.spawn(box(a).remove_plugin())

    def question(a):
        return a.modal is not None and box(a) is None

    def answer(key):
        def act(a):
            prompts.append(str(a.modal.prompt))
            a.post_event(KeyEvent("enter"))
        return act

    run_app(app, [lambda a: a.spawn(a.run_command(PluginManager)), Until(lambda a: box(a) is not None), remove,
                  Until(question), answer("y"), Until(lambda a: question(a) and "Also" in str(a.modal.prompt)),
                  answer("y"), Until(lambda a: box(a) is not None and "Removed" in box(a).plugins.items[0])])
    assert prompts == ["Remove gamma?", "Also remove its settings, tables and files?"]
    record = store.find("gamma")
    assert record.removing and record.purge


def test_restart_now_closes_the_box_and_asks_navigator_to_restart(tmp_path, monkeypatch):
    from navigator.widgets.shell.commands import PluginManager

    write_plugin(tmp_path / "plugins", "alpha")
    app = navigator(tmp_path, loaded(tmp_path))
    asked = []

    async def restart():
        asked.append(True)

    def press(a):
        a.restart = restart
        box(a).close(("restart",))

    run_app(app, [lambda a: a.spawn(a.run_command(PluginManager)), Until(lambda a: box(a) is not None), press,
                  Until(lambda a: asked)])
    assert asked == [True]


def test_restart_quits_keeps_the_desktop_in_its_own_slot_and_execs(tmp_path, monkeypatch):
    import navigator.__main__ as main_module
    from navigator.lib.config import desktop_state

    app = navigator(tmp_path, Plugins())
    run_app(app, [lambda a: a.spawn(a.restart()), Until(lambda a: not a.is_running)])
    assert app.restart_requested is True
    assert desktop_state.load(main_module.RESTART_DESKTOP) is not None
    called = []
    monkeypatch.setattr(os, "execve", lambda path, argv, env: called.append((path, argv, env.get("NAVIGATOR_RESTARTED"))))
    main_module.restart_process()
    assert called and called[0][2] == "1"
    # The next one takes it back, once.
    monkeypatch.setenv(main_module.RESTARTED, "1")
    other = navigator(tmp_path, Plugins())
    run_app(other, [Until(lambda a: os.environ.get(main_module.RESTARTED) is None)])
    assert desktop_state.load(main_module.RESTART_DESKTOP) is None


# -- the catalogue -------------------------------------------------------------------------------------


def test_the_catalogue_filters_as_find_is_typed_and_answers_the_newest_usable_release(tmp_path):
    from navigator.widgets.setup.plugin_catalogue_dialog import PluginCatalogueDialog

    def entry(name, description, api=1, category="files", tags=()):
        locks = [{"python": python, "platform": "any", "dependencies": []} for python in ("3.12", "3.13", "3.14")]
        return {"name": name, "description": description, "license": "MIT", "maintainers": ["A"],
                "category": category, "tags": list(tags),
                "versions": [{"version": "1.0", "api": api, "navigator": "",
                              "wheel": {"url": "https://x/a.whl", "sha256": "0" * 64}, "locks": locks},
                             {"version": "2.0", "api": 99, "navigator": "",
                              "wheel": {"url": "https://x/b.whl", "sha256": "0" * 64}, "locks": locks}]}

    found = index.parse({"schema": 1, "plugins": {"git": entry("Git status", "Shows git", category="development",
                                                                   tags=["vcs", "commit"]),
                                                  "zip": entry("Zip tools", "More archives"),
                                                  "tags": entry("Tags", "Dolphin's tags"),
                                                  "old": entry("Old", "For another API", api=99)}})
    found.notes.append("the plugin index is not verified")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(120, 40))
    seen = {}

    def show(a):
        a.spawn(PluginCatalogueDialog(found, {"git": "0.9", "tags": "1.0"}).execute(a))

    def look(a):
        dialog = a.modal
        seen["size"] = (dialog.width, dialog.height)
        seen["rows"] = {e.id: dialog.entries.cells(e) for e in dialog.entries.items}
        seen["status"] = {e.id: dialog.entries.status(e) for e in dialog.entries.items}
        seen["counts"] = dialog.counts.text
        seen["note"] = dialog.note.text
        buttons = {}
        for number, e in enumerate(dialog.shown):
            dialog.entries.cursor = number
            dialog._describe()
            buttons[e.id] = (dialog.pick.text, dialog.pick.disabled, dialog.accept())
        seen["buttons"] = buttons

    async def sort_by_status(a):
        from navigator.widgets.shell.process_list.process_list import SortChosen

        await a.modal.on_sort_chosen(SortChosen("status"))

    def sorted_look(a):
        seen["by_status"] = [e.id for e in a.modal.shown]
        a.modal.find.value = "archives"

    def filtered(a):
        dialog = a.modal
        seen["filtered"] = [e.id for e in dialog.entries.items]
        seen["answer"] = dialog.accept()
        seen["choices"] = list(dialog.category.choices)
        dialog.find.value = ""
        dialog.category.value = "Development"

    def by_category(a):
        seen["by_category"] = [e.id for e in a.modal.entries.items]
        a.modal.category.value = "All"
        a.modal.find.value = "commit"  # a tag

    def by_tag(a):
        dialog = a.modal
        seen["by_tag"] = [e.id for e in dialog.entries.items]
        seen["about"] = dialog.about.text
        dialog.close(None)

    run_app(app, [show, Until(lambda a: a.modal is not None), look,
                  lambda a: a.spawn(sort_by_status(a)), Until(lambda a: a.modal.entries.sort == "status"), sorted_look,
                  Until(lambda a: len(a.modal.entries.items) == 1), filtered,
                  Until(lambda a: [e.id for e in a.modal.entries.items] == ["git"]), by_category,
                  Until(lambda a: a.modal.find.value == "commit" and len(a.modal.entries.items) == 1), by_tag])
    assert seen["size"] == (116, 38)  # as large as the screen allows
    assert seen["rows"]["git"][:6] == [("Update", False), ("git", False), ("Git status", False),
                                       ("Development", False), ("1.0", True), ("0.9", True)]
    assert seen["status"] == {"git": "update", "old": "unavailable", "tags": "installed", "zip": "available"}
    assert seen["counts"] == "4 plugins, 2 installed, 1 update"
    assert seen["note"] == "the plugin index is not verified"
    assert seen["buttons"]["git"] == ("~U~pdate", False, ("install", "git", "1.0"))
    assert seen["buttons"]["tags"] == ("Installed", True, None)
    assert seen["buttons"]["zip"] == ("~I~nstall", False, ("install", "zip", "1.0"))
    assert seen["buttons"]["old"][1:] == (True, None)
    assert seen["by_status"] == ["git", "tags", "zip", "old"]  # update, installed, available, unavailable
    assert seen["filtered"] == ["zip"]
    assert seen["answer"] == ("install", "zip", "1.0")
    # Category: All, and the categories the index's plugins name, in their order.
    assert seen["choices"] == ["All", "Files and drives", "Development"]
    assert seen["by_category"] == ["git"]
    assert seen["by_tag"] == ["git"]  # Find matches the tags too
    assert "Development — Tags: vcs, commit" in seen["about"]


# -- F1's contents -------------------------------------------------------------------------------------


def test_a_plugins_help_is_listed_on_the_contents_page_by_its_name(tmp_path):
    from navigator.lib.help import pages

    docs = tmp_path / "docs" / "en"
    docs.mkdir(parents=True)
    (docs / "README.md").write_text("# Alpha's help\n")
    before = pages.read(pages.CONTENTS, "en").data
    assert b"## Plugins" not in before
    pages.register_root("plugin_alpha", tmp_path / "docs", "Alpha tools")
    pages.register_root("plugin_bare", tmp_path / "nothing", "Bare")
    data = pages.read(pages.CONTENTS, "en").data.decode()
    assert data.endswith("## Plugins\n\n- [Alpha tools](plugin_alpha/README.md)\n")
    assert pages.read("plugin_alpha/README.md", "en").data == b"# Alpha's help\n"


def test_the_box_that_shows_while_a_read_takes_long_can_be_made(tmp_path):
    """Its job is what ``loading.progress_box`` reads (``cancellable``): found by
    a slow index, which the tests' file:// ones never were."""
    import time

    from navigator.widgets.setup.plugins_dialog import PluginsDialog

    # 0.2 s outlasts PROGRESS_DELAY (about 0.11 s), so the box is made.
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(100, 30))
    done = []

    dialog = PluginsDialog([])

    async def slow(a):
        done.append(await dialog._with_progress("Reading", lambda: time.sleep(0.2) or "read"))

    run_app(app, [lambda a: a.spawn(dialog.execute(a)), Until(lambda a: a.modal is dialog),
                  lambda a: a.spawn(slow(a)), Until(lambda a: done, timeout=5), lambda a: dialog.close(None)])
    assert done == ["read"]
