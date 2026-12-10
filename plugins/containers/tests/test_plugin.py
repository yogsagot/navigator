"""The plugin in Navigator: Utilities > Link and Remote shell list Docker, Podman and Android; each opens
Navigator's link manager read through the plugin's ``LinkForm`` (its captions, its live list under its heading)
and sends the panel there, or runs ``docker exec -it`` / ``adb shell`` in a window."""

from __future__ import annotations

import json
import os
import shlex
from pathlib import PurePosixPath

import pytest

from conftest import PACKAGE

from navkit.events import KeyEvent
from navigator.lib.drives import remote_shell
from navigator.lib.drives.location import Location, Site
from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app

from navigator_plugin_containers import adb_closes, engine_closes


def words(command: str) -> list[str]:
    return shlex.split(command)


# -- the shells' commands --------------------------------------------------------------------------


def test_a_container_s_shell_is_docker_exec_in_its_directory(schemes):
    argv = words(remote_shell.command(Location(Site("docker", "www", "Web"), PurePosixPath("/srv/a b"))))
    assert argv == ["docker", "exec", "-it", "-u", "www", "-w", "/srv/a b", "Web", "sh", "-c",
                    'exec "${SHELL:-/bin/sh}" -l']
    argv = words(remote_shell.command(Location(Site("podman", "", "box"), PurePosixPath("."))))
    assert argv[:4] == ["podman", "exec", "-it", "box"]
    assert remote_shell.title(Site("docker", "www", "Web")) == "docker exec -u www Web"


def test_a_device_s_shell_is_adb_shell(schemes, monkeypatch):
    monkeypatch.setattr("navigator_plugin_containers.adb.command", lambda: "adb")
    argv = words(remote_shell.command(Location(Site("adb", "", "192.168.1.5", 5555), PurePosixPath("/sdcard/a b"))))
    assert argv[:5] == ["adb", "-s", "192.168.1.5:5555", "shell", "-t"]
    assert shlex.split(argv[5]) == ["cd", "/sdcard/a b", "2>/dev/null;", "exec", "sh"]
    assert words(remote_shell.command(Location(Site("adb", "", "R5"), PurePosixPath(".")))) == [
        "adb", "-s", "R5", "shell", "-t"]
    assert remote_shell.title(Site("adb", "", "R5")) == "adb shell R5"


def test_the_window_stays_for_the_engine_s_own_failure(schemes):
    # docker exec's own failures: the daemon's (125), nothing to run (126, 127); adb's is 255.
    assert engine_closes(0) and engine_closes(255) and not engine_closes(125) and not engine_closes(127)
    assert adb_closes(1) and not adb_closes(255)
    assert remote_shell.ended_well(255 << 8, "docker") and not remote_shell.ended_well(125 << 8, "docker")
    assert not remote_shell.ended_well(255 << 8, "adb")


# -- the file manager -------------------------------------------------------------------------------


def _manager_with_live(a):
    from navigator.widgets.drives.link_manager import LinkManagerDialog

    return isinstance(a.modal, LinkManagerDialog) and bool(a.modal.live)


def _started(a):
    return a.plugins.get("containers").state == "started"


def _app(tmp_path):
    return plugin_app(PACKAGE, directory=tmp_path)


def test_utilities_lists_the_three_under_link_and_remote_shell(fake_engines, tmp_path):
    from navigator.lib.drives import sessions

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = _app(tmp_path)

        def look(a):
            seen["link"] = [(e.caption, e.shell is not None) for e in sessions.LINK_ENTRIES]

        run_app(app, [Until(_started), look])
    assert seen["link"] == [("~D~ocker container...", True), ("~P~odman container...", True),
                            ("~A~ndroid device (adb)...", True)]
    # Stopped: none of the three is spoken any more.
    assert not {"docker", "podman", "adb"} & set(sessions.SCHEMES)


def test_docker_s_link_lists_what_runs_and_sends_the_panel_there(fake_engines, tmp_path):
    from navigator.lib.drives import profiles
    from navigator.widgets.shell.commands import PluginLink

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = _app(tmp_path)
        profiles.save("kept", "docker", "Box", "", 0, "/etc")

        def look(a):
            seen.update(rows=list(a.modal.links.items), title=a.modal.title, container=a.modal.host.label_text,
                        port=a.modal.port.visible)
            a.modal.links.focus()
            a.modal.links.cursor = 2  # the running Box, under the heading

        def lines(a):
            seen.update(host=a.modal.host.value, chosen=a.modal.chosen, state=a.modal.missing.text)

        def there(a):
            return a.shell.active_manager.active_panel.location.site.scheme == "docker"

        run_app(app, [Until(_started), lambda a: a.spawn(a.run_command(PluginLink("docker"))),
                      Until(_manager_with_live), look, lines, KeyEvent("enter"), Until(there, timeout=10),
                      lambda a: seen.update(where=a.shell.active_manager.active_panel.title_location)])
    assert seen["rows"] == ["kept", "── Running ──", "Box  alpine:3"]
    assert seen["title"] == "Docker container" and seen["container"] == "Cont~a~iner" and not seen["port"]
    # A running one fills the lines as a one-off: New would keep it.
    assert seen["host"] == "Box" and seen["chosen"] is None and seen["state"] == "Not saved — New keeps it"
    # No directory: the container's working directory, the fake's tmp_path.
    assert seen["where"] == f"DOCKER:Box:{tmp_path}"


