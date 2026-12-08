"""The plugin in Navigator: tagging through the attributes hook, Undo, a guard's refusal, and Find by tag."""

from __future__ import annotations

import os

from conftest import PACKAGE

from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _box(app):
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    modal = app.modal
    return modal if isinstance(modal, EditLineDialog) else None


def _type(text: str):
    def act(app):
        box = _box(app)
        box.line.value = text
    return act


def _on(name: str):
    def act(app):
        panel = app.shell.active_manager.active_panel
        panel.cursor = [entry.name for entry in panel.items].index(name)
    return act


def _run(app, command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def test_tag_a_file_undo_it_and_find_it(files, tmp_path):
    from navigator_plugin_tags.commands import FindByTag, TagFiles

    told = []
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        HOOKS.on("file.attributes", lambda call: told.append(sorted(p.name for p in call.data["sources"])))
        app = plugin_app(PACKAGE, directory=files)

        def look_listing(a):
            panel = a.shell.active_manager.active_panel
            seen["title"] = panel.found.title if panel.found else None
            seen["found"] = sorted(entry.name for entry in panel.items if entry.name != "..")

        run_app(app, [
            Until(lambda a: a.plugins.get("tags").state == "started"), LISTED,
            _on("b.txt"), _run(app, TagFiles), Until(_box), _type("blue, work"), KeyEvent("enter"), IDLE,
            Until(lambda a: _value(files / "b.txt") == b"blue,work"),
            lambda a: seen.update(after_tag=list(told)),
            KeyEvent("ctrl+z"), Until(lambda a: a.modal is not None), KeyEvent("enter"), IDLE,
            Until(lambda a: not _has(files / "b.txt")),
            _run(app, FindByTag), Until(_box), _type("red"), KeyEvent("enter"), IDLE,
            Until(lambda a: a.shell.active_manager.active_panel.found is not None), LISTED, look_listing,
        ])
    assert seen["after_tag"] == [["b.txt"]]
    assert seen["title"] == "Tag: red" and seen["found"] == ["a.txt"]


def test_a_guard_plugin_refuses_and_nothing_is_written(files, tmp_path):
    from navigator_plugin_tags.commands import TagFiles

    with Sandbox(tmp_path / "sandbox"):
        HOOKS.on("file.attributes", lambda call: call.veto("read-only today"), phase="before")
        app = plugin_app(PACKAGE, directory=files)
        run_app(app, [
            Until(lambda a: a.plugins.get("tags").state == "started"), LISTED,
            _on("b.txt"), _run(app, TagFiles), Until(_box), _type("blue"), KeyEvent("enter"), IDLE,
        ])
    assert not _has(files / "b.txt")


def _value(path) -> bytes | None:
    try:
        return os.getxattr(path, "user.xdg.tags")
    except OSError:
        return None


def _has(path) -> bool:
    return _value(path) is not None
