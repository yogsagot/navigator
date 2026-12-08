"""The plugin in Navigator: rename by tags through Alt+A's box, edit tags with the hook asked, and Undo."""

from __future__ import annotations

from conftest import PACKAGE, song, tags_of

from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app

# The plugin's dialogs are named by class name: imported before the plugin registers, their markup half
# would not be joined to them.


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def _tag_songs(a):
    active = a.shell.active_manager.active_panel
    active.marked = frozenset(e.name for e in active.items if e.name.endswith(".mp3"))


def test_rename_by_tags(tmp_path):
    from navigator_plugin_music.commands import RenameByTags

    files = tmp_path / "files"
    files.mkdir()
    song(files / "track1.mp3", tracknumber="1", title="Intro/Outro")
    song(files / "track2.mp3", tracknumber="2", title="Second")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)

        def look(a):
            seen["mask"] = a.modal.name_mask.value
            seen["rows"] = sorted(row.new for row in a.modal.rows)

        run_app(app, [Until(lambda a: a.plugins.get("music").state == "started"), LISTED, _tag_songs,
                      _run(RenameByTags), Until(lambda a: type(a.modal).__name__ == "MultiRenameDialog"), look,
                      lambda a: a.modal.close(a.modal.accept()), IDLE,
                      Until(lambda a: (files / "02 - Second.mp3").exists())])
    assert seen["mask"] == "[F:track] - [F:title]"
    assert seen["rows"] == ["01 - Intro_Outro.mp3", "02 - Second.mp3"]


def test_edit_tags_asks_writes_and_undoes(tmp_path):
    from navigator_plugin_music.commands import EditTags

    files = tmp_path / "files"
    files.mkdir()
    a = song(files / "a.mp3", artist="Same", album="Old", title="A")
    b = song(files / "b.mp3", artist="Same", album="Old", title="B")
    asked = []
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        HOOKS.on("file.write", lambda call: asked.append(call.data["path"]), phase="before")
        app = plugin_app(PACKAGE, directory=files)

        def fill(a_):
            box = a_.modal
            seen["artist"], seen["title"] = box.artist.value, box.title_field.value
            box.album.value = "New"

        run_app(app, [Until(lambda a_: a_.plugins.get("music").state == "started"), LISTED, _tag_songs,
                      _run(EditTags), Until(lambda a_: type(a_.modal).__name__ == "TagsDialog"), fill,
                      KeyEvent("enter"), IDLE, Until(lambda a_: tags_of(a)["album"] == "New" and tags_of(b)["album"] == "New"),
                      IDLE, lambda a_: seen.update(after=(tags_of(a), tags_of(b))),
                      KeyEvent("ctrl+z"), Until(lambda a_: a_.modal is not None), KeyEvent("enter"), IDLE,
                      Until(lambda a_: tags_of(a)["album"] == "Old")])
    assert seen["artist"] == "Same" and seen["title"] == ""  # shared, and differing
    assert seen["after"][0] == {"artist": "Same", "album": "New", "title": "A"}
    assert sorted(asked[:2]) == [a, b] and sorted(asked[2:]) == [a, b]  # the edit, then Undo's writes back
    assert tags_of(b)["album"] == "Old"
