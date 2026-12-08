"""The plugin in Navigator: play the selection, the window's keys, Enter only when asked, mpv quit at exit."""

from __future__ import annotations

from conftest import PACKAGE

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "PlayerWindow"), None)


def _sent(calls):
    return [c["command"] for c in calls() if "command" in c and c["command"][0] != "observe_property"]


def test_play_queue_keys_and_quit_at_exit(fake_mpv, tmp_path):
    from navkit import commands
    from navkit.events import KeyEvent

    from navigator_plugin_player.commands import AddToQueue, PlaySelected

    music = tmp_path / "music"
    music.mkdir()
    for name in ("one.mp3", "two.flac", "three.ogg"):
        (music / name).write_bytes(b"x")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=music)

        def at(name):
            def move(a):
                panel = a.shell.active_manager.active_panel
                panel.cursor = [e.name for e in panel.items].index(name)
            return move

        def run(command):
            return lambda a: a.shell.spawn(commands.run(a, command))

        def queued(n):
            def check(a):
                w = _window(a)
                if w is None:
                    return False
                w.refresh()
                return len(w.queue.items) == n
            return check

        def look(a):
            w = _window(a)
            seen["items"] = list(w.queue.items)
            seen["playing"] = w.playing.text
            seen["position"] = w.position.text

        run_app(app, [Until(lambda a: a.plugins.get("player").state == "started"), LISTED,
                      at("one.mp3"), run(PlaySelected()), Until(queued(1)),
                      at("two.flac"), run(AddToQueue()), Until(queued(2)), look,
                      lambda a: a.post_event(KeyEvent("space")), IDLE,
                      lambda a: a.post_event(KeyEvent("ctrl+right")), IDLE,
                      lambda a: _window(a).close(), IDLE])
    sent = _sent(fake_mpv)
    assert seen["items"] == ["▶ one.mp3", "  two.flac"]
    assert seen["playing"] == "▶ one.mp3" and seen["position"].startswith("0:00 / 3:20")
    assert sent[0] == ["loadfile", str(music / "one.mp3"), "replace"]
    assert ["loadfile", str(music / "two.flac"), "append-play"] in sent
    assert ["cycle", "pause"] in sent and ["playlist-next", "force"] in sent
    assert sent[-1] == ["quit"]  # stop_on_exit


def test_enter_plays_only_when_asked(fake_mpv, tmp_path):
    from navkit.events import KeyEvent

    from navigator_plugin_player import settings

    music = tmp_path / "music"
    music.mkdir()
    (music / "song.mp3").write_bytes(b"x")
    opened: list = []
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=music)

        def at_song(a):
            panel = a.shell.active_manager.active_panel
            panel.cursor = [e.name for e in panel.items].index("song.mp3")
            # What Enter would do without the player: noted, not run.
            a.shell.run_associated = lambda *args, **kwargs: opened.append(args) or _done()

        def turn_on(a):
            settings().enter_plays = True

        run_app(app, [Until(lambda a: a.plugins.get("player").state == "started"), LISTED, at_song,
                      lambda a: a.post_event(KeyEvent("enter")), IDLE,
                      turn_on, lambda a: a.post_event(KeyEvent("enter")),
                      Until(lambda a: any("command" in c and c["command"][0] == "loadfile" for c in fake_mpv()))])
    assert len(opened) == 1
    assert ["loadfile", str(music / "song.mp3"), "replace"] in _sent(fake_mpv)


async def _done():
    return True
