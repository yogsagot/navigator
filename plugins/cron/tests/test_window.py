"""The window in Navigator: every source listed, and the user's crontab edited and installed when saved."""

from __future__ import annotations

from conftest import PACKAGE

from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "CronWindow"), None)


def test_the_window_lists_crontabs_and_timers(tools, tmp_path):
    from navigator_plugin_cron import sources
    from navigator_plugin_cron.commands import ShowCron

    rows = sources.gather()
    assert {row.source for row in rows} == {"crontab", str(tools[1] / "crontab"), str(tools[1] / "cron.d" / "certbot"),
                                           "backup.timer"}
    timer = next(row for row in rows if row.is_timer)
    assert timer.command == "backup.service" and timer.next == 1893456000.0 and timer.user == "root"
    assert rows[-1].schedule == "@reboot"  # what never runs again on a schedule: last
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(120, 30), directory=tmp_path)
        run_app(app, [Until(lambda a: a.plugins.get("cron").state == "started"),
                      lambda a: a.shell.spawn(a.run_command(ShowCron)),
                      Until(lambda a: _window(a) is not None and _window(a).jobs.items, timeout=5),
                      lambda a: seen.update(status=_window(a).status.text, n=len(_window(a).jobs.items),
                                            first=_window(a).jobs.cells(_window(a).jobs.items[0]))])
    assert seen["n"] == 5 and seen["status"] == "4 cron jobs, 1 timer"
    assert seen["first"][1][0] == "*/15 * * * *"


def test_the_users_crontab_is_installed_when_saved_and_refused_when_bad(tools, tmp_path):
    from navigator_plugin_cron.commands import ShowCron
    from navigator_plugin_cron.cron_window.cron_window import crontab_file

    table, _etc = tools
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(120, 30), directory=tmp_path)

        def editing(a):
            return type(a.shell.desktop.active_window).__name__ == "EditWindow"

        def save(text):
            def act(a):
                crontab_file().write_text(text)
                HOOKS.fire("file.saved", path=crontab_file())
            return act

        run_app(app, [Until(lambda a: a.plugins.get("cron").state == "started"),
                      lambda a: a.shell.spawn(a.run_command(ShowCron)),
                      Until(lambda a: _window(a) is not None and _window(a).jobs.items, timeout=5),
                      KeyEvent("f4"), Until(editing, timeout=5),
                      lambda a: seen.update(file=crontab_file().read_text()),
                      save("0 4 * * * /bin/nightly\n"), IDLE,
                      Until(lambda a: table.read_text() == "0 4 * * * /bin/nightly\n", timeout=5),
                      save("oops\n"), Until(lambda a: a.modal is not None, timeout=5),
                      lambda a: seen.update(refusal=a.modal.prompt), KeyEvent("enter")])
    assert "*/15 * * * * echo quarter hour" in seen["file"]
    assert "bad minute" in seen["refusal"]
    assert table.read_text() == "0 4 * * * /bin/nightly\n"
