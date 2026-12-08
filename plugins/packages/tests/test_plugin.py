"""The plugin in Navigator: the Package column filled once the database is read, and *Package of this file*."""

from __future__ import annotations

from conftest import PACKAGE

from navkit.events import KeyEvent

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def test_the_package_column_and_package_of_this_file(dpkg, tmp_path):
    from navigator_plugin_packages.commands import PackageOfFile

    root, _db = dpkg
    usr_bin = root / "usr" / "bin"
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(120, 30), directory=usr_bin)

        def show_column(a):
            active = a.shell.active_manager.active_panel
            active.shown_columns = active.shown_columns | {"plugin_packages_package"}

        def column(a):
            active = a.shell.active_manager.active_panel
            return {e.name: active.column_text("plugin_packages_package", e) for e in active.items if e.name != ".."}

        def on_ls(a):
            active = a.shell.active_manager.active_panel
            active.cursor = [e.name for e in active.items].index("ls")

        run_app(app, [Until(lambda a: a.plugins.get("packages").state == "started"), LISTED, show_column, LISTED,
                      Until(lambda a: column(a).get("ls") == "coreutils", timeout=10),
                      lambda a: seen.update(column=column(a)), on_ls, _run(PackageOfFile),
                      Until(lambda a: a.modal is not None), lambda a: seen.update(prompt=a.modal.prompt),
                      KeyEvent("enter"), IDLE, Until(lambda a: a.shell.active_manager.active_panel.found is not None),
                      LISTED, lambda a: seen.update(listing=sorted(
                          e.name for e in a.shell.active_manager.active_panel.items if e.name != "..")),
                      ])
    assert seen["column"] == {"ls": "coreutils", "tool": "wrapper", "tool.real": "tool"}
    assert "ls belongs to coreutils 9.4-3" in seen["prompt"]
    assert seen["listing"] == ["copyright", "ls"]