def test_new_keeps_a_running_container_and_ctrl_r_reads_again(fake_engines, tmp_path):
    from navigator.lib.drives import profiles
    from navigator.widgets.shell.commands import PluginLink

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = _app(tmp_path)

        def choose(a):
            a.modal.links.focus()
            a.modal.links.cursor = 1

        def started(a):
            records = json.loads((fake_engines / "containers.json").read_text())
            records.append({"name": "late", "image": "busybox", "running": True})
            (fake_engines / "containers.json").write_text(json.dumps(records))

        run_app(app, [Until(_started), lambda a: a.spawn(a.run_command(PluginLink("podman"))),
                      Until(_manager_with_live), choose,
                      KeyEvent("insert"), Until(lambda a: a.modal.entries != []),
                      lambda a: seen.update(rows=list(a.modal.links.items), chosen=a.modal.chosen),
                      started, KeyEvent("r", ctrl=True), Until(lambda a: len(a.modal.live) == 2),
                      lambda a: seen.update(after=list(a.modal.links.items),
                                            kept=[(r.name, r.scheme, r.host) for r in profiles.profiles()]),
                      KeyEvent("escape")])
    assert seen["kept"] == [("Box", "podman", "Box")]
    assert seen["rows"] == ["Box", "── Running ──", "Box  alpine:3"] and seen["chosen"] == 0
    assert seen["after"][-1] == "late  busybox"


def test_android_s_link_names_the_device_and_greys_without_adb(fake_engines, tmp_path, monkeypatch):
    from navigator.widgets.shell.commands import PluginLink, PluginShell

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = _app(tmp_path)

        def look(a):
            seen.update(rows=list(a.modal.links.items), serial=a.modal.host.label_text, user=a.modal.user.visible,
                        title=a.modal.title)
            a.modal.host.value = ""
            seen["problem"] = a.modal.problem()

        def without(a):
            monkeypatch.setenv("PATH", "/nonexistent")
            seen.update(docker=a.shell.refusal(PluginLink("docker")), adb=a.shell.refusal(PluginShell("adb")))

        run_app(app, [Until(_started), lambda a: a.spawn(a.run_command(PluginLink("adb"))),
                      Until(_manager_with_live), look, lambda a: a.modal.close(None), IDLE, without])
    assert seen["rows"] == ["── Connected ──", "Pixel 7 R58M123ABC", "LOCKED1 (unauthorized)"]
    assert seen["serial"] == "Se~r~ial" and not seen["user"] and seen["title"] == "Android device (adb)"
    assert seen["problem"] == "Type a device's serial, or choose one below"
    assert seen["docker"] == "Docker needs the docker command"
    assert seen["adb"].startswith("Android devices need the adb command")


def windows(app):
    from navigator.widgets.shell.terminal_window import TerminalWindow

    return [w for w in app.shell.desktop.windows() if isinstance(w, TerminalWindow)]


def text(window) -> str:
    screen = window.view.screen
    surface = screen.surface
    return "\n".join("".join(surface.get(x, y)[0] or " " for x in range(screen.columns)).rstrip()
                     for y in range(screen.lines))


def test_docker_s_shell_opens_from_its_own_manager(tmp_path, monkeypatch):
    """Utilities > Remote shell > Docker container: Docker's manager in its
    shell mode, and Connect runs ``docker exec -it`` in a window."""
    from navigator.widgets.shell.commands import PluginShell

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    script = bin_dir / "docker"
    script.write_text('#!/bin/sh\nif [ "$1" = ps ]; then echo \'{"Names":"web","Image":"nginx"}\'; exit 0; fi\n'
                      'for a in "$@"; do printf "<%s>\\n" "$a"; done\nexec sleep 30\n')
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:{os.environ['PATH']}")
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = _app(tmp_path)

        def choose(a):
            seen.update(title=a.modal.title, rows=list(a.modal.links.items))
            a.modal.links.focus()
            a.modal.links.cursor = 1

        def showing(a):
            found = windows(a)
            return bool(found) and "<web>" in text(found[0])

        run_app(app, [Until(_started), lambda a: a.spawn(a.run_command(PluginShell("docker"))),
                      Until(_manager_with_live), choose, KeyEvent("enter"),
                      Until(showing), lambda a: seen.update(text=text(windows(a)[0]).replace("\n", ""),
                                                            window=windows(a)[0].title)])
    assert seen["title"] == "Remote shell: Docker container"
    assert seen["rows"] == ["── Running ──", "web  nginx"]
    assert "<exec><-it><web><sh><-c>" in seen["text"]
    assert seen["window"] == "docker exec web"
