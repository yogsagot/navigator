"""The plugin in Navigator: letters painted for a Mercurial working copy, and new ones after a rescan."""

from __future__ import annotations

from conftest import PACKAGE

from navigator.testing import LISTED, Sandbox, Until, plugin_app, run_app


def _marks(app):
    from navigator.lib.appearance import panel_extras

    panel = app.shell.active_manager.active_panel
    shown = {}
    for decoration in panel_extras.active(panel):
        for entry in panel.items:
            found = panel_extras.mark_of(decoration, panel, entry)
            if found:
                shown[entry.name] = found
    return shown


def test_a_working_copys_letters_are_painted_and_follow_a_rescan(tools, tmp_path):
    prints, _calls = tools
    repo = tmp_path / "repo"
    (repo / ".hg").mkdir(parents=True)
    (repo / "src").mkdir()
    (repo / "src" / "a.c").write_text("x")
    (repo / "notes.txt").write_text("x")
    prints("hg", b"M src/a.c\0? notes.txt\0")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=repo)

        def rescan(a):
            prints("hg", b"A notes.txt\0")
            a.shell.active_manager.active_panel.reload()

        run_app(app, [Until(lambda a: a.plugins.get("vcs").state == "started"), LISTED,
                      Until(lambda a: _marks(a), timeout=5), lambda a: seen.update(first=_marks(a)),
                      rescan, LISTED, Until(lambda a: _marks(a) == {"notes.txt": ("A", "added")}, timeout=5),
                      lambda a: seen.update(second=_marks(a))])
    assert seen["first"] == {"src": ("M", "modified"), "notes.txt": ("?", "untracked")}
    assert seen["second"] == {"notes.txt": ("A", "added")}


def test_outside_a_working_copy_nothing_is_run(tools, tmp_path):
    _prints, calls = tools
    plain = tmp_path / "plain"
    plain.mkdir()
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=plain)
        run_app(app, [Until(lambda a: a.plugins.get("vcs").state == "started"), LISTED])
    assert calls() == []
