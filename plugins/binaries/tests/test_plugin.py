"""The plugin loaded by Navigator's own loader: F3 on an executable opens its tree, on anything else the viewer."""

from __future__ import annotations

import shutil

from conftest import PACKAGE, pe_blob

from navkit.events import KeyEvent

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _active(app):
    return app.shell.desktop.active_window


def _f3_on(tmp_path, name: str, data: bytes, *, f3_opens: bool = True) -> dict:
    from navigator.widgets.viewer.file_window import FileWindow
    from navigator.widgets.viewer.struct_window.struct_window import StructWindow

    files = tmp_path / "files"
    files.mkdir()
    (files / name).write_bytes(data)
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)

        def configure(a):
            from navigator_plugin_binaries.settings import settings

            settings().f3_opens = f3_opens

        def opened(a):
            return isinstance(_active(a), (StructWindow, FileWindow))

        def look(a):
            window = _active(a)
            seen["window"] = type(window).__name__
            if isinstance(window, StructWindow):
                seen["list_name"] = window.list_name()
                seen["top"] = [child.key for child in window.tree.root.data.children()]

        run_app(app, [Until(lambda a: a.plugins.get("binaries").state == "started"), configure,
                      KeyEvent("end"), KeyEvent("f3"), IDLE, Until(opened), look])
    return seen


def test_f3_on_a_dll_opens_its_tree(tmp_path):
    seen = _f3_on(tmp_path, "mine.dll", pe_blob())
    assert seen["window"] == "StructWindow"
    assert seen["list_name"].startswith("PE View - ")
    assert seen["top"][:2] == ["File", "Header"] and "Imports" in seen["top"]


def test_f3_on_an_elf_without_an_extension(tmp_path):
    true = shutil.which("true")
    if true is None:
        return
    data = open(true, "rb").read()
    if not data.startswith(b"\x7fELF"):
        return
    seen = _f3_on(tmp_path, "true", data)
    assert seen["window"] == "StructWindow" and "Needed libraries" in seen["top"]


def test_f3_on_text_is_the_viewer(tmp_path):
    assert _f3_on(tmp_path, "notes.txt", b"just words\n")["window"] == "FileWindow"


def test_with_f3_opens_off_f3_shows_the_bytes(tmp_path):
    assert _f3_on(tmp_path, "mine.dll", pe_blob(), f3_opens=False)["window"] == "FileWindow"
