"""What the file manager window offers a plugin that does a file operation of its own:
``Manager.apply_attributes`` (Alt+E's work without its box) and ``Manager.show_listing``
(a *Find:* listing of the plugin's entries)."""

from __future__ import annotations

import stat
from pathlib import Path

from navkit.hooks import HOOKS

from navigator.__main__ import Navigator
from navigator.lib.drives.listing import entry_at
from navigator.lib.file_ops.fileattr import AttrRequest
from tests.conftest import IDLE, FakeTerminal, Until, run_app


def _files(tmp_path: Path) -> tuple[Path, Path]:
    here = tmp_path / "here"
    (here / "sub").mkdir(parents=True)
    a, b = here / "a.txt", here / "sub" / "b.txt"
    a.write_text("a")
    b.write_text("b")
    a.chmod(0o600)
    b.chmod(0o600)
    return a, b


def test_apply_attributes_asks_the_hook_changes_and_tells(tmp_path):
    a, b = _files(tmp_path)
    told: list = []
    HOOKS.on("file.attributes", lambda call: told.append(("before", list(call.data["sources"]))), phase="before")
    HOOKS.on("file.attributes", lambda call: told.append(("after", list(call.data["done"]))), phase="after")
    app = Navigator(a.parent, a.parent, terminal=FakeTerminal(80, 24))
    result: list = []

    def apply(app):
        request = AttrRequest([a, b], set_bits=stat.S_IRGRP)
        app.manager.spawn(_collect(app.manager.apply_attributes(request, title="Tags"), result))

    run_app(app, [apply, IDLE, Until(lambda a_: result)])
    assert result[0] == [a, b]
    assert stat.S_IMODE(a.stat().st_mode) == 0o640 and stat.S_IMODE(b.stat().st_mode) == 0o640
    assert told == [("before", [a, b]), ("after", [a, b])]


def test_a_vetoed_apply_attributes_changes_nothing(tmp_path):
    a, _b = _files(tmp_path)

    def refuse(call):
        call.veto("not today")

    HOOKS.on("file.attributes", refuse, phase="before")
    app = Navigator(a.parent, a.parent, terminal=FakeTerminal(80, 24))
    result: list = []

    def apply(app):
        app.manager.spawn(_collect(app.manager.apply_attributes(AttrRequest([a], set_bits=stat.S_IRGRP)), result))

    run_app(app, [apply, IDLE, Until(lambda a_: result)])
    assert result == [[]]
    assert stat.S_IMODE(a.stat().st_mode) == 0o600


def test_show_listing_puts_a_plugins_entries_in_a_find_listing_and_back(tmp_path):
    a, b = _files(tmp_path)
    seen: dict = {}

    def show(app):
        panel = app.manager.active_panel
        seen["was"] = panel.selected.name if panel.selected else None
        app.manager.show_listing(panel, "Tag: red", [entry_at(a, a.parent), entry_at(b, b.parent)])

    def look(app):
        panel = app.manager.active_panel
        seen["found"] = panel.found.title if panel.found else None
        seen["names"] = [entry.name for entry in panel.items]

    app = Navigator(a.parent, a.parent, terminal=FakeTerminal(80, 24))
    run_app(app, [show, IDLE, look])
    assert seen["found"] == "Tag: red"
    assert {"a.txt", "b.txt"} <= set(seen["names"])


async def _collect(work, into: list) -> None:
    into.append(await work)
