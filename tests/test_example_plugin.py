"""examples/plugins/protect, loaded the way Navigator loads a plugin from a
plugins/ directory (its project directory holds the package), and used: the
example PLUGINS.md points authors at stays working."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from navkit.events import KeyEvent
from navml.widgets.dialog.control.control import parse_shortcut
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.menu.popup_menu import PopupMenu

from navigator.__main__ import Navigator
from navigator.lib.plugins import Plugins
from navigator.settings import SETTINGS
from tests.conftest import FakeTerminal, Until, run_app

EXAMPLES = Path(__file__).resolve().parent.parent / "examples" / "plugins" / "protect"


@pytest.fixture(autouse=True)
def _settings_file(monkeypatch, tmp_path):
    """Where *Protect this name* saves: the test's own ``navigator.ini``."""
    monkeypatch.setattr(SETTINGS, "path", tmp_path / "navigator.ini")


def loaded(path: Path, width: int = 120) -> tuple[Navigator, object]:
    app = Navigator(path, path, terminal=FakeTerminal(width, 24))
    app.plugins = Plugins.discover(folder=EXAMPLES, entry_points=[])
    app.plugins.register()
    plugin = app.plugins.get("protect")
    assert plugin is not None and plugin.state == "registered", plugin and plugin.error
    return app, plugin


def popup(app):
    return next((child for child in app.root.children if isinstance(child, PopupMenu)), None)


def dialog(app):
    return next((child for child in app.root.children if isinstance(child, Dialog)), None)


def started(a) -> bool:
    return a.plugins.get("protect").state == "started"


def test_a_protected_file_is_not_erased_and_the_reason_is_said(tmp_path):
    (tmp_path / "a.keep").write_text("keep me")
    (tmp_path / "b.txt").write_text("may go")
    app, plugin = loaded(tmp_path)
    toasts = []

    def erase(a):
        a.shell.toast = lambda text, title="", **kw: toasts.append((title, text))
        panel = a.manager.left
        for name in ("a.keep", "b.txt"):
            entry = next(e for e in panel.items if e.name == name)
            a.manager.spawn(a.manager.erase_entries(panel, [entry], quiet=True))

    run_app(app, [Until(started), Until(lambda a: a.manager.left.items), erase,
                  Until(lambda a: not (tmp_path / "b.txt").exists() and toasts)])
    assert (tmp_path / "a.keep").exists()
    assert ("Erase", "Protected: a.keep") in toasts
    assert plugin.state == "stopped"


def test_the_age_column_and_the_menu_item_and_key(tmp_path):
    (tmp_path / "c.txt").write_text("c")
    app, plugin = loaded(tmp_path, 160)
    seen = {}

    def look(a):
        panel = a.manager.left
        panel.view_mode = "detailed"
        seen["columns"] = [key for key, _, _ in panel.detail_columns]
        seen["age"] = panel.column_text("plugin_protect_age", next(e for e in panel.items if e.name == "c.txt"))
        seen["item"] = a.shell.menu.utilities.item_for(plugin.module.ShowProtected)

    run_app(app, [Until(started), Until(lambda a: a.manager.left.items), look,
                  KeyEvent("k", ctrl=True, shift=True), Until(lambda a: dialog(a) is not None),
                  lambda a: seen.update(prompt=dialog(a).prompt), KeyEvent("escape")])
    assert "plugin_protect_age" in seen["columns"] and seen["age"] == "0d"
    assert seen["item"] is not None and seen["item"].key == "Ctrl-Shift-K"
    assert "*.keep" in str(seen["prompt"])
    # Stopped: its column and menu item went with it.
    assert app.shell.menu.utilities.item_for(plugin.module.ShowProtected) is None


def test_protect_this_name_from_the_panels_menu_saves_the_mask(tmp_path):
    from navml.widgets.menu.commands import ShowContextMenu

    (tmp_path / "d.txt").write_text("d")
    app, plugin = loaded(tmp_path)
    seen = []

    def open_menu(a):
        panel = a.manager.left
        panel.cursor = next(i for i, e in enumerate(panel.items) if e.name == "d.txt")
        a.spawn(panel.emit(ShowContextMenu()))

    run_app(app, [Until(started), Until(lambda a: a.manager.left.items), open_menu,
                  Until(lambda a: popup(a) is not None),
                  lambda a: seen.extend(parse_shortcut(e.text)[0] for e in popup(a).box.entries() if hasattr(e, "text")),
                  KeyEvent("n", char="n"), KeyEvent("n", char="n"),
                  Until(lambda a: "d.txt" in SETTINGS.plugin_protect.masks)])
    # A plugin's items are in the menu's Plugins submenu (N), not among the panel's own.
    assert "Plugins" in seen and "Protect this name" not in seen
    text = (tmp_path / "navigator.ini").read_text()
    assert "[plugin_protect]" in text and "masks = *.keep;d.txt" in text


def test_a_copy_is_told_in_a_toast(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "dst").mkdir()
    (tmp_path / "src" / "e.txt").write_text("e")
    app = Navigator(tmp_path / "src", tmp_path / "dst", terminal=FakeTerminal(100, 24))
    app.plugins = Plugins.discover(folder=EXAMPLES, entry_points=[])
    app.plugins.register()
    toasts = []

    def copy(a):
        a.shell.toast = lambda text, title="", **kw: toasts.append(text)
        panel = a.manager.left
        entry = next(e for e in panel.items if e.name == "e.txt")
        a.manager.spawn(a.manager.copy_entries(panel, [entry], tmp_path / "dst", move=False, ask=False))

    run_app(app, [Until(started), Until(lambda a: a.manager.left.items), copy, Until(lambda a: toasts)])
    assert toasts == ["1 file copied"]


def test_f2_over_a_protected_file_is_refused(tmp_path):
    from navigator.lib.config.file_history import open_editor
    from navigator.widgets.editor.edit_window import EditWindow

    path = tmp_path / "f.keep"
    path.write_text("as it was\n")
    app, plugin = loaded(tmp_path)
    results, prompts = [], []

    def editor(a):
        return next((w for w in a.shell.desktop.windows() if isinstance(w, EditWindow)), None)

    async def save(a):
        results.append(await editor(a).save())

    run_app(app, [Until(started), lambda a: a.spawn(open_editor(a.shell.desktop, path)),
                  Until(lambda a: editor(a) is not None and editor(a).editor.path == path),
                  lambda a: a.spawn(save(a)), Until(lambda a: dialog(a) is not None),
                  lambda a: prompts.append(dialog(a).prompt), KeyEvent("enter"), Until(lambda a: results)])
    assert results == [False] and prompts == ["Protected: f.keep"]
    assert path.read_text() == "as it was\n"
