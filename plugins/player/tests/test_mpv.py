"""The mpv client against the fake: started once, commands answered, observed properties kept."""

from __future__ import annotations

import time

import pytest

from navigator_plugin_player import mpv


def wait(condition, timeout=5.0):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if condition():
            return True
        time.sleep(0.02)
    return False


def test_start_command_observe_and_quit(fake_mpv, tmp_path):
    path = mpv.socket_path()
    mpv.start(path, "--no-video")
    mpv.start(path)  # already listening: not started again
    assert [c["argv"] for c in fake_mpv() if "argv" in c] == [
        ["--idle=yes", "--no-terminal", "--force-window=no", f"--input-ipc-server={path}", "--no-video"]]
    changed = []
    client = mpv.Client(path, changed.append)
    try:
        client.command("loadfile", str(tmp_path / "a.mp3"), "replace")
        client.command("loadfile", str(tmp_path / "b.mp3"), "append-play")
        assert wait(lambda: len(client.state.get("playlist") or []) == 2)
        assert client.state["media-title"] == "a.mp3" and client.state["playlist"][0]["current"]
        with pytest.raises(mpv.MpvError):
            client.command("no-such-command")
        client.command("playlist-next", "force")
        assert wait(lambda: client.state.get("media-title") == "b.mp3")
        assert "playlist" in changed
        client.command("quit")
    finally:
        client.close()
    assert wait(lambda: not path.exists())


def test_time_text():
    assert mpv.time_text(None) == "--:--"
    assert mpv.time_text(65.4) == "1:05"
    assert mpv.time_text(3725) == "1:02:05"
    assert mpv.time_text(-0.18) == "0:00"
