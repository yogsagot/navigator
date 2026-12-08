"""The plugin in Navigator: rename by date taken through Alt+A's box, and the transform box's work."""

from __future__ import annotations

from conftest import PACKAGE, Image, picture

from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def _tag_all(a):
    panel = a.shell.active_manager.active_panel
    panel.marked = frozenset(entry.name for entry in panel.items if entry.name.endswith(".jpg"))


def test_rename_by_date_taken_uses_alt_as_box(tmp_path):
    from navigator.widgets.file_ops.multi_rename_dialog import MultiRenameDialog

    from navigator_plugin_photos.commands import RenameByDateTaken

    files = tmp_path / "files"
    files.mkdir()
    picture(files / "IMG_1.jpg", taken="2026:01:02 03:04:05")
    picture(files / "IMG_2.jpg", taken="2026:01:02 03:04:09")
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)

        def look(a):
            seen["mask"] = a.modal.name_mask.value
            seen["rows"] = sorted(row.new for row in a.modal.rows)

        run_app(app, [Until(lambda a: a.plugins.get("photos").state == "started"), LISTED, _tag_all,
                      _run(RenameByDateTaken), Until(lambda a: isinstance(a.modal, MultiRenameDialog)), look,
                      lambda a: a.modal.close(a.modal.accept()), IDLE,
                      Until(lambda a: (files / "2026-01-02_030409.jpg").exists())])
    assert seen["mask"] == "[Y]-[M]-[D]_[h][m][s]"
    assert seen["rows"] == ["2026-01-02_030405.jpg", "2026-01-02_030409.jpg"]


def test_transform_through_the_box_asks_file_write(tmp_path):
    from navigator_plugin_photos.commands import TransformPictures
    from navigator_plugin_photos.transform_dialog import TransformDialog

    files = tmp_path / "files"
    files.mkdir()
    picture(files / "a.jpg", size=(400, 200), gps=True)
    asked, told = [], []
    with Sandbox(tmp_path / "sandbox"):
        HOOKS.on("file.write", lambda call: asked.append(call.data["path"]), phase="before")
        HOOKS.on("file.write", lambda call: told.append((call.data["path"], call.data["origin"])))
        app = plugin_app(PACKAGE, directory=files)

        def choose(a):
            box = a.modal
            box.operations.value = 2 | 4  # smaller, stripped
            box.longest.value = "100"

        run_app(app, [Until(lambda a: a.plugins.get("photos").state == "started"), LISTED, _tag_all,
                      _run(TransformPictures), Until(lambda a: isinstance(a.modal, TransformDialog)), choose,
                      KeyEvent("enter"), IDLE, Until(lambda a: told)])
    with Image.open(files / "a.jpg") as image:
        assert image.size == (100, 50) and not image.getexif()
    assert asked == [files / "a.jpg"] and told == [(files / "a.jpg", "plugin_photos")]
