"""Tags read and written, the columns, the order, and the fields a rename uses."""

from __future__ import annotations

from conftest import song, tags_of

from navigator.lib.drives.listing import DirEntry
from navigator.lib.drives.location import Location

from navigator_plugin_music import audio, panel


def test_facts_and_fields(tmp_path):
    path = song(tmp_path / "a.mp3", artist="AC/DC", title="Hells Bells", album="Back in Black", tracknumber="1/10",
                date="1980-07-25", discnumber="1")
    found = audio.read(path)
    assert found.get("artist") == "AC/DC" and found.track == (1, 10) and found.year == "1980"
    assert 0.9 < found.length < 1.2
    assert audio.fields(found) == {"artist": "AC/DC", "album": "Back in Black", "albumartist": "",
                                   "title": "Hells Bells", "track": "01", "disc": "1", "year": "1980", "genre": ""}
    (tmp_path / "x.mp3").write_text("not a song")
    assert audio.read(tmp_path / "x.mp3") == audio.Facts()


def test_writing_changes_and_removes(tmp_path):
    path = song(tmp_path / "a.mp3", artist="Old", title="Keep")
    audio.write(path, {"artist": "New", "genre": "Rock"})
    assert tags_of(path) == {"artist": "New", "title": "Keep", "genre": "Rock"}
    audio.write(path, {"genre": ""})
    assert "genre" not in tags_of(path)
    untagged = song(tmp_path / "b.mp3")
    audio.write(untagged, {"title": "Fresh"})
    assert tags_of(untagged) == {"title": "Fresh"}


def test_columns_and_order(tmp_path):
    song(tmp_path / "b.mp3", artist="Band", album="One", tracknumber="2/9", title="Second")
    song(tmp_path / "a.mp3", artist="Band", album="One", tracknumber="1", title="First")
    (tmp_path / "notes.txt").write_text("x")
    entries = [DirEntry(name, False, 1) for name in ("b.mp3", "a.mp3", "notes.txt")]
    panel.annotate(Location.of(tmp_path), entries)
    by_name = {entry.name: entry for entry in entries}
    assert panel.text("track")(by_name["b.mp3"]) == "2/9" and panel.text("title")(by_name["a.mp3"]) == "First"
    assert panel.text("length")(by_name["a.mp3"]) == "0:01"
    assert panel.album_key(by_name["a.mp3"]) < panel.album_key(by_name["b.mp3"])
    assert panel.album_key(by_name["notes.txt"]) is None
