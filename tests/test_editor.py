"""F4: the editor -- the model in ``navigator/lib/editor/`` and the window around it."""

from __future__ import annotations

import os
import random

import pytest

from conftest import IDLE, FakeTerminal, Until, run_app, settle
from navkit.events import KeyEvent, MouseClickEvent, PasteEvent
from navkit.screen import ScreenBuffer

from navigator.__main__ import Navigator
from navigator.lib.editor import columns
from navigator.lib.editor.buffer import EditBuffer
from navigator.lib.editor.document import Document, Pos
from navigator.lib.editor.save import write_file
from navigator.settings import SETTINGS


# -- the document ------------------------------------------------------------------


@pytest.mark.parametrize("data", [
    b"",
    b"one",
    b"one\n",
    b"one\r\ntwo\nthree\rfour",
    b"\n\n\r\n",
    b"tab\there\n  trailing   \n",
    b"caf\xc3\xa9 \xff\xfe broken \xe2\x82 utf-8\n",
])
def test_a_document_round_trips_byte_for_byte(data):
    assert Document.from_bytes(data).encode() == data


def test_random_bytes_round_trip():
    rng = random.Random(4)
    for _ in range(200):
        data = bytes(rng.choice(b"ab \t\r\n\x00\x80\xc3\xa9\xff") for _ in range(rng.randint(0, 60)))
        assert Document.from_bytes(data).encode() == data


def test_new_lines_take_the_ending_the_file_uses_most():
    assert Document.from_bytes(b"a\r\nb\r\nc\n").newline == "\r\n"
    assert Document.from_bytes(b"no break").newline == "\n"


def test_insert_and_delete_keep_each_lines_ending():
    document = Document.from_bytes(b"ab\r\ncd\n")
    end = document.insert(Pos(0, 1), "X\nY")
    assert end == Pos(1, 1)
    assert document.encode() == b"aX\nYb\r\ncd\n"
    removed = document.delete(Pos(0, 1), Pos(1, 1))
    assert removed == "X\nY"
    assert document.encode() == b"ab\r\ncd\n"


def test_a_directory_is_refused(tmp_path):
    with pytest.raises(OSError):
        Document.load(tmp_path)


# -- columns -------------------------------------------------------------------------


def test_a_tab_runs_to_the_next_stop_and_its_columns_are_the_tab():
    line = "a\tb"
    assert columns.width(line) == 9
    assert columns.column_of(line, 2) == 8
    assert columns.index_at(line, 4) == (1, 0)
    assert columns.index_at(line, 8) == (2, 0)
    assert columns.index_at(line, 12) == (3, 3)


def test_a_wide_character_takes_two_columns():
    line = "日本"
    assert columns.width(line) == 4
    assert columns.index_at(line, 1) == (0, 0)
    assert columns.cells(line) == [("日", 0), ("", 0), ("本", 1), ("", 1)]


def test_a_byte_that_was_not_utf8_is_its_cp437_glyph():
    line = Document.from_bytes(b"\xff\x01").lines[0]
    assert [c for c, _ in columns.cells(line)] == [" ", "☺"]


# -- undo --------------------------------------------------------------------------


def test_typing_merges_into_one_undo_and_the_save_point_clears_modified():
    buffer = EditBuffer(Document.from_bytes(b"x"))
    assert not buffer.modified
    for index, char in enumerate("abc"):
        buffer.begin((0, index), "type")
        buffer.insert(Pos(0, index), char)
        buffer.end()
    assert buffer.document.encode() == b"abcx" and buffer.modified
    assert buffer.undo() == (0, 0)
    assert buffer.document.encode() == b"x" and not buffer.modified


def test_undoing_past_the_save_point_and_editing_leaves_it_modified():
    buffer = EditBuffer(Document.from_bytes(b""))
    buffer.begin((0, 0))
    buffer.insert(Pos(0, 0), "a")
    buffer.end()
    buffer.mark_saved()
    buffer.undo()
    assert buffer.modified
    buffer.begin((0, 0))
    buffer.insert(Pos(0, 0), "b")
    buffer.end()
    assert buffer.modified


def test_a_multi_line_delete_undoes_to_the_same_bytes():
    data = b"one\r\ntwo\nthree"
    buffer = EditBuffer(Document.from_bytes(data))
    buffer.begin((0, 0))
    buffer.delete(Pos(0, 1), Pos(2, 2))
    buffer.end()
    buffer.undo()
    assert buffer.document.encode() == data


def test_redo_puts_back_what_undo_took_and_reaches_the_save_point_again():
    buffer = EditBuffer(Document.from_bytes(b"one\ntwo"))
    buffer.begin((0, 0))
    buffer.delete(Pos(0, 1), Pos(1, 1))
    buffer.insert(Pos(0, 1), "X\nY")
    buffer.end()
    buffer.mark_saved()
    edited = buffer.document.encode()
    buffer.undo()
    assert buffer.document.encode() == b"one\ntwo" and buffer.modified
    assert buffer.can_redo
    assert buffer.redo() == Pos(1, 1)
    assert buffer.document.encode() == edited and not buffer.modified
    assert not buffer.can_redo and buffer.redo() is None


def test_a_new_edit_after_undo_drops_what_redo_held():
    buffer = EditBuffer(Document.from_bytes(b""))
    buffer.begin((0, 0))
    buffer.insert(Pos(0, 0), "a")
    buffer.end()
    buffer.undo()
    buffer.begin((0, 0))
    buffer.insert(Pos(0, 0), "b")
    buffer.end()
    assert not buffer.can_redo
    assert buffer.document.encode() == b"b"


# -- saving ------------------------------------------------------------------------


def test_saving_keeps_the_mode_and_writes_through_a_symlink(tmp_path):
    target = tmp_path / "real.txt"
    target.write_bytes(b"old")
    target.chmod(0o640)
    link = tmp_path / "link.txt"
    link.symlink_to(target)
    write_file(link, b"new")
    assert link.is_symlink()
    assert target.read_bytes() == b"new"
    assert target.stat().st_mode & 0o777 == 0o640


def test_a_hard_linked_file_is_written_in_place(tmp_path):
    first = tmp_path / "a"
    first.write_bytes(b"old")
    second = tmp_path / "b"
    os.link(first, second)
    write_file(first, b"new")
    assert second.read_bytes() == b"new"


def test_a_backup_is_the_old_file_under_name_bak(tmp_path):
    target = tmp_path / "foo.c"
    target.write_bytes(b"old")
    target.chmod(0o640)
    (tmp_path / "foo.c.bak").write_bytes(b"older")
    write_file(target, b"new", backup=True)
    assert target.read_bytes() == b"new"
    backup = tmp_path / "foo.c.bak"
    assert backup.read_bytes() == b"old" and backup.stat().st_mode & 0o777 == 0o640
    assert not (tmp_path / "foo.bak").exists()


def test_without_backup_or_an_old_file_none_is_made(tmp_path):
    target = tmp_path / "a.txt"
    target.write_bytes(b"old")
    write_file(target, b"new")
    write_file(tmp_path / "b.txt", b"new", backup=True)
    assert sorted(p.name for p in tmp_path.iterdir()) == ["a.txt", "b.txt"]


def test_a_stopped_write_leaves_the_old_backup(tmp_path):
    from navigator.lib.system.job import Stopped

    class Job:
        stopped = True
        cancellable = True

    target = tmp_path / "a.txt"
    target.write_bytes(b"old")
    (tmp_path / "a.txt.bak").write_bytes(b"older")
    with pytest.raises(Stopped):
        write_file(target, [b"new"], Job(), backup=True)
    assert (tmp_path / "a.txt.bak").read_bytes() == b"older"
    assert target.read_bytes() == b"old"


def test_a_file_written_in_place_is_backed_up_by_a_copy(tmp_path):
    first = tmp_path / "a"
    first.write_bytes(b"old")
    os.link(first, tmp_path / "b")
    write_file(first, b"new", backup=True)
    assert (tmp_path / "b").read_bytes() == b"new"
    assert (tmp_path / "a.bak").read_bytes() == b"old"


def test_a_backup_that_cannot_be_made_does_not_stop_the_save(tmp_path):
    target = tmp_path / "a.txt"
    target.write_bytes(b"old")
    (tmp_path / "a.txt.bak").mkdir()
    write_file(target, b"new", backup=True)
    assert target.read_bytes() == b"new"


# -- the window ----------------------------------------------------------------------


@pytest.fixture
def quiet_console(monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)


@pytest.fixture
def files(tmp_path, quiet_console):
    (tmp_path / "dir").mkdir()
    (tmp_path / "text.txt").write_bytes(b"first line\r\nsecond\tline\r\n")
    return tmp_path


def navigator(path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(80, 24))


def screen(app) -> ScreenBuffer:
    buffer = ScreenBuffer(80, 24)
    app.shell.layout(80, 24)
    settle()
    app.shell.render_tree(buffer)
    return buffer


def row_of(buffer: ScreenBuffer, y: int) -> str:
    return "".join(buffer.get(x, y)[0] or " " for x in range(buffer.width))


def editor_window(app):
    from navigator.widgets.editor.edit_window import EditWindow

    window = app.shell.desktop.active_window
    return window if isinstance(window, EditWindow) else None


def settled(app) -> bool:
    """What a file dialog's OK led to has happened: a box asks or says
    something, or the command is over -- a file read or written on a thread,
    so never a fixed number of steps after Enter."""
    from navml.widgets.dialog.file_dialog import FileDialog
    from navigator.widgets.file_ops.write_win import WriteWin

    modal = app.modal
    if modal is not None:
        return not isinstance(modal, (FileDialog, WriteWin))
    return not app._tasks


SETTLED = Until(settled)


def typed(text: str) -> list[KeyEvent]:
    return [KeyEvent(c, c) for c in text]


def test_f4_opens_the_file_under_the_cursor_zoomed(files):
    app = navigator(files)
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  lambda a: seen.update(buffer=screen(a))])
    window = editor_window(app)
    assert window is not None and window.zoomed
    assert window.title == f"Edit - {files / 'text.txt'}"
    assert window.editor.focused
    buffer = seen["buffer"]
    assert "first line" in row_of(buffer, 2)
    assert "second  line" in row_of(buffer, 3)
    assert "═══1:1 [102]" in row_of(buffer, 21) or "===1:1 [102]" in row_of(buffer, 21)


def test_alt_slash_is_the_editor_s_not_the_command_line_s(files):
    # The editor's Alt+/ (*CapWord*) is nearer the focus than the global Timer line.
    app, window, _ = edit_named(files, "text.txt", KeyEvent("/", "/", alt=True), lambda a: None)
    assert window is not None
    assert app.shell.command_line.timer is False
    assert window.editor.document.lines[0].startswith("First")  # CapWord ran


def test_f4_on_a_directory_opens_its_attributes_alone(files):
    """``isSelDir``: ``cmEditFile`` is ``CM_SetAttributes(..., Single = On, ...)``."""
    from navigator.widgets.file_ops.attr_dialog import AttrDialog

    seen = []
    app = navigator(files)
    # Tag text.txt, then F4 on dir: the box is dir's, whatever is tagged.
    run_app(app, [KeyEvent("end"), KeyEvent("insert"), KeyEvent("home"), KeyEvent("down"),
                  KeyEvent("f4"), Until(lambda a: isinstance(a.modal, AttrDialog)),
                  lambda a: seen.append([e.name for e in a.modal._entries]), KeyEvent("escape"), IDLE])
    assert editor_window(app) is None
    assert seen == [["dir"]]


def test_f4_on_dot_dot_opens_nothing(files):
    sub = files / "dir"
    app = navigator(sub)
    run_app(app, [KeyEvent("home"), KeyEvent("f4"), IDLE])
    assert editor_window(app) is None and app.modal is None


def test_f4_on_a_file_gone_since_the_listing_opens_an_empty_text_saving_makes(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), lambda a: (files / "text.txt").unlink(), KeyEvent("f4"),
                  Until(lambda a: editor_window(a) is not None),
                  *typed("new"), KeyEvent("f2"), Until(lambda a: (files / "text.txt").exists())])
    assert (files / "text.txt").read_bytes().startswith(b"new")


def test_typing_edits_and_f2_writes_the_bytes_back(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("end"), *typed("!"), KeyEvent("down"), KeyEvent("end"), KeyEvent("enter"),
                  *typed("x"), lambda a: None, KeyEvent("f2"), IDLE])
    assert (files / "text.txt").read_bytes() == b"first line!\r\nsecond\tline\r\nx\r\n"
    assert not editor_window(app).editor.modified


def test_f2_asks_confirm_file_save_and_yes_writes(files):
    from navigator.settings import SETTINGS

    SETTINGS.confirmations.save = True
    app = navigator(files)
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  *typed("!"), lambda a: None, KeyEvent("f2"), lambda a: None,
                  lambda a: seen.update(title=a.modal.title if a.modal else None,
                                        prompt=a.modal.prompt if a.modal else "",
                                        data=(files / "text.txt").read_bytes()),
                  KeyEvent("y", alt=True), IDLE])
    assert seen["title"] == "Confirm file save" and "text.txt" in seen["prompt"]
    assert seen["data"] == b"first line\r\nsecond\tline\r\n"
    assert (files / "text.txt").read_bytes() == b"!first line\r\nsecond\tline\r\n"
    assert not editor_window(app).editor.modified


def test_no_to_confirm_file_save_leaves_the_file_and_the_text_changed(files):
    from navigator.settings import SETTINGS

    SETTINGS.confirmations.save = True
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  *typed("!"), lambda a: None, KeyEvent("s", ctrl=True), lambda a: None,
                  KeyEvent("n", alt=True), IDLE])
    assert (files / "text.txt").read_bytes() == b"first line\r\nsecond\tline\r\n"
    assert editor_window(app).editor.modified


def test_a_changed_text_marks_the_title_in_yellow_until_saved(files):
    from navkit.stylesheet import COLOR_NAMES

    app = navigator(files)
    seen = []

    def look(a):
        window = editor_window(a)
        seen.append((window.title, "modified" in window.classes, window.part_style("title").fg))

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, look,
                  *typed("!"), lambda a: None, look, KeyEvent("f2"), IDLE, look])
    name = f"Edit - {files / 'text.txt'}"
    yellow = COLOR_NAMES["yellow"]
    assert seen[0][:2] == (name, False) and seen[0][2] != yellow
    assert seen[1][0] in (f"☼ {name}", f"* {name}") and seen[1][1:] == (True, yellow)
    assert seen[2] == (name, False, seen[0][2])


def test_ctrl_s_saves_by_default(files):
    # A departure: Ctrl+S was WordStar's cursor left (keybindings_wordstar.ini).
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("end"), *typed("!"), lambda a: None, KeyEvent("s", ctrl=True), IDLE])
    assert (files / "text.txt").read_bytes() == b"first line!\r\nsecond\tline\r\n"
    assert not editor_window(app).editor.modified


@pytest.mark.usefixtures("wordstar")
def test_with_the_wordstar_keys_ctrl_s_moves_left(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("end"), KeyEvent("s", ctrl=True), *typed("!"), lambda a: None])
    editor = editor_window(app).editor
    assert editor.document.encode() == b"first lin!e\r\nsecond\tline\r\n"


def test_the_info_line_marks_a_changed_text(files):
    app = navigator(files)
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("z"),
                  lambda a: seen.update(info=editor_window(a).editor.info_text)])
    assert seen["info"].startswith("☼══1:2") or seen["info"].startswith("*==1:2")


def test_escape_on_a_changed_text_asks_and_cancel_keeps_it_open(files):
    from navml.widgets.dialog.dialog import Dialog

    app = navigator(files)
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("z"),
                  KeyEvent("escape"), lambda a: None,
                  lambda a: seen.update(asked=isinstance(a.modal, Dialog),
                                        prompt=a.modal.prompt if a.modal else ""),
                  KeyEvent("escape"), lambda a: None])
    assert seen["asked"] and "was modified. Save?" in seen["prompt"]
    assert editor_window(app) is not None


def test_no_closes_without_saving(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("z"),
                  KeyEvent("escape"), lambda a: None, KeyEvent("n", alt=True), lambda a: None])
    assert editor_window(app) is None
    assert (files / "text.txt").read_bytes() == b"first line\r\nsecond\tline\r\n"


def test_yes_saves_and_closes(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("z"),
                  KeyEvent("escape"), lambda a: None, KeyEvent("y", alt=True), IDLE])
    assert editor_window(app) is None
    assert (files / "text.txt").read_bytes() == b"zfirst line\r\nsecond\tline\r\n"


def test_an_unchanged_text_closes_at_once(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, KeyEvent("escape")])
    assert editor_window(app) is None



def test_closing_it_gives_the_keyboard_back_to_the_right_panel(files):
    # The window used to take the keyboard as it was mounted, before the
    # desktop had saved which panel the file manager had, so closing it
    # handed the keyboard to the left one.
    app = navigator(files)
    run_app(app, [KeyEvent("tab"), KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("escape"), lambda a: None])
    assert editor_window(app) is None
    assert app.focused is app.manager.right

def test_undo_takes_back_a_word_typed(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("abc"),
                  KeyEvent("backspace", alt=True)])
    editor = editor_window(app).editor
    assert editor.document.encode() == b"first line\r\nsecond\tline\r\n"
    assert not editor.modified


def test_ctrl_z_undoes_by_default(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("abc"),
                  KeyEvent("z", ctrl=True)])
    editor = editor_window(app).editor
    assert editor.document.encode() == b"first line\r\nsecond\tline\r\n"
    assert not editor.modified


def test_ctrl_shift_z_and_shift_alt_backspace_redo(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("abc"),
                  KeyEvent("z", ctrl=True), KeyEvent("z", ctrl=True, shift=True)])
    editor = editor_window(app).editor
    assert editor.document.encode() == b"abcfirst line\r\nsecond\tline\r\n"
    assert editor.col == 3 and editor.modified
    app = navigator(files)  # opens where the first left off, after "fir"
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("abc"),
                  KeyEvent("backspace", alt=True),
                  KeyEvent("backspace", alt=True, shift=True)])
    assert editor_window(app).editor.document.encode() == b"firabcst line\r\nsecond\tline\r\n"


def test_enter_home_and_end_stay_the_editors_with_text_on_the_command_line(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  lambda a: a.shell.command_line.insert("ls"),
                  KeyEvent("end"), KeyEvent("enter"), lambda a: None])
    editor = editor_window(app).editor
    assert editor.line == 1
    assert app.shell.command_line.value == "ls"


def test_a_paste_brings_its_lines_in_the_files_own_breaks(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  PasteEvent("a\nb\n")])
    editor = editor_window(app).editor
    assert editor.document.encode().startswith(b"a\r\nb\r\nfirst line")


def test_saving_re_reads_the_panel_showing_the_directory(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("z"),
                  lambda a: (files / "new.txt").write_text(""),
                  KeyEvent("f2"),
                  Until(lambda a: "new.txt" in [e.name for e in a.shell.manager.left.items])])
    names = [entry.name for entry in app.shell.manager.left.items]
    assert "new.txt" in names


def test_the_cursor_steps_over_a_tab_whole(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, KeyEvent("down"),
                  *[KeyEvent("right")] * 7])
    editor = editor_window(app).editor
    assert editor.col == 8  # six letters of "second", then the tab to its stop


def moved(tmp_path, text, *keys):
    """The cursor ``(line, col)`` after *keys* in an editor on *text*."""
    (tmp_path / "dir").mkdir(parents=True)
    (tmp_path / "text.txt").write_text(text)
    app = navigator(tmp_path)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *keys])
    editor = editor_window(app).editor
    return editor.line, editor.col


def test_right_at_a_lines_end_goes_to_the_next_lines_start(tmp_path, quiet_console):
    assert moved(tmp_path, "ab\ncd\n", *[KeyEvent("right")] * 3) == (1, 0)


def test_left_at_a_lines_start_goes_to_the_previous_lines_end(tmp_path, quiet_console):
    assert moved(tmp_path, "ab\ncd\n", KeyEvent("down"), KeyEvent("left")) == (0, 2)


def test_up_and_down_stay_within_the_line_and_keep_the_column_aimed_for(tmp_path, quiet_console):
    keys = [KeyEvent("end"), KeyEvent("down")]
    assert moved(tmp_path, "abcdef\nab\nabcdef\n", *keys) == (1, 2)
    assert moved(tmp_path / "again", "abcdef\nab\nabcdef\n", *keys, KeyEvent("down")) == (2, 6)


def test_a_click_past_a_lines_end_lands_on_its_end(tmp_path, quiet_console):
    def click(a):
        editor_window(a).editor._point(MouseClickEvent(x=20, y=0, button="left", action="press"))

    assert moved(tmp_path, "ab\n", click) == (0, 2)


def test_a_click_past_a_lines_end_lands_on_its_end_with_vertical_blocks_too(tmp_path, quiet_console):
    def click(a):
        editor = editor_window(a).editor
        editor.vertical_blocks = True
        editor._point(MouseClickEvent(x=20, y=0, button="left", action="press"))

    assert moved(tmp_path, "ab\n", click) == (0, 2)


def test_shift_marking_a_column_block_goes_past_a_lines_end(tmp_path, quiet_console):
    def vertical(a):
        editor_window(a).editor.vertical_blocks = True

    keys = [vertical, KeyEvent("end"), *[KeyEvent("right", shift=True)] * 3]
    assert moved(tmp_path, "ab\n", *keys) == (0, 5)


def test_drawing_lines_still_moves_past_a_lines_end(tmp_path, quiet_console):
    keys = [KeyEvent("f4"), *[KeyEvent("right")] * 5]
    assert moved(tmp_path, "ab\n", *keys) == (0, 5)


# -- the Editor menu ---------------------------------------------------------


def bar_captions(app) -> list[str]:
    from navml.widgets.dialog.control.control import parse_shortcut

    return [parse_shortcut(e.text)[0] for e in app.shell.menu.entries()]


def test_the_editor_menu_is_on_the_bar_after_file_only_while_the_editor_is_active(files):
    app = navigator(files)
    seen = []
    look = lambda a: seen.append("Editor" in bar_captions(a))   # noqa: E731
    run_app(app, [
        look,
        KeyEvent("end"), KeyEvent("f4"), IDLE,
        lambda a: seen.append(bar_captions(a)[:4]),
        KeyEvent("f9"), look,
        KeyEvent("f9"), look,
        KeyEvent("escape"), look,
    ])
    assert seen == [False, ["≡", "File", "Editor", "Disk"], False, True, False]


def test_editor_file_save_writes_and_edit_undo_undoes(files):
    app = navigator(files)
    run_app(app, [
        KeyEvent("end"), KeyEvent("f4"), IDLE, *typed("!"), lambda a: None,
        KeyEvent("e", "e", alt=True), KeyEvent("f", "f"), KeyEvent("s", "s"),
        # The write runs on a thread and marks the save point when it lands:
        # an undo before that finds the text still changed.
        Until(lambda a: not editor_window(a).editor.modified),
        *typed("?"), lambda a: None,
        KeyEvent("e", "e", alt=True), KeyEvent("e", "e"), KeyEvent("u", "u"), lambda a: None,
    ])
    assert (files / "text.txt").read_bytes() == b"!first line\r\nsecond\tline\r\n"
    # Undo took the "?" back off, which returns the text to its save point.
    assert not editor_window(app).editor.modified
    assert not app.shell.menu.is_open


def test_an_editor_feature_still_to_come_is_greyed(files):
    from navml.widgets.menu.menu_box import MenuBox

    app = navigator(files)
    seen = {}

    def ask(a):
        menu = editor_window(a).edit_menu
        probe = MenuBox(None)
        probe.behind = a.focused
        a.root.add(probe)
        seen["justify"] = probe.enabled(menu.entry("Paragraph").entry("Justify"))
        seen["save"] = probe.enabled(menu.entry("File").entry("Save"))
        a.root.remove(probe)

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, ask])
    assert seen == {"justify": False, "save": True}


def test_the_editor_menu_shows_a_working_key_for_every_block_command(files):
    from navml.widgets.menu.menu_box.menu_box import key_caption

    app = navigator(files)
    seen = {}

    def look(a):
        menu = editor_window(a).edit_menu
        for path in (("Block", "Move"), ("Block", "Copy"), ("Block", "Indent"),
                     ("Block", "Hide/show block"), ("Block", "Uppercase"),
                     ("Search", "Matching bracket"), ("Misc", "Insert date"),
                     ("Delete", "Delete word left"), ("Insert line",)):
            entry = menu
            for caption in path:
                entry = entry.entry(caption)
            seen[path[-1]] = key_caption(entry, a, a.focused)

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, look])
    assert seen == {
        "Move": "Alt-Shift-V", "Copy": "Alt-Shift-K", "Indent": "Alt-Shift-I",
        "Hide/show block": "Alt-H", "Uppercase": "Alt-Shift-U",
        "Matching bracket": "Alt-Left", "Insert date": "Alt-Shift-D",
        "Delete word left": "Ctrl-BkSp", "Insert line": "Ctrl-N",
    }


def test_alt_shift_u_uppercases_the_block(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, KeyEvent("end", shift=True),
                  KeyEvent("u", "U", alt=True, shift=True)])
    assert editor_window(app).editor.document.encode() == b"FIRST LINE\r\nsecond\tline\r\n"


# -- Backspace unindents ----------------------------------------------------------------


def backspaced(tmp_path, text: str, line: int, col: int, times: int = 1):
    """*text* in an editor, the cursor put on *line*/*col*, Backspace *times*."""
    (tmp_path / "dir").mkdir(exist_ok=True)
    (tmp_path / "text.txt").write_text(text)
    app = navigator(tmp_path)

    def place(a):
        editor = editor_window(a).editor
        editor.line, editor.col = line, col

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, place,
                  *[KeyEvent("backspace") for _ in range(times)]])
    editor = editor_window(app).editor
    return editor.document.encode().decode(), editor.col


def test_backspace_in_the_indent_goes_back_to_a_shallower_line_above(tmp_path, quiet_console):
    text = "a\n    b\n        c\n        d\n"
    assert backspaced(tmp_path, text, 3, 8) == ("a\n    b\n        c\n    d\n", 4)
    assert backspaced(tmp_path, text, 3, 8, times=2) == ("a\n    b\n        c\nd\n", 0)


def test_backspace_on_the_text_is_still_one_character(tmp_path, quiet_console):
    assert backspaced(tmp_path, "a\n    bc\n", 1, 5) == ("a\n    c\n", 4)


def test_a_tab_that_overshoots_is_made_up_with_spaces(tmp_path, quiet_console):
    # A tab to column 8 under a line indented 2: the tab goes, two spaces stay.
    assert backspaced(tmp_path, "  a\n\tb\n", 1, 8) == ("  a\n  b\n", 2)


def test_past_the_end_of_a_blank_line_the_cursor_only_moves(tmp_path, quiet_console):
    assert backspaced(tmp_path, "    a\n\n", 1, 8) == ("    a\n\n", 4)


def test_undo_takes_an_unindent_back_whole(tmp_path, quiet_console):
    (tmp_path / "dir").mkdir()
    (tmp_path / "text.txt").write_text("a\n        b\n")
    app = navigator(tmp_path)

    def place(a):
        editor = editor_window(a).editor
        editor.line, editor.col = 1, 8

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, place,
                  KeyEvent("backspace"), KeyEvent("backspace", alt=True)])
    assert editor_window(app).editor.document.encode() == b"a\n        b\n"


def test_without_backspace_unindents_one_blank_goes(tmp_path, quiet_console):
    SETTINGS.editor.backspace_unindents = False
    assert backspaced(tmp_path, "a\n    b\n", 1, 4) == ("a\n   b\n", 3)


# -- Line divisor ---------------------------------------------------------------------------


@pytest.mark.parametrize("divisor, newline", [("lf", "\n"), ("crlf", "\r\n"), ("cr", "\r")])
def test_a_new_file_breaks_lines_as_line_divisor_says(tmp_path, divisor, newline):
    from navigator.widgets.editor.file_editor import FileEditor

    SETTINGS.editor.line_divisor = divisor
    editor = FileEditor()
    editor.open(tmp_path / "new.txt", new=True)
    assert editor.document.newline == newline


def test_enter_in_an_empty_file_types_the_line_divisor(tmp_path, quiet_console):
    SETTINGS.editor.line_divisor = "crlf"
    (tmp_path / "dir").mkdir()
    (tmp_path / "text.txt").write_bytes(b"")
    app = navigator(tmp_path)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  *typed("a"), KeyEvent("enter"), *typed("b")])
    assert editor_window(app).editor.document.encode() == b"a\r\nb"


def test_the_caret_is_an_i_beam_inserting_and_a_block_overwriting(files):
    app = navigator(files)
    seen = []

    def look(a):
        seen.append(a._cursor()[2])

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, look,
                  lambda a: setattr(editor_window(a).editor, "overwrite", True), IDLE, look])
    assert seen == ["bar", "block"]


def test_the_caret_takes_the_themes_colour(files):
    from dataclasses import replace

    from navkit.capabilities import VGA_PALETTE

    app = navigator(files)
    app.terminal.info = replace(app.terminal.info, palette=VGA_PALETTE)
    seen = []
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, lambda a: seen.append(a._cursor()[3])])
    assert seen == [(255, 255, 85)]       # the default theme's $caret: yellow


def test_a_file_with_breaks_keeps_its_own(tmp_path):
    from navigator.widgets.editor.file_editor import FileEditor

    SETTINGS.editor.line_divisor = "crlf"
    (tmp_path / "unix.txt").write_bytes(b"one\ntwo\n")
    editor = FileEditor()
    editor.open(tmp_path / "unix.txt")
    assert editor.document.newline == "\n"


# -- Shift+F4: Edit new file ----------------------------------------------------------------


def edit_named(tmp_path, name: str, *after, wait=SETTLED):
    app = navigator(tmp_path)
    seen = {}
    run_app(app, [KeyEvent("f4", shift=True), lambda a: None, *typed(name), KeyEvent("enter"),
                  wait, *after,
                  lambda a: seen.update(window=editor_window(a), modal=a.modal)])
    return app, seen["window"], seen["modal"]


def test_shift_f4_edits_a_new_file_that_saving_creates(files):
    app, window, _ = edit_named(files, "fresh.txt", *typed("hi"), KeyEvent("f2"), IDLE)
    assert window is not None and window.editor.path == files / "fresh.txt"
    assert (files / "fresh.txt").read_bytes() == b"hi"


def test_saving_a_new_file_puts_the_panel_cursor_on_it(files):
    """The first F2 creates the file, and the panel showing its directory
    looks again with the cursor on it -- as F7 does a directory."""
    def on_it(a):
        selected = a.manager.left.selected
        return selected is not None and selected.name == "fresh.txt"

    app, _, _ = edit_named(files, "fresh.txt", *typed("hi"), KeyEvent("f2"), Until(on_it, timeout=5))
    assert app.manager.left.selected.name == "fresh.txt"


def test_saving_a_file_over_itself_leaves_the_panel_cursor(files):
    app, window, _ = edit_named(files, "text.txt", *typed("x"), KeyEvent("f2"), IDLE)
    assert (files / "text.txt").read_bytes().startswith(b"x")
    assert app.manager.left.selected.name == ".."


def test_shift_f4_on_an_existing_name_edits_that_file(files):
    _, window, _ = edit_named(files, "text.txt")
    assert window.editor.document.encode() == b"first line\r\nsecond\tline\r\n"


def test_shift_f4_takes_a_name_under_a_directory_and_refuses_a_missing_one(files):
    _, window, _ = edit_named(files, "dir/inner.txt")
    assert window.editor.path == files / "dir" / "inner.txt"
    _, window, modal = edit_named(files, "nowhere/inner.txt")
    # The file dialog's own Valid(cmFileOpen): erInvalidFileName.
    assert window is None and modal is not None and modal.prompt == "Invalid file name."
    assert not (files / "nowhere").exists()


def test_shift_f4_on_a_directory_lists_it_and_stays(files):
    # The dialog lists the directory and stays: the command is still asking.
    _, window, modal = edit_named(files, "dir", wait=lambda a: None)
    assert window is None and type(modal).__name__ == "FileDialog"
    assert modal.directory == files / "dir"


def test_shift_f4_is_open_editor_s_file_dialog_sharing_f3_s_history(files):
    from navml.history import HISTORY

    seen = []
    app = navigator(files)
    run_app(app, [KeyEvent("f4", shift=True), lambda a: None,
                  lambda a: seen.append((a.modal.title, a.modal.pick.text, a.modal.directory)),
                  *typed("text.txt"), KeyEvent("enter"), Until(lambda a: editor_window(a) is not None)])
    assert seen == [("Open a File", "~O~pen", files)]
    assert str(files / "text.txt") in HISTORY.entries("edit_open")


def test_shift_f4_takes_a_url_as_typed_to_its_drive(files, monkeypatch):
    from navigator.widgets.manager.manager.manager import Manager

    reached = []

    async def elsewhere(self, name, place):
        reached.append((name, str(place)))

    monkeypatch.setattr(Manager, "_edit_named_elsewhere", elsewhere)
    edit_named(files, "sftp://me@host/etc/motd")
    assert reached and reached[0][0] == "sftp://me@host/etc/motd"


def test_edit_on_the_command_line_opens_each_file_in_order(files):
    """DN's ``EditFile(On, ...)`` for each name on its command line."""
    from navigator.widgets.editor.edit_window import EditWindow

    seen = {}
    app = Navigator(files, files, terminal=FakeTerminal(80, 24), edit=[files / "text.txt", files / "new.txt"])

    def windows(a):
        return [w for w in a.shell.desktop.windows() if isinstance(w, EditWindow)]

    run_app(app, [Until(lambda a: len(windows(a)) == 2, timeout=5),
                  lambda a: seen.update(paths=[w.editor.path for w in windows(a)],
                                        top=editor_window(a).editor.path,
                                        empty=editor_window(a).editor.document.encode())])
    assert sorted(seen["paths"]) == sorted([files / "text.txt", files / "new.txt"])
    assert seen["top"] == files / "new.txt" and seen["empty"] == b""


def test_edit_with_internal_editor_off_runs_editor_on_them_all(files, monkeypatch):
    SETTINGS.system.internal_editor = False
    monkeypatch.setenv("EDITOR", "ed")
    ran = []
    app = Navigator(files, files, terminal=FakeTerminal(80, 24), edit=[files / "text.txt", files / "new.txt"])
    app.shell.run_command = lambda command, typed=True, **kw: ran.append(command)
    run_app(app, [Until(lambda a: ran)])
    assert ran == [f"ed {files / 'text.txt'} {files / 'new.txt'}"]


@pytest.mark.parametrize("name", ["dir", "nowhere/x.txt", "sftp://host/x"])
def test_edit_refuses_a_directory_a_missing_one_and_a_url_before_starting(files, name):
    from navigator.__main__ import main

    target = name if "://" in name else str(files / name)
    with pytest.raises(SystemExit) as stopped:
        main(["--edit", target])
    assert stopped.value.code == 2


# -- blocks and the clipboard -----------------------------------------------------------------


def test_a_place_shifts_with_an_insert_or_delete_around_it():
    from navigator.lib.editor.document import shifted

    at = Pos(1, 4)
    assert shifted(at, "insert", Pos(0, 2), Pos(0, 5)) == at            # a line above, no break
    assert shifted(at, "insert", Pos(1, 1), Pos(1, 3)) == Pos(1, 6)     # earlier on its line
    assert shifted(at, "insert", Pos(1, 1), Pos(2, 0)) == Pos(2, 3)     # a break before it
    assert shifted(at, "insert", Pos(1, 4), Pos(1, 6)) == Pos(1, 6)     # right at it: goes before
    assert shifted(at, "insert", Pos(1, 4), Pos(1, 6), stay=True) == at
    assert shifted(at, "delete", Pos(1, 0), Pos(1, 2)) == Pos(1, 2)
    assert shifted(at, "delete", Pos(0, 3), Pos(1, 6)) == Pos(0, 3)     # inside: closes up
    assert shifted(at, "delete", Pos(0, 3), Pos(1, 1)) == Pos(0, 6)


def test_the_buffer_tells_its_listeners_of_undone_edits_too():
    buffer = EditBuffer(Document.from_bytes(b"abc"))
    heard = []
    buffer.listeners.append(lambda *change: heard.append(change))
    buffer.begin((0, 0))
    buffer.insert(Pos(0, 1), "XY")
    buffer.end()
    buffer.undo()
    assert heard == [("insert", Pos(0, 1), Pos(0, 3)), ("delete", Pos(0, 1), Pos(0, 3))]


def marked(files, *keys):
    """The editor on text.txt after *keys*: Shift+movements mark, the rest act.

    Each open is a fresh one: the edit history would bring the last open's
    block and modes back, which is not what these tests are about."""
    from navigator.models.edit_record import EditRecord
    from navigator.models.file_record import key_of

    EditRecord.where(path=key_of(files / "text.txt")).delete()
    app = navigator(files)
    # F4 reads the file on a thread: the window is there once it has.
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, Until(lambda a: editor_window(a) is not None), *keys])
    return app, editor_window(app).editor


def test_shift_with_a_movement_marks_and_back_unmarks(files):
    _, editor = marked(files, KeyEvent("right", shift=True), KeyEvent("right", shift=True),
                       KeyEvent("down", shift=True))
    assert editor.block == (Pos(0, 0), Pos(1, 2))
    assert editor.block_text == "first line\nse"
    _, editor = marked(files, KeyEvent("right", shift=True), KeyEvent("left", shift=True))
    assert editor.block is None


def test_ctrl_insert_copies_the_block_with_plain_line_breaks(files):
    app, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("down", shift=True),
                         KeyEvent("insert", ctrl=True))
    assert app.terminal.clipboard == [("line\nsecond", False)]
    assert editor.block == (Pos(0, 6), Pos(1, 6))  # a copy leaves it marked


def test_shift_delete_cuts_and_undo_brings_it_back(files):
    app, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("down", shift=True),
                         KeyEvent("delete", shift=True))
    assert app.terminal.clipboard == [("line\nsecond", False)]
    assert editor.document.encode() == b"first \tline\r\n"
    assert editor.block is None and (editor.line, editor.col) == (0, 6)
    _, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("down", shift=True),
                       KeyEvent("delete", shift=True), KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"first line\r\nsecond\tline\r\n"


@pytest.mark.parametrize("alt", [False, True])
def test_ctrl_x_and_ctrl_alt_x_cut_too(files, alt):
    app, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("down", shift=True),
                         KeyEvent("x", ctrl=True, alt=alt))
    assert app.terminal.clipboard == [("line\nsecond", False)]
    assert editor.document.encode() == b"first \tline\r\n"


def test_ctrl_delete_clears_without_touching_the_clipboard(files):
    app, editor = marked(files, KeyEvent("end", shift=True), KeyEvent("delete", ctrl=True))
    assert app.terminal.clipboard == []
    assert editor.document.encode() == b"\r\nsecond\tline\r\n"


def test_shift_insert_pastes_in_the_files_own_line_breaks(files):
    SETTINGS.system.system_clipboard = False  # Navigator's own, which a test can read back
    app, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("down", shift=True),
                         KeyEvent("insert", ctrl=True), KeyEvent("pagedown", ctrl=True),
                         KeyEvent("insert", shift=True), lambda a: None)
    assert editor.document.encode() == b"first line\r\nsecond\tline\r\nline\r\nsecond"


@pytest.mark.parametrize("alt", [False, True])
def test_ctrl_c_and_v_copy_and_paste_and_so_do_they_with_alt(files, alt):
    SETTINGS.system.system_clipboard = False
    app, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("down", shift=True),
                         KeyEvent("c", ctrl=True, alt=alt), KeyEvent("pagedown", ctrl=True),
                         KeyEvent("v", ctrl=True, alt=alt), lambda a: None)
    assert editor.document.encode() == b"first line\r\nsecond\tline\r\nline\r\nsecond"


def test_the_block_follows_text_typed_before_it_and_not_after(files):
    # ^Q D at the end: a character typed there would replace the block and a
    # Tab indent it, the cursor standing on its end.
    _, editor = marked(files, *[KeyEvent("right")] * 6, KeyEvent("end", shift=True),
                       KeyEvent("home"), *typed("ab"), KeyEvent("end"), KeyEvent("q", ctrl=True), KeyEvent("d"))
    assert editor.block == (Pos(0, 8), Pos(0, 12))
    assert editor.block_text == "line"


def test_the_block_is_painted_in_its_own_colour(files):
    app, editor = marked(files, KeyEvent("right", shift=True))
    buffer = screen(app)
    selected = editor.part_style("selected")
    cells = [buffer.get(x, y) for y in range(buffer.height) for x in range(buffer.width)]
    assert sum(1 for char, style in cells if style == selected) == 1
    assert ("f", selected) in cells


def test_cut_copy_and_clear_wait_for_a_block(files):
    from navigator.widgets.editor.commands import Clear, ClipboardCopy, ClipboardCut, ClipboardPaste

    _, editor = marked(files)
    assert not any(editor.enables(c()) for c in (ClipboardCut, ClipboardCopy, Clear))
    assert editor.enables(ClipboardPaste())


# -- marking with the mouse -------------------------------------------------------------------


def mouse(files, *events):
    """text.txt in an editor, then each *event* handed to it in turn: (x, y, action, **kw)."""
    from navkit.events import DoubleClickEvent, MouseClickEvent

    app = navigator(files)

    def deliver(spec):
        x, y, action, kw = spec
        kind = DoubleClickEvent if action == "double" else MouseClickEvent
        kw.setdefault("button", "left")
        if kind is MouseClickEvent:
            kw["action"] = action
        return lambda a: a.spawn(editor_window(a).editor.on_mouse_click(kind(x=x, y=y, **kw))
                                 if kind is MouseClickEvent
                                 else editor_window(a).editor.on_double_click(kind(x=x, y=y, **kw)))

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  *[deliver(e) for e in events], lambda a: None])
    return app, editor_window(app).editor


def test_a_drag_marks_and_the_release_makes_it_the_primary_selection(files):
    app, editor = mouse(files, (2, 0, "press", {}), (3, 1, "move", {}), (3, 1, "release", {}))
    assert editor.block == (Pos(0, 2), Pos(1, 3))
    assert app.terminal.clipboard == [("rst line\nsec", True)]


def test_a_click_unmarks_and_a_shift_click_extends(files):
    _, editor = mouse(files, (0, 0, "press", {}), (4, 0, "move", {}), (4, 0, "release", {}),
                      (8, 0, "press", {"shift": True}), (8, 0, "release", {}))
    assert editor.block == (Pos(0, 0), Pos(0, 8))
    _, editor = mouse(files, (0, 0, "press", {}), (4, 0, "move", {}), (4, 0, "release", {}),
                      (6, 1, "press", {}), (6, 1, "release", {}))
    assert editor.block is None and (editor.line, editor.col) == (1, 6)


def test_a_ctrl_click_extends_as_a_shift_click_does(files):
    """VTE (xfce4-terminal) never reports Shift+click; Ctrl+click does the same."""
    _, editor = mouse(files, (2, 0, "press", {}), (2, 0, "release", {}),
                      (3, 1, "press", {"ctrl": True}), (3, 1, "release", {}))
    assert editor.block == (Pos(0, 2), Pos(1, 3))


def test_a_ctrl_drag_marks_whole_lines(files):
    """DN's LineMarking: the pressed line to the pointer's, each whole, its break included."""
    _, editor = mouse(files, (3, 0, "press", {"ctrl": True}), (3, 1, "move", {}), (3, 1, "release", {}))
    assert editor.block == (Pos(0, 0), Pos(2, 0))
    assert editor.line == 1
    _, editor = mouse(files, (3, 1, "press", {"ctrl": True}), (5, 0, "move", {}), (5, 0, "release", {}))
    assert editor.block == (Pos(0, 0), Pos(2, 0))  # upwards too


def right(x, y, action):
    return (x, y, action, {"button": "right"})


def test_a_right_drag_shows_dns_ruler_from_the_cursor_and_the_release_takes_it_away(files):
    from navigator.lib.editor.columns import ruler

    assert "".join(digit for digit, _ in ruler(25)) == "1234567891123456789212345"
    assert [at for at, (_, tens) in enumerate(ruler(25)) if tens] == [9, 19]
    assert ruler(100)[-1] == ("0", True)  # the hundredth: 9 rolls over to 0

    app, editor = mouse(files, right(1, 0, "press"), right(3, 1, "move"))
    assert editor.ruler and (editor.line, editor.col) == (1, 3)
    buffer = screen(app)
    ox, oy = editor.offset()
    x, y = ox + editor.x + 3, oy + editor.y + 1
    assert "".join(buffer.get(x + n, y)[0] for n in range(12)) == "123456789112"
    tens, plain = buffer.get(x + 9, y)[1], buffer.get(x, y)[1]
    assert tens == editor.part_style("ruler_tens") and plain == editor.part_style("ruler")
    assert tens != plain

    app, editor = mouse(files, right(1, 0, "press"), right(3, 1, "move"), right(3, 1, "release"))
    assert not editor.ruler and (editor.line, editor.col) == (1, 3)
    assert "123456789" not in row_of(screen(app), oy + editor.y + 1)


def test_a_right_drag_past_the_bottom_scrolls_and_keeps_the_block(files):
    (files / "text.txt").write_bytes(b"".join(b"line %03d\n" % n for n in range(100)))
    app, editor = mouse(files, (0, 0, "press", {}), (4, 0, "move", {}), (4, 0, "release", {}),
                        right(1, 2, "press"), right(1, 200, "move"), right(1, 200, "move"))
    assert editor.top == 2 and editor.ruler
    assert editor.line == editor.top + editor.height - 1
    assert editor.block == (Pos(0, 0), Pos(0, 4))


def test_a_right_click_paints_no_ruler_and_closing_mid_drag_leaves_nothing_set(files):
    app, editor = mouse(files, right(2, 0, "press"), right(2, 0, "move"))
    assert not editor.ruler and editor._right_press is not None  # a move inside the cell is no drag
    app, editor = mouse(files, right(2, 0, "press"), right(5, 1, "move"))
    editor.unmounting()
    assert not editor.ruler and editor._right_press is None


@pytest.mark.parametrize("vertical", [False, True])
def test_a_drag_past_a_lines_end_marks_only_to_its_end(files, vertical):
    # Terminals report motion within the pressed cell too: that marks nothing.
    SETTINGS.editor.vertical_blocks = vertical
    _, editor = mouse(files, (30, 0, "press", {}), (30, 0, "move", {}), (30, 0, "release", {}))
    assert not editor.marked and (editor.line, editor.col) == (0, 10)
    _, editor = mouse(files, (2, 0, "press", {}), (30, 0, "move", {}), (30, 0, "release", {}))
    if vertical:
        # A column block's drag goes past the end: a rectangle wider than the line.
        assert editor.column_block == ((0, 2), (0, 30)) and editor.col == 30
    else:
        assert editor.block == (Pos(0, 2), Pos(0, 10)) and editor.col == 10


def test_a_double_click_marks_the_word(files):
    app, editor = mouse(files, (8, 0, "double", {}))
    assert editor.block_text == "line"
    assert editor.col == 6  # cmMarkWord leaves the cursor at the word's start
    assert app.terminal.clipboard == [("line", True)]


def test_a_double_click_on_a_blank_marks_the_word_before_it(files):
    _, editor = mouse(files, (5, 0, "double", {}))
    assert editor.block_text == "first" and editor.col == 0


def test_a_drag_after_a_double_click_marks_whole_words(files):
    # The press, then the double-click it completed, then the button held down.
    app, editor = mouse(files, (8, 0, "press", {}), (8, 0, "double", {}), (8, 0, "move", {}),
                        (2, 1, "move", {}), (2, 1, "release", {}))
    assert editor.block == (Pos(0, 6), Pos(1, 6)) and (editor.line, editor.col) == (1, 6)
    assert app.terminal.clipboard[-1] == ("line\nsecond", True)
    # Back before the word: the word under the pointer to the double-clicked one's end.
    _, editor = mouse(files, (8, 0, "press", {}), (8, 0, "double", {}), (2, 0, "move", {}),
                      (2, 0, "release", {}))
    assert editor.block == (Pos(0, 0), Pos(0, 10)) and (editor.line, editor.col) == (0, 0)


def test_a_middle_click_asks_for_the_primary_selection(files):
    app, _ = mouse(files, (0, 0, "press", {"button": "middle"}))
    assert app.terminal.clipboard_queries == [True]


# -- Persistent blocks ------------------------------------------------------------------------


def test_persistent_blocks_stay_through_movement_and_typing(files):
    _, editor = marked(files, KeyEvent("right", shift=True), KeyEvent("right", shift=True),
                       KeyEvent("end"), *typed("x"))
    assert editor.block_text == "fi"
    assert editor.document.encode().startswith(b"first linex\r\n")


def test_without_persistent_blocks_a_movement_unmarks(files):
    SETTINGS.editor.persistent_blocks = False
    _, editor = marked(files, KeyEvent("right", shift=True), KeyEvent("right"))
    assert editor.block is None


def overwriting_blocks():
    """*Persistent blocks* off and *Overwrite blocks* on: DN's ``(ebfPbl + ebfObl) = ebfObl``."""
    SETTINGS.editor.persistent_blocks = False
    SETTINGS.editor.overwrite_blocks = True


@pytest.mark.parametrize("persistent", [True, False])
def test_typing_with_the_cursor_in_the_block_replaces_it(files, persistent):
    # A departure: DN's rule wanted *Overwrite blocks* on and *Persistent
    # blocks* off; the cursor in the block is enough, whatever the setup.
    SETTINGS.editor.persistent_blocks = persistent
    _, editor = marked(files, *[KeyEvent("right", shift=True)] * 5, *typed("X"))
    assert editor.document.encode().startswith(b"X line\r\n")
    assert editor.block is None and (editor.line, editor.col) == (0, 1)


def test_typing_anywhere_inside_the_block_replaces_it(files):
    # Not only on an end: Shift+Home leaves the cursor at its start, Right moves in.
    _, editor = marked(files, *[KeyEvent("right")] * 5, KeyEvent("home", shift=True), KeyEvent("right"),
                       *typed("X"))
    assert editor.document.encode().startswith(b"X line\r\n")


def test_without_persistent_blocks_typing_elsewhere_only_unmarks(files):
    SETTINGS.editor.persistent_blocks = False
    _, editor = marked(files, KeyEvent("k", ctrl=True), KeyEvent("b"), KeyEvent("down"),
                       KeyEvent("k", ctrl=True), KeyEvent("k"), KeyEvent("up"), *typed("X"))
    assert editor.document.encode().startswith(b"Xfirst line\r\n") and editor.block is None


def test_with_overwrite_blocks_typing_replaces_the_block(files):
    overwriting_blocks()
    _, editor = marked(files, *typed("ab"), KeyEvent("home"),
                       *[KeyEvent("right", shift=True)] * 7, *typed("X"))
    assert editor.document.encode().startswith(b"X line\r\n")
    assert editor.block is None and (editor.line, editor.col) == (0, 1)


def test_overwrite_blocks_does_nothing_while_blocks_persist(files):
    SETTINGS.editor.overwrite_blocks = True
    _, editor = marked(files, *[KeyEvent("right", shift=True)] * 5, KeyEvent("end"), *typed("X"))
    assert editor.document.encode().startswith(b"first lineX\r\n") and editor.block_text == "first"


def test_one_undo_takes_the_replacement_back(files):
    overwriting_blocks()
    _, editor = marked(files, *typed("ab"), KeyEvent("home"),
                       *[KeyEvent("right", shift=True)] * 7, *typed("X"),
                       KeyEvent("backspace", alt=True))
    # The replacement went as one, leaving the typing before the block alone.
    assert editor.document.encode().startswith(b"abfirst line\r\n")


def test_with_overwrite_blocks_del_takes_the_block(files):
    overwriting_blocks()
    _, editor = marked(files, KeyEvent("right"), *[KeyEvent("right", shift=True)] * 4,
                       KeyEvent("delete"))
    assert editor.document.encode().startswith(b"f line\r\n")


@pytest.mark.parametrize("persistent", [True, False])
@pytest.mark.parametrize("key", ["backspace", "delete"])
def test_backspace_and_del_with_the_cursor_in_the_block_take_it_alone(files, key, persistent):
    SETTINGS.editor.persistent_blocks = persistent
    _, editor = marked(files, KeyEvent("right"), *[KeyEvent("right", shift=True)] * 4, KeyEvent(key))
    assert editor.document.encode().startswith(b"f line\r\n") and editor.block is None
    assert (editor.line, editor.col) == (0, 1)


def test_backspace_and_del_elsewhere_leave_a_persistent_block(files):
    _, editor = marked(files, *[KeyEvent("right", shift=True)] * 2, KeyEvent("end"),
                       KeyEvent("backspace"), KeyEvent("home"), KeyEvent("down"), KeyEvent("delete"))
    assert editor.document.encode().startswith(b"first lin\r\necond") and editor.block_text == "fi"


def test_enter_with_the_cursor_in_the_block_replaces_it_in_one_undo(files):
    seen = {}
    _, editor = marked(files, *[KeyEvent("right", shift=True)] * 6, KeyEvent("enter"),
                       lambda a: seen.update(text=editor_window(a).editor.document.encode(),
                                             block=editor_window(a).editor.block),
                       KeyEvent("backspace", alt=True))
    assert seen["text"].startswith(b"\r\nline\r\n") and seen["block"] is None
    assert editor.document.encode().startswith(b"first line\r\n")


def test_with_overwrite_blocks_a_paste_replaces_the_block(files):
    overwriting_blocks()
    _, editor = marked(files, KeyEvent("end", shift=True), PasteEvent("new"))
    assert editor.document.encode().startswith(b"new\r\nsecond")


# -- column blocks ----------------------------------------------------------------------------


def columns_editor(files, text: bytes, *keys):
    """*text* in an editor with column blocks in force, then *keys*."""
    SETTINGS.editor.vertical_blocks = True
    (files / "text.txt").write_bytes(text)
    return marked(files, *keys)


def test_shift_movement_marks_a_rectangle_across_short_lines(files):
    _, editor = columns_editor(files, b"abcdef\nab\nabcdef\n",
                               KeyEvent("right"), KeyEvent("right"),
                               *[KeyEvent("right", shift=True)] * 3,
                               *[KeyEvent("down", shift=True)] * 2)
    assert editor.rectangle == (0, 2, 2, 5)
    assert editor.block is None
    assert editor.block_text == "cde\n\ncde"


def test_cutting_a_rectangle_takes_each_lines_columns_and_undo_restores(files):
    app, editor = columns_editor(files, b"abcdef\nab\nabcdef\n",
                                 KeyEvent("right"), KeyEvent("right"),
                                 *[KeyEvent("right", shift=True)] * 3,
                                 *[KeyEvent("down", shift=True)] * 2,
                                 KeyEvent("delete", shift=True))
    assert editor.document.encode() == b"abf\nab\nabf\n"
    assert editor.column_block is None and (editor.line, editor.col) == (0, 2)
    assert app.terminal.clipboard == [("cde\n\ncde", False)]


def test_a_copied_rectangle_pastes_back_as_one(files):
    SETTINGS.system.system_clipboard = False
    _, editor = columns_editor(files, b"abcd\nefgh\n",
                               *[KeyEvent("right", shift=True)] * 2, KeyEvent("down", shift=True),
                               KeyEvent("insert", ctrl=True),
                               KeyEvent("up"), KeyEvent("end"),
                               KeyEvent("insert", shift=True), lambda a: None)
    assert editor.document.encode() == b"abcdab\nefghef\n"


def test_a_rectangle_pasted_past_short_lines_and_the_end_pads_and_adds(files):
    SETTINGS.system.system_clipboard = False
    _, editor = columns_editor(files, b"abcd\nefgh",
                               *[KeyEvent("right", shift=True)] * 2, KeyEvent("down", shift=True),
                               KeyEvent("insert", ctrl=True),
                               KeyEvent("down"), KeyEvent("end"),
                               KeyEvent("insert", shift=True), lambda a: None)
    assert editor.document.encode() == b"abcd\nefghab\n    ef"


def test_cutting_a_rectangle_in_overwrite_leaves_blanks_and_the_cursor(files):
    # ``BlockDelete`` in overwrite: ``Insert(Strg(' ', ...))`` where the columns were (``udClearBlock``).
    seen = []
    app, editor = columns_editor(files, b"abcdef\nab\nabcdef\n", KeyEvent("insert"),
                                 KeyEvent("right"), KeyEvent("right"),
                                 *[KeyEvent("right", shift=True)] * 3,
                                 *[KeyEvent("down", shift=True)] * 2,
                                 lambda a: seen.append((editor_window(a).editor.line, editor_window(a).editor.col)),
                                 KeyEvent("delete", shift=True))
    assert editor.document.encode() == b"ab   f\nab\nab   f\n"
    assert editor.column_block is None and (editor.line, editor.col) == seen[0]
    _, editor = columns_editor(files, b"abcdef\nab\nabcdef\n", KeyEvent("insert"),
                               KeyEvent("right"), KeyEvent("right"),
                               *[KeyEvent("right", shift=True)] * 3, *[KeyEvent("down", shift=True)] * 2,
                               KeyEvent("delete", shift=True), KeyEvent("z", ctrl=True))
    assert editor.document.encode() == b"abcdef\nab\nabcdef\n"


def test_with_vertical_blocks_any_paste_goes_in_as_a_rectangle(files):
    from navkit.events import PasteEvent

    _, editor = columns_editor(files, b"abcd\nefgh\n", KeyEvent("right"), PasteEvent("XY\nZW\n"))
    assert editor.document.encode() == b"aXYbcd\neZWfgh\n" and (editor.line, editor.col) == (0, 1)


def test_with_vertical_blocks_a_paste_in_overwrite_replaces_the_columns(files):
    from navkit.events import PasteEvent

    _, editor = columns_editor(files, b"abcd\nefgh\n", KeyEvent("insert"), KeyEvent("right"),
                               PasteEvent("XY\nZW"))
    assert editor.document.encode() == b"aXYd\neZWh\n"


def test_without_vertical_blocks_a_paste_is_a_stream(files):
    from navkit.events import PasteEvent

    SETTINGS.editor.vertical_blocks = False
    _, editor = text_editor(files, b"abcd\nefgh\n", KeyEvent("right"), PasteEvent("XY\nZW"))
    assert editor.document.encode() == b"aXY\nZWbcd\nefgh\n"


def test_a_tab_belongs_to_the_column_it_starts_in(files):
    # Columns 2 to 9: on "a\tbc" the tab starts at 1, outside; "b" at 8 is in, "c" at 9 is not.
    app, editor = columns_editor(files, b"abcdefghij\na\tbc\n",
                                 KeyEvent("right"), KeyEvent("right"),
                                 *[KeyEvent("right", shift=True)] * 7, KeyEvent("down", shift=True),
                                 KeyEvent("delete", shift=True))
    assert app.terminal.clipboard == [("cdefghi\nb", False)]
    assert editor.document.encode() == b"abj\na\tc\n"


def test_the_rectangle_moves_down_with_a_line_break_above_it(files):
    _, editor = columns_editor(files, b"top\nabcd\nefgh\n",
                               KeyEvent("down"), *[KeyEvent("right", shift=True)] * 2,
                               KeyEvent("up"), KeyEvent("home"), KeyEvent("enter"))
    assert editor.rectangle == (2, 0, 2, 2)
    assert editor.block_text == "ab"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_b_v_switches_column_blocks_keeping_the_block_and_is_ticked(files):
    from navigator.widgets.editor.commands import SwitchBlock

    seen = []
    (files / "text.txt").write_bytes(b"abcdef\nghijkl\n")
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)

    def look(a):
        editor = editor_window(a).editor
        seen.append((editor.vertical_blocks, editor.checks(SwitchBlock()), editor.block,
                     editor.rectangle))

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("right"), KeyEvent("right", shift=True), KeyEvent("right", shift=True),
                  KeyEvent("down", shift=True),
                  ctrl("b"), KeyEvent("v", "v"), look,
                  ctrl("b"), ctrl("v"), look])
    # The stream (0,1)-(1,3) is the rectangle with those corners, and back.
    assert seen == [
        (True, True, None, (0, 1, 1, 3)),
        (False, False, (Pos(0, 1), Pos(1, 3)), None),
    ]


# -- Ctrl+K and Ctrl+Q --------------------------------------------------------------------------


def ctrl(letter):
    return KeyEvent(letter, ctrl=True)


def chord(*keys):
    """Ctrl+K then *keys*: a letter plain, or a KeyEvent as given."""
    return [ctrl("k"), *[KeyEvent(k, k) if isinstance(k, str) else k for k in keys]]


def text_editor(files, text: bytes, *keys):
    """*text* in an editor, then *keys*; each open starts at the top, not where the last left off."""
    from navigator.models.edit_record import EditRecord

    SETTINGS.interface.store_editor_position = False
    EditRecord.delete_where()  # the record would bring the last open's place back
    (files / "text.txt").write_bytes(text)
    return marked(files, *keys)


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_b_and_k_mark_with_the_letter_plain_or_with_ctrl(files):
    _, editor = text_editor(files, b"abcdef\n", KeyEvent("right"), *chord("b"),
                            *[KeyEvent("right")] * 3, ctrl("k"), ctrl("k"))
    assert editor.block_text == "bcd"
    _, editor = text_editor(files, b"abcdef\n", *[KeyEvent("right")] * 4, *chord("k"),
                            KeyEvent("home"), *chord("b"))
    assert editor.block_text == "abcd"  # the end first, then the start


@pytest.mark.usefixtures("wordstar")
def test_a_chords_second_key_never_types(files):
    _, editor = text_editor(files, b"abc\n", *chord("z"), *typed("x"))
    assert editor.document.encode() == b"xabc\n"


@pytest.mark.usefixtures("wordstar")
def test_the_info_line_shows_a_chord_waiting(files):
    seen = []
    (files / "text.txt").write_bytes(b"abc\n")
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, ctrl("k"),
                  lambda a: seen.append(editor_window(a).editor.info_text),
                  KeyEvent("h", "h"), lambda a: seen.append(editor_window(a).editor.info_text)])
    assert seen[0].endswith(" ^K") and not seen[1].endswith("^K")


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_t_and_l_mark_a_word_and_a_line(files):
    _, editor = text_editor(files, b"one two\nthree\n", *[KeyEvent("right")] * 5, *chord("t"))
    assert editor.block_text == "two"
    _, editor = text_editor(files, b"one two\nthree\n", *chord("l"))
    assert editor.block_text == "one two\n"


@pytest.mark.usefixtures("wordstar")
@pytest.mark.parametrize(("text", "rights", "word", "at"), [
    (b"foo bar\n", 2, "foo", (0, 0)),     # mid-word: back to its start
    (b"foo bar\n", 3, "foo", (0, 0)),     # on the blank: the word before it
    (b"foo bar\n", 4, "bar", (0, 4)),     # on a word's first character: that word
    (b"  foo\n", 1, "foo", (0, 2)),       # no word before on the line: the next one
    (b"\nx\n", 0, "x", (1, 0)),          # an empty line: the next line's word
])
def test_ctrl_k_t_marks_cm_mark_word_s_word_with_the_cursor_at_its_start(files, text, rights, word, at):
    _, editor = text_editor(files, text, *[KeyEvent("right")] * rights, *chord("t"))
    assert editor.block_text == word
    assert (editor.line, editor.col) == at


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_t_with_no_word_after_the_cursor_marks_nothing(files):
    _, editor = text_editor(files, b"  \n", *chord("t"))
    assert editor.block is None


def test_paste_is_greyed_only_when_the_application_s_own_empty_copy_is_all_there_is(files):
    from navigator.widgets.editor.commands import ClipboardPaste
    seen = []

    def look(a):
        editor = editor_window(a).editor
        seen.append(editor.refusal(ClipboardPaste()))
        a.system_clipboard = False
        seen.append(editor.refusal(ClipboardPaste()))
        a.copy_to_clipboard("x")
        seen.append(editor.refusal(ClipboardPaste()))

    text_editor(files, b"abc\n", look)
    assert seen == ["", "The clipboard is empty", ""]


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_h_and_alt_h_hide_the_block_and_show_it_again(files):
    seen = []
    (files / "text.txt").write_bytes(b"abcdef\n")
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)

    def look(a):
        editor = editor_window(a).editor
        seen.append((editor.has_block, editor.marked, editor._block_columns(0)))

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  *[KeyEvent("right", shift=True)] * 2, look,
                  *chord("h"), look, KeyEvent("h", alt=True), look])
    assert seen == [(True, True, (0, 2)), (False, True, None), (True, True, (0, 2))]


def test_a_hidden_block_waits_out_the_block_commands_and_follows_edits(files):
    from navigator.widgets.editor.commands import Clear, CopyBlock

    _, editor = text_editor(files, b"abcdef\n", KeyEvent("right"),
                            *[KeyEvent("right", shift=True)] * 2, KeyEvent("h", alt=True),
                            KeyEvent("home"), *typed("xy"))
    assert not editor.enables(Clear()) and not editor.enables(CopyBlock())
    assert editor.block == (Pos(0, 3), Pos(0, 5))  # moved with the text typed before it


@pytest.mark.usefixtures("wordstar")
def test_marking_anew_shows_a_hidden_block(files):
    _, editor = text_editor(files, b"abcdef\n", *[KeyEvent("right", shift=True)] * 2,
                            KeyEvent("h", alt=True), KeyEvent("end"), *chord("k"))
    assert editor.has_block and editor.block_text == "abcdef"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_c_copies_the_block_to_the_cursor_and_marks_the_copy(files):
    _, editor = text_editor(files, b"abc\nxyz\n", *[KeyEvent("right", shift=True)] * 2,
                            KeyEvent("down"), KeyEvent("end"), *chord("c"))
    assert editor.document.encode() == b"abc\nxyzab\n"
    assert editor.block == (Pos(1, 3), Pos(1, 5))


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_v_moves_the_block_and_one_undo_puts_it_back(files):
    _, editor = text_editor(files, b"abc\nxyz\n", *[KeyEvent("right", shift=True)] * 2,
                            KeyEvent("down"), KeyEvent("end"), *chord("v"))
    assert editor.document.encode() == b"c\nxyzab\n"
    assert editor.block_text == "ab"
    _, editor = text_editor(files, b"abc\nxyz\n", *[KeyEvent("right", shift=True)] * 2,
                            KeyEvent("down"), KeyEvent("end"), *chord("v"),
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"abc\nxyz\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_v_inside_the_block_does_nothing(files):
    _, editor = text_editor(files, b"abcdef\n", *[KeyEvent("right", shift=True)] * 4,
                            KeyEvent("left"), KeyEvent("left"), *chord("v"))
    assert editor.document.encode() == b"abcdef\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_y_deletes_the_block(files):
    _, editor = text_editor(files, b"abcdef\n", *[KeyEvent("right", shift=True)] * 2, *chord("y"))
    assert editor.document.encode() == b"cdef\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_i_and_u_indent_and_unindent_the_blocks_lines(files):
    _, editor = text_editor(files, b"a\n b\nc\n", KeyEvent("down", shift=True),
                            KeyEvent("down", shift=True), *chord("i"))
    # The block ends at the start of line 2, which it does not touch.
    assert editor.document.encode() == b" a\n  b\nc\n"
    assert editor.block[0] == Pos(0, 0)
    _, editor = text_editor(files, b"\ta\n b\nc\n", KeyEvent("down", shift=True),
                            KeyEvent("down", shift=True), *chord("u"))
    assert editor.document.encode() == b"       a\nb\nc\n"


def test_tab_in_the_block_indents_it_and_shift_tab_unindents(files):
    _, editor = text_editor(files, b"a\n b\nc\n", KeyEvent("down", shift=True),
                            KeyEvent("down", shift=True), KeyEvent("tab"))
    # A tab stop's width each, where ^K I puts one blank.
    assert editor.document.encode() == b"        a\n         b\nc\n" and editor.block[0] == Pos(0, 0)
    # Up to a tab stop's width each: a whole tab, nine blanks less eight, the one blank there is.
    _, editor = text_editor(files, b"\ta\n         b\n c\nd\n", *[KeyEvent("down", shift=True)] * 3,
                            KeyEvent("tab", shift=True))
    assert editor.document.encode() == b"a\n b\nc\nd\n"


def test_tab_outside_the_block_is_a_tab(files):
    _, editor = text_editor(files, b"a\nb\n", KeyEvent("right", shift=True), KeyEvent("down"),
                            KeyEvent("tab"))
    assert editor.document.encode() == b"a\nb       \n" and editor.block_text == "a"


def test_shift_tab_with_no_block_unindents_the_cursors_line_by_a_tab_stop(files):
    _, editor = text_editor(files, b"x\n          a\n  b\n", KeyEvent("down"), KeyEvent("end"),
                            KeyEvent("tab", shift=True))
    assert editor.document.encode() == b"x\n  a\n  b\n" and (editor.line, editor.col) == (1, 3)
    # Fewer blanks than a stop: the ones there are, the cursor in them to the line's start.
    _, editor = text_editor(files, b"   a\n", KeyEvent("right"), KeyEvent("tab", shift=True))
    assert editor.document.encode() == b"a\n" and (editor.line, editor.col) == (0, 0)


def test_shift_tab_on_a_line_with_no_indent_does_nothing(files):
    # Not even end the typing run: one undo still takes back both halves.
    _, editor = text_editor(files, b"abc\n", KeyEvent("end"), *typed("de"), KeyEvent("tab", shift=True),
                            *typed("fg"), KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"abc\n" and (editor.line, editor.col) == (0, 3)
    _, editor = text_editor(files, b"abc\n", KeyEvent("right"), KeyEvent("tab", shift=True))
    assert editor.document.encode() == b"abc\n" and (editor.line, editor.col) == (0, 1)
    assert not editor.buffer.can_undo


def test_shift_tab_outside_the_block_unindents_the_cursors_line_and_keeps_the_block(files):
    _, editor = text_editor(files, b" a\n        b\n", KeyEvent("end", shift=True), KeyEvent("down"),
                            KeyEvent("tab", shift=True))
    assert editor.document.encode() == b" a\nb\n" and editor.block_text == " a"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_brackets_change_the_case_of_the_block(files):
    _, editor = text_editor(files, b"hello world\n", KeyEvent("end", shift=True), *chord("["))
    assert editor.document.encode() == b"HELLO WORLD\n"
    _, editor = text_editor(files, b"HELLO WORLD\n", KeyEvent("end", shift=True), *chord("]"))
    assert editor.document.encode() == b"hello world\n"
    _, editor = text_editor(files, b"hELLO wORLD\n", KeyEvent("end", shift=True), *chord("\\"))
    assert editor.document.encode() == b"Hello World\n"
    assert editor.block_text == "Hello World"


@pytest.mark.usefixtures("wordstar")
def test_a_block_case_change_takes_whole_words_and_keeps_the_widened_block(files):
    _, editor = text_editor(files, b"foo bar baz\n", KeyEvent("right"),
                            *[KeyEvent("right", shift=True)] * 4, *chord("["))
    assert editor.document.encode() == b"FOO BAR baz\n"
    assert editor.block == (Pos(0, 0), Pos(0, 7))
    # A block ending at a line's start does not reach into that line.
    _, editor = text_editor(files, b"ab cd\nef\n", KeyEvent("right"), KeyEvent("down", shift=True),
                            KeyEvent("home", shift=True), *chord("["))
    assert editor.document.encode() == b"AB CD\nef\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_i_puts_a_blank_at_column_0_of_every_line_empty_ones_too(files):
    _, editor = text_editor(files, b"a\n\nb\nc\n", *[KeyEvent("down", shift=True)] * 3, *chord("i"))
    assert editor.document.encode() == b" a\n \n b\nc\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_i_and_u_on_a_column_block_work_at_column_0(files):
    SETTINGS.editor.vertical_blocks = True
    _, editor = text_editor(files, b"ab\ncd\n", KeyEvent("right"), KeyEvent("right", shift=True),
                            KeyEvent("down", shift=True), *chord("i"))
    assert editor.document.encode() == b" ab\n cd\n"
    assert editor.rectangle == (0, 1, 1, 2)
    _, editor = text_editor(files, b" ab\n cd\n", KeyEvent("right"), KeyEvent("right", shift=True),
                            KeyEvent("down", shift=True), *chord("u"))
    assert editor.document.encode() == b"ab\ncd\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_u_does_nothing_unless_every_line_with_text_starts_with_a_blank(files):
    _, editor = text_editor(files, b" a\nb\n", *[KeyEvent("down", shift=True)] * 2, *chord("u"))
    assert editor.document.encode() == b" a\nb\n"
    assert not editor.buffer.can_undo
    _, editor = text_editor(files, b" a\n\n\tb\n", *[KeyEvent("down", shift=True)] * 3, *chord("u"))
    assert editor.document.encode() == b"a\n\n" + b" " * (editor.tab_size - 1) + b"b\n"


@pytest.mark.parametrize(("text", "keys", "at"), [
    (b"abcdef\nxy\nlonger line\n", [*[KeyEvent("right")] * 3, KeyEvent("pagedown", ctrl=True)], (3, 0)),
    (b"abcdef\nxyz12345", [*[KeyEvent("right")] * 3, KeyEvent("pagedown", ctrl=True)], (1, 3)),
    (b"abcdef\nxyz12345", [KeyEvent("down"), *[KeyEvent("right")] * 2, KeyEvent("pageup", ctrl=True)], (0, 2)),
])
def test_ctrl_pgup_and_pgdn_go_to_the_first_and_last_line_keeping_the_column(files, text, keys, at):
    _, editor = text_editor(files, text, *keys)
    assert (editor.line, editor.col) == at


def test_ctrl_shift_pgdn_marks_from_the_cursor(files):
    _, editor = text_editor(files, b"abcdef\nxyz12345", *[KeyEvent("right")] * 3,
                            KeyEvent("pagedown", ctrl=True, shift=True))
    assert editor.block == (Pos(0, 3), Pos(1, 3))


@pytest.mark.usefixtures("wordstar")
def test_ctrl_q_b_and_k_go_to_the_blocks_ends(files):
    _, editor = text_editor(files, b"abcdef\n", KeyEvent("right"),
                            *[KeyEvent("right", shift=True)] * 3, ctrl("q"), KeyEvent("b", "b"))
    assert editor.col == 1
    _, editor = text_editor(files, b"abcdef\n", KeyEvent("right"),
                            *[KeyEvent("right", shift=True)] * 3, KeyEvent("home"),
                            ctrl("q"), ctrl("k"))
    assert editor.col == 4


@pytest.mark.usefixtures("wordstar")
def test_ctrl_q_y_deletes_to_the_end_of_the_line(files):
    _, editor = text_editor(files, b"abcdef\n", KeyEvent("right"), KeyEvent("right"),
                            ctrl("q"), KeyEvent("y", "y"))
    assert editor.document.encode() == b"ab\n"


@pytest.mark.usefixtures("wordstar")
def test_column_blocks_take_the_k_commands_too(files):
    SETTINGS.editor.vertical_blocks = True
    _, editor = text_editor(files, b"abcd\nefgh\n", KeyEvent("right"), *chord("b"),
                            KeyEvent("down"), KeyEvent("right"), KeyEvent("right"), *chord("k"),
                            *chord("["))
    assert editor.rectangle == (0, 1, 1, 3)
    assert editor.document.encode() == b"ABCD\nEFGH\n"  # whole words, the corners kept
    _, editor = text_editor(files, b"abcd\nefgh\n", KeyEvent("right"),
                            KeyEvent("right", shift=True), KeyEvent("down", shift=True),
                            KeyEvent("end"), *chord("v"))
    # "b"/"f" out of columns 1-2, in again at the end of line 1: its column 4, less the
    # one column the block took out of it.  The text has no line 2, so one is added.
    assert editor.document.encode() == b"acd\neghb\n   f"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_q_d_and_t_insert_the_date_and_the_time(files, monkeypatch):
    import time as time_module

    fixed = time_module.strptime("2026-10-04 09:05:07", "%Y-%m-%d %H:%M:%S")
    monkeypatch.setattr("navigator.widgets.editor.file_editor.switches._now", lambda: fixed)
    _, editor = text_editor(files, b"ab\n", KeyEvent("right"), ctrl("q"), KeyEvent("d", "d"),
                            KeyEvent(" ", " "), ctrl("q"), ctrl("t"))
    assert editor.document.encode() == b"a04-10-2026 09:05:07b\n"
    assert editor.col == 20


@pytest.mark.usefixtures("wordstar")
def test_the_inserted_date_follows_country_support(files, monkeypatch):
    import time as time_module

    fixed = time_module.strptime("2026-10-04 09:05:07", "%Y-%m-%d %H:%M:%S")
    monkeypatch.setattr("navigator.widgets.editor.file_editor.switches._now", lambda: fixed)
    SETTINGS.country.date_format = "custom"
    SETTINGS.country.custom_date = "%d %b %Y"
    _, editor = text_editor(files, b"\n", ctrl("q"), KeyEvent("d", "d"))
    assert editor.document.encode() == time_module.strftime("%d %b %Y", fixed).encode() + b"\n"


@pytest.mark.usefixtures("wordstar")
def test_the_inserted_time_follows_country_support_s_hours(files, monkeypatch):
    import time as time_module

    fixed = time_module.strptime("2026-10-04 21:05:07", "%Y-%m-%d %H:%M:%S")
    monkeypatch.setattr("navigator.widgets.editor.file_editor.switches._now", lambda: fixed)
    SETTINGS.country.time_format = "12h"
    _, editor = text_editor(files, b"\n", ctrl("q"), ctrl("t"))
    assert editor.document.encode() == b"09:05:07pm\n"


@pytest.mark.usefixtures("wordstar")
def test_the_date_is_inserted_even_in_overwrite(files, monkeypatch):
    import time as time_module

    fixed = time_module.strptime("2026-10-04", "%Y-%m-%d")
    monkeypatch.setattr("navigator.widgets.editor.file_editor.switches._now", lambda: fixed)
    _, editor = text_editor(files, b"ab\n", KeyEvent("insert"), ctrl("q"), KeyEvent("d", "d"))
    assert editor.document.encode() == b"04-10-2026ab\n"


# -- ^K R and ^K W, through DN's file dialog ------------------------------------------------


def block_file(files, text: bytes, *keys, divisor="lf"):
    """*text* in an editor whose file manager shows *files*, then *keys*."""
    SETTINGS.editor.line_divisor = divisor
    return text_editor(files, text, *keys)


def answer(name):
    """Type *name* in the file dialog's name line, and OK."""
    return [lambda a: None, *typed(name), KeyEvent("enter"), SETTLED]


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_w_writes_the_block_with_the_line_divisor(files):
    block_file(files, b"one\r\ntwo\r\nthree\r\n", KeyEvent("down", shift=True),
               KeyEvent("down", shift=True), *chord("w"), *answer("part.txt"), IDLE, divisor="crlf")
    # DN's BlockWrite: the Editor setup's divisor, none after the last line.
    assert (files / "part.txt").read_bytes() == b"one\r\ntwo\r\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_w_asks_overwrite_append_or_cancel(files):
    (files / "part.txt").write_bytes(b"old")
    asked = []
    block_file(files, b"new\n", KeyEvent("end", shift=True), *chord("w"), *answer("part.txt"),
               lambda a: asked.append((a.modal.prompt, a.modal.no.text) if a.modal else None),
               KeyEvent("p", alt=True), IDLE)
    assert "already exists" in asked[0][0] and asked[0][1] == "A~p~pend"
    assert (files / "part.txt").read_bytes() == b"oldnew"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_w_overwrites_on_yes_and_keeps_a_read_only_file_read_only(files):
    target = files / "part.txt"
    target.write_bytes(b"old")
    target.chmod(0o444)
    block_file(files, b"new\n", KeyEvent("end", shift=True), *chord("w"), *answer("part.txt"),
               KeyEvent("y", alt=True), SETTLED,
               KeyEvent("enter"), IDLE)  # "Modify it anyway?" -- OK
    assert target.read_bytes() == b"new"
    assert target.stat().st_mode & 0o777 == 0o444


# -- F2 on a file marked read-only (``SaveFile``'s ``dlED_ModifyRO``) --------------------------------

as_root_only = pytest.mark.skipif(os.geteuid() == 0, reason="root writes past the mode bits")


def asked(seen):
    return lambda a: seen.append((a.modal.title, a.modal.prompt) if a.modal is not None else None)


@as_root_only
@pytest.mark.parametrize("ok", [True, False])
def test_f2_on_a_read_only_file_asks_modify_it_anyway(files, ok):
    target = files / "text.txt"
    seen = []
    app, editor = text_editor(files, b"old\n", *typed("x"), lambda a: target.chmod(0o444),
                              KeyEvent("f2"), SETTLED, asked(seen),
                              KeyEvent("enter" if ok else "escape"), IDLE)
    from navigator.widgets.editor.edit_window.edit_window import cut_path

    assert seen[0][0] == "Confirm" and "is marked as Read-Only" in seen[0][1]
    assert cut_path(str(target)) in seen[0][1]
    assert target.read_bytes() == (b"xold\n" if ok else b"old\n")
    assert target.stat().st_mode & 0o777 == 0o444
    assert editor.modified is not ok


def test_f2_on_a_writable_file_asks_nothing(files):
    seen = []
    text_editor(files, b"old\n", *typed("x"), KeyEvent("f2"), SETTLED, asked(seen), IDLE)
    assert seen == [None]
    assert (files / "text.txt").read_bytes() == b"xold\n"


@as_root_only
def test_a_read_only_file_with_another_link_is_written_in_place_and_stays_read_only(files):
    target = files / "text.txt"

    def link_and_lock(a):
        os.link(target, files / "other.txt")
        target.chmod(0o444)

    text_editor(files, b"old\n", link_and_lock, *typed("x"), KeyEvent("f2"), SETTLED,
                KeyEvent("enter"), IDLE)
    assert target.read_bytes() == (files / "other.txt").read_bytes() == b"xold\n"
    assert target.stat().st_mode & 0o777 == 0o444


@as_root_only
def test_cancel_on_modify_it_anyway_after_save_keeps_the_window_open(files):
    target = files / "text.txt"
    seen = []
    app, editor = text_editor(files, b"old\n", *typed("x"), lambda a: target.chmod(0o444),
                              KeyEvent("escape"), SETTLED,                  # was modified. Save?
                              KeyEvent("y", alt=True), SETTLED,             # Yes
                              asked(seen), KeyEvent("escape"), IDLE)        # Modify it anyway? Cancel
    assert seen[0][0] == "Confirm"
    assert editor_window(app) is not None and editor.modified
    assert target.read_bytes() == b"old\n"


@as_root_only
def test_ctrl_f2_asks_for_the_read_only_one_alone_and_saves_the_rest(files):
    (files / "one.txt").write_bytes(b"one\n")
    (files / "two.txt").write_bytes(b"two\n")
    (files / "two.txt").chmod(0o444)
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)
    seen = []

    def open_editor_on(name):
        def action(a):
            from navigator.lib.config.file_history import open_editor
            a.spawn(open_editor(a.shell.desktop, files / name))
        return action

    run_app(app, [open_editor_on("one.txt"), SETTLED, *typed("1"),
                  open_editor_on("two.txt"), SETTLED, *typed("2"),
                  KeyEvent("f2", ctrl=True), SETTLED, asked(seen), KeyEvent("escape"), IDLE,
                  asked(seen)])
    assert seen[0][0] == "Confirm" and "two.txt" in seen[0][1] and seen[1] is None
    assert (files / "one.txt").read_bytes() == b"1one\n"
    assert (files / "two.txt").read_bytes() == b"two\n"


def test_marked_read_only_is_the_owners_write_bit(tmp_path):
    from navigator.lib.editor.save import marked_read_only

    locked, open_ = tmp_path / "locked", tmp_path / "open"
    locked.write_text("x")
    open_.write_text("x")
    locked.chmod(0o444)
    open_.chmod(0o644)
    (tmp_path / "link").symlink_to(locked)
    assert marked_read_only(locked) and marked_read_only(tmp_path / "link")
    assert not marked_read_only(open_) and not marked_read_only(tmp_path / "missing")


def test_ctrl_k_w_waits_for_a_block(files):
    from navigator.widgets.editor.commands import BlockWrite

    app, _ = text_editor(files, b"abc\n")
    assert app.command_enabled(BlockWrite) is False


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_w_writes_a_column_block_line_by_line(files):
    SETTINGS.editor.vertical_blocks = True
    block_file(files, b"abcd\nefgh\n", KeyEvent("right"), *[KeyEvent("right", shift=True)] * 2,
               KeyEvent("down", shift=True), *chord("w"), *answer("cols.txt"), IDLE)
    assert (files / "cols.txt").read_bytes() == b"bc\nfg"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_r_reads_a_file_in_marks_it_and_ends_column_blocks(files):
    SETTINGS.editor.vertical_blocks = True
    (files / "piece.txt").write_bytes(b"X\nY")
    _, editor = block_file(files, b"ab\r\n", KeyEvent("right"), *chord("r"), *answer("piece.txt"))
    assert editor.document.encode() == b"aX\r\nYb\r\n"
    assert editor.vertical_blocks is False
    assert editor.block_text == "X\nY" and (editor.line, editor.col) == (0, 1)


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_r_says_a_name_in_no_directory_is_invalid(files):
    said = []
    _, editor = block_file(files, b"ab\n", *chord("r"), *answer("nowhere/x.txt"),
                           lambda a: said.append(a.modal.prompt if a.modal else None))
    assert said == ["Invalid file name."]
    assert editor.document.encode() == b"ab\n"


# -- ^K1-9 and ^Q1-9: markers --------------------------------------------------------------------


def lines(count: int) -> bytes:
    return b"".join(b"line %03d\n" % n for n in range(count))


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_digit_places_a_marker_and_ctrl_q_digit_returns_to_it(files):
    _, editor = text_editor(files, lines(10), KeyEvent("down"), KeyEvent("down"),
                            KeyEvent("right"), *chord("3"), ctrl("pagedown"),
                            ctrl("q"), KeyEvent("3", "3"))
    assert (editor.line, editor.col) == (2, 1)


@pytest.mark.usefixtures("wordstar")
def test_going_to_a_marker_centres_it(files):
    _, editor = text_editor(files, lines(200), *[KeyEvent("pagedown")] * 4, *chord("1"),
                            ctrl("pageup"), ctrl("q"), KeyEvent("1", "1"))
    assert editor.top == max(0, editor.line - editor.height // 2)
    assert editor.top > 0


@pytest.mark.usefixtures("wordstar")
def test_an_unset_marker_goes_nowhere(files):
    _, editor = text_editor(files, lines(10), KeyEvent("down"), ctrl("q"), KeyEvent("7", "7"))
    assert (editor.line, editor.col) == (1, 0)


@pytest.mark.usefixtures("wordstar")
def test_a_markers_digit_never_types(files):
    _, editor = text_editor(files, b"abc\n", *chord("5"), ctrl("q"), KeyEvent("5", "5"))
    assert editor.document.encode() == b"abc\n"


@pytest.mark.usefixtures("wordstar")
def test_markers_come_back_with_the_edit_history(files):
    (files / "text.txt").write_bytes(lines(10))
    SETTINGS.interface.store_editor_position = False  # the markers come back regardless
    app = navigator(files)
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  *[KeyEvent("down")] * 4, *chord("9"), KeyEvent("escape"), lambda a: None,
                  KeyEvent("f4"), IDLE, ctrl("q"), KeyEvent("9", "9"),
                  lambda a: seen.update(at=(editor_window(a).editor.line, editor_window(a).editor.col))])
    assert seen["at"] == (4, 0)
    from navigator.models.edit_record import EditRecord

    assert EditRecord.find(files / "text.txt").marks == ",,,,,,,,4:0"


# -- ^K S / Alt+T: sort block -----------------------------------------------------------------------


def column_marked(text: bytes, left: int, width: int, down: int):
    """Keys marking a column block from (0, *left*), *width* wide, *down* lines further."""
    return [*[KeyEvent("right")] * left, *[KeyEvent("right", shift=True)] * width,
            *[KeyEvent("down", shift=True)] * down]


def test_sort_orders_the_lines_by_the_blocks_columns(files):
    SETTINGS.editor.vertical_blocks = True
    text = b"x 3 c\ny 1 a\nz 2 b\nkeep\n"
    _, editor = text_editor(files, text, *column_marked(text, 2, 1, 2), KeyEvent("t", alt=True))
    assert editor.document.encode() == b"y 1 a\nz 2 b\nx 3 c\nkeep\n"
    assert editor.rectangle == (0, 2, 2, 3)


@pytest.mark.usefixtures("wordstar")
def test_sort_by_ctrl_k_s_keeps_each_places_line_ending_and_one_undo_restores(files):
    SETTINGS.editor.vertical_blocks = True
    text = b"b\r\na\nc"
    _, editor = text_editor(files, text, *column_marked(text, 0, 1, 2), *chord("s"))
    assert editor.document.encode() == b"a\r\nb\nc"
    _, editor = text_editor(files, text, *column_marked(text, 0, 1, 2), *chord("s"),
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == text


def test_sort_is_case_sensitive_and_stable(files):
    SETTINGS.editor.vertical_blocks = True
    text = b"b2\na1\nB3\nb4\n"
    _, editor = text_editor(files, text, *column_marked(text, 0, 1, 3), KeyEvent("t", alt=True))
    assert editor.document.encode() == b"B3\na1\nb2\nb4\n"


def test_sort_needs_a_column_block(files):
    said = []
    _, editor = text_editor(files, b"b\na\n", KeyEvent("down", shift=True), KeyEvent("t", alt=True),
                            lambda a: None, lambda a: said.append(a.modal.prompt if a.modal else None))
    assert said == ["Vertical blocks need for this operation"]
    assert editor.document.encode() == b"b\na\n"


# -- Alt+Ins: calculate sum ------------------------------------------------------------------------


def test_alt_ins_puts_the_column_blocks_sum_on_the_clipboard(files):
    SETTINGS.editor.vertical_blocks = True
    text = b"a  12.5 x\nb   0.1 y\nc  n/a  z\nd  -2   w\n"
    app, editor = text_editor(files, text, *column_marked(text, 2, 5, 3), KeyEvent("insert", alt=True))
    assert app.terminal.clipboard == [("10.6", False)]
    assert editor.document.encode() == text  # the text is left alone


def test_the_sum_is_exact_and_written_without_trailing_zeros():
    from navigator.widgets.editor.file_editor.helpers import block_sum

    assert block_sum(["0.1", "0.2"]) == "0.3"
    assert block_sum([" 1 000", "x", "-3"]) == "997"  # blanks removed, a word is nothing
    assert block_sum(["1e2", "2.50"]) == "102.5"
    assert block_sum([]) == "0"


def test_calculate_needs_a_column_block(files):
    said = []
    app, _ = text_editor(files, b"1\n2\n", KeyEvent("down", shift=True), KeyEvent("insert", alt=True),
                         lambda a: None, lambda a: said.append(a.modal.prompt if a.modal else None))
    assert said == ["Vertical blocks need for this operation"]
    assert app.terminal.clipboard == []


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_u_stays_unindent(files):
    from navigator.widgets.editor.commands import UnindentBlock
    from navigator.widgets.editor.file_editor import FileEditor
    from navkit.commands import key_table

    assert key_table(FileEditor)["ctrl+k u"] is UnindentBlock


# -- ^K P / Shift+F8: print block --------------------------------------------------------------------


@pytest.fixture
def spooler(monkeypatch):
    """``lp`` stood in for: what it was given, and what it answers."""
    import subprocess

    from navigator.lib.system import printing
    jobs = []
    answer = {"code": 0, "stderr": b""}

    real = subprocess.run

    def run(argv, input=None, **kwargs):
        if argv[0] == "git":  # a panel's git status, not a print job
            return real(argv, input=input, **kwargs)
        jobs.append((argv, input))
        return subprocess.CompletedProcess(argv, answer["code"], b"", answer["stderr"])

    monkeypatch.setattr(printing.shutil, "which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(printing.subprocess, "run", run)
    return jobs, answer


def test_shift_f8_asks_and_prints_the_block(files, spooler):
    jobs, _ = spooler
    asked = []
    text_editor(files, b"one\ntwo\nthree\n", KeyEvent("down", shift=True), KeyEvent("end", shift=True),
                KeyEvent("f8", shift=True), lambda a: None,
                lambda a: asked.append(a.modal.prompt if a.modal else None),
                KeyEvent("y", alt=True), lambda a: None, lambda a: None)
    assert asked == ["Print 2 lines?"]
    assert jobs == [(["lp"], b"one\ntwo\n")]


def test_ctrl_k_p_prints_and_no_prints_nothing(files, spooler):
    jobs, _ = spooler
    text_editor(files, b"one\ntwo\n", KeyEvent("end", shift=True), *chord("p"), lambda a: None,
                KeyEvent("n", alt=True), lambda a: None)
    assert jobs == []


def test_a_spooler_that_refuses_says_why(files, spooler):
    jobs, answer = spooler
    answer.update(code=1, stderr=b"lp: Error - No default destination.")
    said = []
    text_editor(files, b"one\n", KeyEvent("end", shift=True), KeyEvent("f8", shift=True), lambda a: None,
                KeyEvent("y", alt=True), lambda a: None, lambda a: None,
                lambda a: said.append(a.modal.prompt if a.modal else None))
    assert said == ["Cannot print: lp: Error - No default destination."]


def test_print_block_waits_for_a_block(files, spooler):
    from navigator.widgets.editor.commands import PrintBlock

    app, _ = text_editor(files, b"one\n")
    assert app.command_enabled(PrintBlock) is False


def test_lpr_stands_in_where_there_is_no_lp():
    from navigator.lib.system.printing import print_command

    assert print_command(lambda name: "/bin/lp" if name == "lp" else None) == ["lp"]
    assert print_command(lambda name: "/bin/lpr" if name == "lpr" else None) == ["lpr"]
    assert print_command(lambda name: None) is None


def test_f8_prints_the_whole_text_as_it_stands(files, spooler):
    jobs, _ = spooler
    asked = []
    text_editor(files, b"one\r\ntwo\r\n", KeyEvent("end"), *typed("!"),
                KeyEvent("f8"), lambda a: None,
                lambda a: asked.append(a.modal.prompt if a.modal else None),
                KeyEvent("y", alt=True), lambda a: None, lambda a: None)
    # The unsaved edit is printed; the line break at the end makes no third line.
    assert asked == ["Print 2 lines?"]
    assert jobs == [(["lp"], b"one!\ntwo\n")]


def test_f8_prints_a_cp1251_text_as_its_letters_and_asks_confirm(files, spooler, monkeypatch):
    jobs, _ = spooler
    monkeypatch.setattr(SETTINGS.editor, "fallback_encoding", "cp1251")
    asked = []
    _, editor = text_editor(files, "Привет\n".encode("cp1251"), KeyEvent("f8"), lambda a: None,
                            lambda a: asked.append(a.modal.title if a.modal else None),
                            KeyEvent("y", alt=True), lambda a: None, lambda a: None)
    assert editor.document.encoding == "cp1251"
    assert asked == ["Confirm"]
    # The text is Unicode already: the spooler gets UTF-8, not the file's bytes.
    assert jobs == [(["lp"], "Привет\n".encode("utf-8"))]


def test_print_file_is_the_one_command_the_manager_binds_too():
    from navigator.commands import PrintFile
    from navigator.widgets.manager import commands as manager_commands

    assert manager_commands.PrintFile is PrintFile


# -- Alt+Left/Right, ^Q[ / ^Q^]: the bracket pair --------------------------------------------------


def test_alt_right_on_an_opening_bracket_goes_to_its_close_across_lines(files):
    text = b"f(a, (b),\n  c) + x\n"
    _, editor = text_editor(files, text, KeyEvent("right"), KeyEvent("right", alt=True))
    assert (editor.line, editor.col) == (1, 3)


def test_a_closing_bracket_goes_back_to_its_opener(files):
    text = b"f(a, (b),\n  c) + x\n"
    _, editor = text_editor(files, text, KeyEvent("down"), *[KeyEvent("right")] * 3,
                            KeyEvent("left", alt=True))
    assert (editor.line, editor.col) == (0, 1)


@pytest.mark.usefixtures("wordstar")
def test_only_the_same_kind_of_bracket_counts(files):
    text = b"[ ( ] ) ]\n"
    _, editor = text_editor(files, text, ctrl("q"), KeyEvent("[", "["))
    assert (editor.line, editor.col) == (0, 4)


@pytest.mark.usefixtures("wordstar")
def test_ctrl_q_ctrl_close_bracket_is_the_same_command(files):
    text = b"{x}\n"
    _, editor = text_editor(files, text, ctrl("q"), KeyEvent("]", ctrl=True))
    assert (editor.line, editor.col) == (0, 2)


def test_no_bracket_or_no_pair_stays_put(files):
    _, editor = text_editor(files, b"ab(c\n", KeyEvent("right", alt=True))
    assert (editor.line, editor.col) == (0, 0)
    _, editor = text_editor(files, b"ab(c\n", KeyEvent("right"), KeyEvent("right"),
                            KeyEvent("right", alt=True))
    assert (editor.line, editor.col) == (0, 2)


# -- the info line's block indicator ---------------------------------------------------------------


def click_info(at):
    """A left click on the info line, *at(editor)* columns into it, through the screen."""
    from navkit.events import MouseClickEvent

    def action(app):
        window = editor_window(app)
        info = window.info
        ox, oy = info.offset()
        x, y = ox + info.x + at(window.editor), oy + info.y
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="press"))
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="release"))
    return action


def test_a_click_on_the_block_indicator_switches_column_blocks(files):
    # The info line's indicator is there while the option strip is not.
    SETTINGS.editor.show_options = False
    seen = []
    (files / "text.txt").write_bytes(b"abcdef\nghijkl\n")
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)

    def look(a):
        editor = editor_window(a).editor
        seen.append((editor.vertical_blocks, editor.rectangle))

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("right", shift=True), KeyEvent("down", shift=True),
                  click_info(lambda e: e.block_indicator()[0] + 1), lambda a: None, look])
    assert seen == [(True, (0, 0, 1, 1))]  # the stream block, read as a rectangle


@pytest.mark.parametrize("vertical", [False, True])
def test_the_block_indicator_stands_out_under_vertical_blocks(files, vertical):
    SETTINGS.editor.show_options = False
    SETTINGS.editor.vertical_blocks = vertical
    app = navigator(files)
    seen = {}

    def look(a):
        window = editor_window(a)
        info, editor = window.info, window.editor
        ox, oy = info.offset()
        start, end = editor.block_indicator()
        buffer = screen(a)
        seen["styles"] = [buffer.get(ox + info.x + x, oy + info.y)[1] for x in range(start, end)]
        seen["plain"] = buffer.get(ox + info.x, oy + info.y)[1]
        seen["lit"] = info.part_style("column_block")

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, look])
    expected = seen["lit"] if vertical else seen["plain"]
    assert seen["lit"] != seen["plain"]
    assert seen["styles"] == [expected] * 3


def test_a_click_elsewhere_on_the_info_line_does_nothing(files):
    seen = []
    (files / "text.txt").write_bytes(b"abc\n")
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  click_info(lambda e: 4), lambda a: None,
                  lambda a: seen.append((editor_window(a).editor.vertical_blocks,
                                         editor_window(a).zoomed))])
    assert seen == [(False, True)]


def test_the_indicator_is_found_however_long_the_code_before_it():
    from navigator.widgets.editor.file_editor import FileEditor

    SETTINGS.editor.show_options = False
    editor = FileEditor()
    editor.buffer.document.lines[0] = "中"  # a code past three digits
    editor.revision += 1
    start, end = editor.block_indicator()
    assert editor.info_text[start:end] in ("(↔)", "(-)")


# -- Alt+G: go to line ------------------------------------------------------------------------------


def test_alt_g_goes_to_the_line_typed_keeping_the_column(files):
    _, editor = text_editor(files, lines(30), KeyEvent("right"), KeyEvent("right"),
                            KeyEvent("g", alt=True), lambda a: None, *typed("17"),
                            KeyEvent("enter"), lambda a: None)
    assert (editor.line, editor.col) == (16, 2)


def test_a_line_past_the_end_is_the_last_and_nonsense_goes_nowhere(files):
    _, editor = text_editor(files, lines(5), KeyEvent("g", alt=True), lambda a: None,
                            *typed("999"), KeyEvent("enter"), lambda a: None)
    assert editor.line == len(editor.document) - 1
    for text in ("0", "-3", "x"):
        _, editor = text_editor(files, lines(5), KeyEvent("down"), KeyEvent("g", alt=True),
                                lambda a: None, *typed(text), KeyEvent("enter"), lambda a: None)
        assert editor.line == 1, text


def test_goto_line_opens_with_the_number_last_typed(files):
    from navigator.widgets.editor.goto_line_dialog import GotoLineDialog
    from navigator.widgets.editor.goto_line_dialog import goto_line_dialog as module

    module._last["text"] = "12"
    assert GotoLineDialog().number.value == "12"


def test_a_click_on_the_info_lines_place_asks_for_a_line(files):
    seen = []
    (files / "text.txt").write_bytes(lines(5))
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  click_info(lambda e: e.place_indicator()[0]), lambda a: None,
                  lambda a: seen.append(a.modal.title if a.modal else None)])
    assert seen == ["Goto Line"]


# -- Ctrl+P / the info line's code: the character table --------------------------------------------


@pytest.fixture
def chart_on(monkeypatch):
    """*ASCII Chart* opened on a code: the chart the ASCII glyph tier gets
    (tests/test_unicode_chart.py has the other tiers')."""
    from navkit.glyphs import GLYPHS_ASCII

    from navigator.widgets.shell import unicode_chart
    from navigator.widgets.shell.ascii_chart import ascii_chart as module

    real = unicode_chart.pick_character
    monkeypatch.setattr(unicode_chart, "pick_character", lambda app, glyphs: real(app, GLYPHS_ASCII))

    def start(code):
        monkeypatch.setitem(module._last, "code", code)
    return start


def test_ctrl_p_types_the_character_picked(files, chart_on):
    chart_on(65)
    _, editor = text_editor(files, b"xy\n", KeyEvent("right"), KeyEvent("p", ctrl=True),
                            lambda a: None, KeyEvent("right"), KeyEvent("enter"), lambda a: None)
    assert editor.document.encode() == b"xBy\n"


def test_a_box_drawing_character_goes_in_as_unicode(files, chart_on):
    chart_on(0xB3)
    _, editor = text_editor(files, b"a\n", KeyEvent("p", ctrl=True), lambda a: None,
                            KeyEvent("enter"), lambda a: None)
    assert editor.document.encode() == "│a\n".encode()


def test_a_click_on_the_info_lines_code_opens_the_chart(files, chart_on):
    seen = []
    (files / "text.txt").write_bytes(b"abc\n")
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  click_info(lambda e: e.code_indicator()[0] + 1), lambda a: None,
                  lambda a: seen.append(a.modal.title if a.modal else None)])
    assert seen == ["ASCII Chart"]


def test_the_code_indicator_is_the_bracketed_code():
    from navigator.widgets.editor.file_editor import FileEditor

    editor = FileEditor()
    start, end = editor.code_indicator()
    assert editor.info_text[start:end] == "[000]"


# -- F3 Open and Shift+F2 Save as --------------------------------------------------------------------


def test_f3_opens_another_file_into_the_window(files):
    (files / "other.txt").write_bytes(b"other text\n")
    seen = []
    app, editor = text_editor(files, b"first\n", KeyEvent("f3"), Until(lambda a: a.modal is not None),
                              lambda a: seen.append((a.modal.title, a.modal.pick.text) if a.modal else None),
                              *typed("other.txt"), KeyEvent("enter"), SETTLED)
    assert seen == [("Open a File", "~O~pen")]
    assert editor.path == files / "other.txt"
    assert editor.document.encode() == b"other text\n"
    assert editor_window(app).title == f"Edit - {files / 'other.txt'}"


def test_f3_open_takes_the_text_in_insert_mode_with_line_drawing_off(files):
    """``LoadFile``: ``InsertMode := On``, ``DrawMode := 0``."""
    (files / "other.txt").write_bytes(b"other text\n")
    seen = {}
    _, editor = text_editor(files, b"first\n", KeyEvent("insert"), KeyEvent("f4"),
                            lambda a: seen.update(before=(editor_window(a).editor.overwrite,
                                                          editor_window(a).editor.draw_mode)),
                            KeyEvent("f3"), Until(lambda a: a.modal is not None),
                            *typed("other.txt"), KeyEvent("enter"),
                            Until(lambda a: editor_window(a).editor.path == files / "other.txt"))
    assert seen["before"] == (True, 1)
    assert editor.overwrite is False and editor.draw_mode == 0


def test_f3_open_brings_the_file_s_record_back_a_departure(files):
    from navigator.models.edit_record import EditRecord

    (files / "other.txt").write_bytes(b"other text\n")

    def recorded(a):
        EditRecord.store(files / "other.txt", line=0, col=2, top=0, overwrite=True)

    _, editor = text_editor(files, b"first\n", recorded, KeyEvent("f3"), Until(lambda a: a.modal is not None),
                            *typed("other.txt"), KeyEvent("enter"),
                            Until(lambda a: editor_window(a).editor.path == files / "other.txt"))
    assert editor.overwrite is True


def test_f3_on_a_changed_text_asks_first_and_cancel_keeps_it(files):
    asked = []
    _, editor = text_editor(files, b"first\n", *typed("x"), KeyEvent("f3"), Until(lambda a: a.modal is not None),
                            lambda a: asked.append(a.modal.prompt if a.modal else None),
                            KeyEvent("escape"), lambda a: None)
    from navigator.widgets.editor.edit_window.edit_window import cut_path

    assert asked == [f"File {cut_path(str(files / 'text.txt'))} was modified. Save?"]
    assert editor.document.encode() == b"xfirst\n" and editor.path == files / "text.txt"


def test_a_file_that_will_not_open_is_said_and_the_text_stays(files):
    said = []
    _, editor = text_editor(files, b"first\n", KeyEvent("f3"), Until(lambda a: a.modal is not None),
                            *typed("missing.txt"), KeyEvent("enter"), SETTLED,
                            lambda a: said.append(a.modal.prompt if a.modal else None))
    assert said and said[0].startswith("Cannot open")
    assert editor.document.encode() == b"first\n"


def test_shift_f2_saves_under_a_new_name_and_the_window_takes_it(files):
    seen = []
    app, editor = text_editor(files, b"first\n", *typed("x"), KeyEvent("f2", shift=True), lambda a: None,
                              lambda a: seen.append(a.modal.title if a.modal else None),
                              *typed("copy.txt"), KeyEvent("enter"), IDLE)
    assert seen == ["Save File As"]
    assert (files / "copy.txt").read_bytes() == b"xfirst\n"
    assert (files / "text.txt").read_bytes() == b"first\n"  # the old file untouched
    assert editor.path == files / "copy.txt" and not editor.modified
    assert editor_window(app).title == f"Edit - {files / 'copy.txt'}"


def test_save_as_over_a_file_asks_yes_or_cancel_without_append(files):
    (files / "copy.txt").write_bytes(b"old")
    asked = []
    _, editor = text_editor(files, b"new\n", KeyEvent("f2", shift=True), lambda a: None,
                            *typed("copy.txt"), KeyEvent("enter"), lambda a: None,
                            lambda a: asked.append((a.modal.prompt, a.modal.no.text) if a.modal else None),
                            KeyEvent("escape"), IDLE)
    assert "OK to overwrite it?" in asked[0][0] and asked[0][1] == "Cancel"
    assert (files / "copy.txt").read_bytes() == b"old"
    assert editor.path == files / "text.txt"


# -- Ctrl+F2: save all ------------------------------------------------------------------------------


def test_ctrl_f2_saves_every_changed_editor_and_leaves_the_rest(files):
    (files / "one.txt").write_bytes(b"one\n")
    (files / "two.txt").write_bytes(b"two\n")
    (files / "three.txt").write_bytes(b"three\n")
    stamp = (files / "three.txt").stat().st_mtime_ns
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)

    def open_editor_on(name):
        def action(a):
            from navigator.lib.config.file_history import open_editor
            a.spawn(open_editor(a.shell.desktop, files / name))
        return action

    run_app(app, [open_editor_on("one.txt"), SETTLED, *typed("1"),
                  open_editor_on("two.txt"), SETTLED, *typed("2"),
                  open_editor_on("three.txt"), SETTLED,
                  KeyEvent("f2", ctrl=True), IDLE])
    assert (files / "one.txt").read_bytes() == b"1one\n"
    assert (files / "two.txt").read_bytes() == b"2two\n"
    assert (files / "three.txt").stat().st_mtime_ns == stamp  # unchanged, not rewritten


def test_ctrl_f2_in_an_editor_is_not_hide_right(files):
    seen = []
    app, _ = text_editor(files, b"abc\n", *typed("x"), KeyEvent("f2", ctrl=True), IDLE,
                         lambda a: seen.append(a.manager.hidden_side))
    assert seen == [None]
    assert (files / "text.txt").read_bytes() == b"xabc\n"


# -- F7 find, Ctrl+F7 replace, Shift+F7 again, Alt+F7 reversed ---------------------------------------


@pytest.fixture
def fresh_search(monkeypatch):
    """A search record of DN's defaults for each test, as a new session has."""
    from navigator.lib.editor import search

    data = search.SearchData()
    monkeypatch.setattr(search, "SEARCH", data)
    return data


def set_dialog(**changes):
    """An action setting the open dialog's controls: ``options=``, ``direction=``..."""
    def action(app):
        for name, value in changes.items():
            control = getattr(app.modal, name)
            control.value = value
            if hasattr(control, "sel"):
                control.sel = value
    return action


def modal_text(seen):
    return lambda a: seen.append(a.modal.prompt if a.modal else None)


TEXT = b"one cat\ntwo Cat\ncat three\n"


def test_f7_finds_from_the_start_and_lights_the_match(files, fresh_search):
    seen = {}
    _, editor = text_editor(files, TEXT, KeyEvent("down"), KeyEvent("f7"), lambda a: None,
                            *typed("cat"), KeyEvent("enter"), lambda a: None,
                            lambda a: seen.update(lit=editor_window(a).editor._found_columns(0)))
    assert (editor.line, editor.col) == (0, 7)
    assert seen["lit"] == (4, 7)


def test_the_find_dialog_opens_on_the_word_at_the_cursor(files, fresh_search):
    seen = []
    text_editor(files, TEXT, KeyEvent("right"), KeyEvent("f7"), lambda a: None,
                lambda a: seen.append(a.modal.text.value))
    assert seen == ["one"]


def test_the_find_and_replace_dialogs_open_on_a_block_within_one_line(files, fresh_search):
    marked = [KeyEvent("right")] + [KeyEvent("right", shift=True)] * 4  # "ne c"
    for key in (KeyEvent("f7"), KeyEvent("f7", ctrl=True)):
        seen = []
        text_editor(files, TEXT, *marked, key, lambda a: None,
                    lambda a: seen.append(a.modal.text.value))
        assert seen == ["ne c"]


def test_a_block_over_lines_leaves_the_word_at_the_cursor(files, fresh_search):
    seen = []
    text_editor(files, TEXT, KeyEvent("down", shift=True), KeyEvent("f7"), lambda a: None,
                lambda a: seen.append(a.modal.text.value))
    assert seen == ["two"]


def test_shift_f7_finds_the_next_and_alt_f7_the_one_before(files, fresh_search):
    _, editor = text_editor(files, TEXT, KeyEvent("f7"), lambda a: None, *typed("cat"),
                            KeyEvent("enter"), lambda a: None,
                            KeyEvent("f7", shift=True), lambda a: None,
                            KeyEvent("f7", shift=True), lambda a: None)
    assert (editor.line, editor.col) == (2, 3)  # "Cat" counted: no case
    _, editor = text_editor(files, TEXT, KeyEvent("f7"), lambda a: None, *typed("cat"),
                            KeyEvent("enter"), lambda a: None,
                            KeyEvent("f7", shift=True), lambda a: None,
                            KeyEvent("f7", alt=True), lambda a: None)
    assert (editor.line, editor.col) == (0, 4)


def test_ctrl_l_finds_the_next_as_shift_f7_does(files, fresh_search):
    # ``cmContSearch``: Shift+F7 on the status line, Ctrl+L in the editor's table.
    _, editor = text_editor(files, TEXT, KeyEvent("f7"), lambda a: None, *typed("cat"),
                            KeyEvent("enter"), lambda a: None,
                            KeyEvent("l", ctrl=True), lambda a: None,
                            KeyEvent("l", ctrl=True), lambda a: None)
    assert (editor.line, editor.col) == (2, 3)


def test_case_and_whole_words_and_backward(files, fresh_search):
    _, editor = text_editor(files, TEXT, KeyEvent("f7"), lambda a: None, *typed("Cat"),
                            set_dialog(options=1), KeyEvent("enter"), lambda a: None)
    assert (editor.line, editor.col) == (1, 7)
    _, editor = text_editor(files, TEXT, KeyEvent("f7"), lambda a: None, *typed("cat"),
                            set_dialog(direction=1), KeyEvent("enter"), lambda a: None)
    assert (editor.line, editor.col) == (2, 0)  # from the end, backward: the last


def test_nothing_found_says_so_and_the_cursor_stays(files, fresh_search):
    said = []
    _, editor = text_editor(files, TEXT, KeyEvent("down"), KeyEvent("f7"), lambda a: None,
                            *typed("dog"), KeyEvent("enter"), lambda a: None, modal_text(said))
    assert said == ["Search string not found"]
    assert (editor.line, editor.col) == (1, 0)


def test_selected_text_searches_only_the_block(files, fresh_search):
    _, editor = text_editor(files, TEXT, KeyEvent("down"), KeyEvent("down", shift=True),
                            KeyEvent("down", shift=True), KeyEvent("f7"), lambda a: None,
                            *typed("cat"), set_dialog(scope=1), KeyEvent("enter"), lambda a: None)
    assert (editor.line, editor.col) == (1, 7)


def test_replace_asks_and_yes_replaces_the_first_only(files, fresh_search):
    asked = []
    _, editor = text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                            *typed("cat"), KeyEvent("tab"), *typed("dog"), KeyEvent("enter"),
                            lambda a: None, modal_text(asked), KeyEvent("y", alt=True), lambda a: None)
    assert asked == ["Replace this occurence?"]
    assert editor.document.encode() == b"one dog\ntwo Cat\ncat three\n"


def test_the_replace_query_leaves_the_match_at_full_strength(files, fresh_search):
    seen = []

    def look(a):
        editor = editor_window(a).editor
        row = next(y for y in range(a._back.height)
                   if "one cat" in "".join(a._back.get(x, y)[0] or " " for x in range(a._back.width)))
        x = "".join(a._back.get(x, row)[0] or " " for x in range(a._back.width)).index("cat")
        seen.append((type(a.modal).__name__, a._back.get(x, row)[1], editor.part_style("selected")))

    def dimming(a):
        a.dim_modal = True

    text_editor(files, TEXT, dimming, KeyEvent("f7", ctrl=True), lambda a: None,
                *typed("cat"), KeyEvent("tab"), *typed("dog"), KeyEvent("enter"),
                lambda a: None, look)
    [(modal, cell, selected)] = seen
    assert modal == "ReplaceQuery"
    assert cell == selected and not cell.dim


def replace_cat_with_dog(a):
    """Fill *Replace* in: ``cat`` for ``dog``, whatever the last one left there."""
    a.modal.text.value, a.modal.new.value = "cat", "dog"


def test_change_all_with_all_replaces_everything_and_one_undo_takes_one_back(files, fresh_search):
    def change_all(a):
        a.spawn(a.modal.on_all_click(None))

    _, editor = text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                            replace_cat_with_dog, change_all, lambda a: None,
                            KeyEvent("a", alt=True), lambda a: None, lambda a: None)
    assert editor.document.encode() == b"one dog\ntwo dog\ndog three\n"
    _, editor = text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                            replace_cat_with_dog, change_all, lambda a: None,
                            KeyEvent("a", alt=True), lambda a: None, lambda a: None,
                            KeyEvent("enter"), lambda a: None,  # "2 replaces made": after All, unasked
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"one dog\ntwo dog\ncat three\n"


def test_change_all_without_prompting_counts_what_it_made(files, fresh_search):
    said = []

    def change_all(a):
        a.modal.options.value = 0  # no prompt on replace
        a.spawn(a.modal.on_all_click(None))

    _, editor = text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                            *typed("cat"), KeyEvent("tab"), *typed("dog"), change_all, lambda a: None,
                            lambda a: None, modal_text(said))
    assert said == ["3 replaces made"]
    assert editor.document.encode() == b"one dog\ntwo dog\ndog three\n"


def test_the_replace_query_is_dn_s_query_yes_no_all_cancel(files, fresh_search):
    seen = []

    def look(a):
        buttons = sorted((a.modal.pick, a.modal.skip, a.modal.every, a.modal.abandon), key=lambda b: b.x)
        seen.append((a.modal.title, [b.text for b in buttons]))

    text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                *typed("cat"), KeyEvent("tab"), *typed("dog"), KeyEvent("enter"), lambda a: None, look,
                KeyEvent("escape"), lambda a: None)
    assert seen == [("Query", ["~Y~es", "~N~o", "~A~ll", "Cancel"])]


def test_after_yes_then_all_only_the_matches_found_unasked_are_counted(files, fresh_search):
    said = []

    def change_all(a):
        a.spawn(a.modal.on_all_click(None))

    _, editor = text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                            replace_cat_with_dog, change_all, lambda a: None,
                            KeyEvent("y", alt=True), lambda a: None,
                            KeyEvent("a", alt=True), lambda a: None, lambda a: None, modal_text(said))
    assert editor.document.encode() == b"one dog\ntwo dog\ndog three\n"
    assert said == ["1 replace made"]  # the third: All was pressed on the second


def test_one_replacement_unasked_says_nothing(files, fresh_search):
    seen = []

    _, editor = text_editor(files, TEXT, KeyEvent("f7", ctrl=True), lambda a: None,
                            replace_cat_with_dog, lambda a: setattr(a.modal.options, "value", 0),
                            KeyEvent("enter"), lambda a: None, lambda a: None,
                            lambda a: seen.append(a.modal))
    assert editor.document.encode() == b"one dog\ntwo Cat\ncat three\n"
    assert seen == [None]


@pytest.mark.usefixtures("wordstar")
def test_ctrl_q_f_and_a_open_find_and_replace(files, fresh_search):
    seen = []
    text_editor(files, TEXT, ctrl("q"), KeyEvent("f", "f"), lambda a: None,
                lambda a: seen.append(a.modal.title), KeyEvent("escape"), lambda a: None,
                ctrl("q"), ctrl("a"), lambda a: None, lambda a: seen.append(a.modal.title))
    assert seen == ["Find", "Replace"]


# -- Alt+J/R/L/C: paragraph formatting ---------------------------------------------------------------


PARAGRAPH = b"aaa bbb\nccc  ddd eee\nfff\nnext\n"


def test_alt_j_justifies_the_block_as_one_paragraph(files):
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin, SETTINGS.editor.paragraph = 0, 12, 2
    _, editor = text_editor(files, PARAGRAPH, *[KeyEvent("down", shift=True)] * 3,
                            KeyEvent("j", alt=True))
    assert editor.document.encode() == b"  aaa    bbb\nccc  ddd eee\nfff\nnext\n"
    assert editor.block == (Pos(0, 0), Pos(3, 0)) and (editor.line, editor.col) == (0, 0)


def test_formatting_is_one_undo_step(files):
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 2, 40
    _, editor = text_editor(files, PARAGRAPH, *[KeyEvent("down", shift=True)] * 3,
                            KeyEvent("l", alt=True))
    assert editor.document.encode() == b"  aaa bbb ccc ddd eee fff\nnext\n"
    _, editor = text_editor(files, PARAGRAPH, *[KeyEvent("down", shift=True)] * 3,
                            KeyEvent("l", alt=True), KeyEvent("backspace", alt=True))
    assert editor.document.encode() == PARAGRAPH


@pytest.mark.usefixtures("wordstar")
def test_ctrl_b_r_is_right(files):
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 10
    _, editor = text_editor(files, b"ab cd\n", KeyEvent("end", shift=True), ctrl("b"),
                            KeyEvent("r", "r"))
    assert editor.document.encode() == b"     ab cd\n"


def test_a_column_block_formats_nothing(files):
    from navigator.widgets.editor.commands import FJustify

    SETTINGS.editor.vertical_blocks = True
    _, editor = text_editor(files, PARAGRAPH, KeyEvent("right", shift=True),
                            KeyEvent("down", shift=True))
    assert editor.enables(FJustify()) is False


# -- cmLJustify/cmLRight/cmLLeft/cmLCenter: the cursor's line alone ----------------------------------


def run_on_editor(command):
    return lambda a: a.spawn(a.run_command(command, editor_window(a).editor))


def test_the_line_commands_format_the_cursors_line_alone(files):
    from navigator.widgets.editor.commands import LCenter, LLeft, LRight

    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 20
    text = b"above\n   hello  \nbelow\n"
    results = {}
    for name, command in (("center", LCenter()), ("right", LRight()), ("left", LLeft())):
        _, editor = text_editor(files, text, KeyEvent("down"), run_on_editor(command), IDLE)
        results[name] = editor.document.lines
    # ``(LS - Length) div 2`` from the left margin; against the right one; trimmed to the left.
    assert results["center"] == ["above", " " * 7 + "hello", "below", ""]
    assert results["right"] == ["above", " " * 15 + "hello", "below", ""]
    assert results["left"] == ["above", "hello", "below", ""]


def test_line_justify_is_the_block_justify_of_that_one_line(files):
    from navigator.widgets.editor.commands import LJustify

    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin, SETTINGS.editor.paragraph = 0, 12, 2
    _, by_line = text_editor(files, PARAGRAPH, KeyEvent("down"), run_on_editor(LJustify()), IDLE)
    _, by_block = text_editor(files, PARAGRAPH, KeyEvent("down"), KeyEvent("down", shift=True),
                              KeyEvent("j", alt=True))
    assert by_line.document.lines == by_block.document.lines
    assert by_line.document.lines[0] == "aaa bbb" and by_line.document.lines[-2:] == ["next", ""]


def test_a_line_command_replaces_the_block_one_undo_takes_it_back_and_a_long_line_wraps(files):
    from navigator.widgets.editor.commands import LLeft

    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 8
    text = b"first\naaa bbb ccc ddd\nlast\n"
    _, editor = text_editor(files, text, KeyEvent("end", shift=True), KeyEvent("down"),
                            run_on_editor(LLeft()), IDLE)
    assert editor.document.lines == ["first", "aaa bbb", "ccc ddd", "last", ""]
    assert editor.block == (Pos(1, 0), Pos(3, 0))  # DN's ``Mark := line``, then what it became
    _, editor = text_editor(files, text, KeyEvent("down"), run_on_editor(LLeft()), IDLE,
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == text


def test_a_line_command_is_refused_under_column_blocks(files):
    from navigator.widgets.editor.commands import LCenter

    SETTINGS.editor.vertical_blocks = True
    app, editor = text_editor(files, b"  hi\n", run_on_editor(LCenter()), IDLE)
    assert editor.refusal(LCenter()) == "Line format works on line blocks"
    assert editor.document.encode() == b"  hi\n"


def test_format_margins_sets_this_editors_margins(files):
    seen = []

    def fill(a):
        a.modal.left.value, a.modal.right.value, a.modal.indent.value = "4", "30", "x"

    _, editor = text_editor(files, PARAGRAPH, lambda a: a.spawn(a.run_command(SetMarginsCommand())),
                            lambda a: None, lambda a: seen.append(a.modal.title), fill,
                            KeyEvent("enter"), lambda a: None)
    assert seen == ["Format Margins"]
    assert editor.margins == (4, 30, SETTINGS.editor.paragraph)  # "x" left the indent as it was


def SetMarginsCommand():
    from navigator.widgets.editor.commands import SetMargins

    return SetMargins()


# -- Auto wrap and Justify on wrap -----------------------------------------------------------------


def test_typing_past_the_margin_wraps_with_auto_wrap(files):
    SETTINGS.editor.autowrap = True
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 20
    _, editor = text_editor(files, b"the quick brown fox\n", KeyEvent("end"), *typed(" jumps"))
    assert editor.document.encode() == b"the quick brown fox\njumps\n"
    assert (editor.line, editor.col) == (1, 5)


def test_without_auto_wrap_the_line_just_grows(files):
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 20
    _, editor = text_editor(files, b"the quick brown fox\n", KeyEvent("end"), *typed(" jumps"))
    assert editor.document.encode() == b"the quick brown fox jumps\n"


def test_justify_on_wrap_widens_the_line_left_behind(files):
    SETTINGS.editor.autowrap = SETTINGS.editor.justify_on_wrap = True
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 20
    _, editor = text_editor(files, b"the quick brown fox\n", KeyEvent("end"), *typed(" jumps"))
    assert editor.document.encode() == b"the  quick brown fox\njumps\n"


def test_one_undo_takes_the_wrap_back_and_keeps_the_typing(files):
    SETTINGS.editor.autowrap = True
    SETTINGS.editor.left_margin, SETTINGS.editor.right_margin = 0, 20
    _, editor = text_editor(files, b"the quick brown fox\n", KeyEvent("end"), *typed(" j"),
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"the quick brown fox j\n"


def test_editor_options_switch_and_tick_both(files):
    from navigator.widgets.editor.commands import SwitchSave, SwitchWrap

    seen = []

    def look(a):
        editor = editor_window(a).editor
        seen.append((editor.checks(SwitchSave()), editor.checks(SwitchWrap())))

    text_editor(files, b"x\n", look,
                lambda a: a.spawn(editor_window(a).editor.on_switch_save(SwitchSave())), lambda a: None,
                lambda a: a.spawn(editor_window(a).editor.on_switch_wrap(SwitchWrap())), lambda a: None,
                look)
    assert seen == [(False, False), (True, True)]


# -- AutoBrackets ---------------------------------------------------------------------------------


def test_auto_brackets_types_the_pair_with_the_cursor_between(files):
    SETTINGS.editor.auto_brackets = True
    _, editor = text_editor(files, b"f\n", KeyEvent("end"), *typed("("), *typed("x"))
    assert editor.document.encode() == b"f(x)\n"
    _, editor = text_editor(files, b"a b\n", KeyEvent("right"), *typed("["), *typed("{"))
    # Before a blank, a pair; then before its own "]", which is no blank, "{" alone -- DN's rule.
    assert editor.document.encode() == b"a[{] b\n"


def test_before_a_word_or_in_overwrite_the_bracket_stays_single(files):
    SETTINGS.editor.auto_brackets = True
    _, editor = text_editor(files, b"word\n", *typed("("))
    assert editor.document.encode() == b"(word\n"
    _, editor = text_editor(files, b"ab\n", KeyEvent("insert"), *typed("("))
    assert editor.document.encode() == b"(b\n"


def test_without_auto_brackets_nothing_is_added(files):
    _, editor = text_editor(files, b"f\n", KeyEvent("end"), *typed("("))
    assert editor.document.encode() == b"f(\n"


def test_auto_brackets_switches_and_is_ticked(files):
    from navigator.widgets.editor.commands import SwitchBrackets

    seen = []
    text_editor(files, b"x\n", lambda a: seen.append(editor_window(a).editor.checks(SwitchBrackets())),
                lambda a: a.spawn(editor_window(a).editor.on_switch_brackets(SwitchBrackets())),
                lambda a: None,
                lambda a: seen.append(editor_window(a).editor.checks(SwitchBrackets())))
    assert seen == [False, True]


# -- DN's MakeEnter and MakeBack: the rest of autoindent --------------------------------------------


def at(line, col):
    """Keys putting the cursor on *line*, *col* from the top-left."""
    return [*[KeyEvent("down")] * line, *[KeyEvent("right")] * col]


def test_enter_inside_the_indent_gives_the_whole_lines_indent(files):
    _, editor = text_editor(files, b"    foo\n", *at(0, 2), KeyEvent("enter"))
    assert editor.document.encode() == b"\n    foo\n"
    assert (editor.line, editor.col) == (1, 4)


def test_enter_drops_the_moved_parts_blanks_and_the_lines_trailing_ones(files):
    _, editor = text_editor(files, b"    a   b   \n", *at(0, 5), KeyEvent("enter"))
    assert editor.document.encode() == b"    a\n    b\n"
    assert (editor.line, editor.col) == (1, 4)


def test_enter_trims_trailing_tabs_as_well_as_spaces(files):
    _, editor = text_editor(files, b"  a \t \tb\t \n", *at(0, 5), KeyEvent("enter"))
    assert editor.document.encode() == b"  a\n  b\n"
    assert (editor.line, editor.col) == (1, 2)


def test_without_autoindent_the_moved_part_keeps_its_blanks_and_the_cursor_starts_the_line(files):
    SETTINGS.editor.auto_indent = False
    _, editor = text_editor(files, b"  a  b\n", *at(0, 3), KeyEvent("enter"))
    assert editor.document.encode() == b"  a\n  b\n"
    assert (editor.line, editor.col) == (1, 0)


def test_enter_in_overwrite_goes_to_the_next_line_and_adds_one_at_the_end(files):
    # The edit history would bring overwrite back on the second open; Ins would undo it.
    SETTINGS.interface.track_editing = False
    _, editor = text_editor(files, b"ab\ncd", KeyEvent("insert"), KeyEvent("right"), KeyEvent("enter"))
    assert editor.document.encode() == b"ab\ncd" and (editor.line, editor.col) == (1, 0)
    _, editor = text_editor(files, b"ab\ncd", KeyEvent("insert"), KeyEvent("down"), KeyEvent("enter"))
    assert editor.document.encode() == b"ab\ncd\n" and (editor.line, editor.col) == (2, 0)


def test_backspace_mid_indent_deletes_one_blank(files):
    _, editor = text_editor(files, b"a\n    b\n", *at(1, 2), KeyEvent("backspace"))
    assert editor.document.encode() == b"a\n   b\n" and editor.col == 1


def test_backspace_with_no_shallower_line_above_or_on_the_first_line_is_plain(files):
    _, editor = text_editor(files, b"    a\n    b\n", *at(1, 4), KeyEvent("backspace"))
    assert editor.document.encode() == b"    a\n   b\n"
    _, editor = text_editor(files, b"    a\n", *at(0, 4), KeyEvent("backspace"))
    assert editor.document.encode() == b"   a\n"


def test_the_indent_backspace_leaves_is_written_in_spaces(files):
    _, editor = text_editor(files, b"  x\n\t\tb\n", KeyEvent("down"), KeyEvent("end"), KeyEvent("home"),
                            KeyEvent("right"), KeyEvent("right"), KeyEvent("backspace"))
    assert editor.document.encode() == b"  x\n  b\n" and editor.col == 2


def test_autoindent_and_backspace_indents_switch_and_are_ticked(files):
    from navigator.widgets.editor.commands import SwitchBack, SwitchIndent

    seen = []

    def look(a):
        editor = editor_window(a).editor
        seen.append((editor.checks(SwitchIndent()), editor.checks(SwitchBack())))

    text_editor(files, b"x\n", look,
                lambda a: a.spawn(editor_window(a).editor.on_switch_indent(SwitchIndent())), lambda a: None,
                lambda a: a.spawn(editor_window(a).editor.on_switch_back(SwitchBack())), lambda a: None,
                look)
    assert seen == [(True, True), (False, False)]


def test_enter_after_enter_keeps_the_indent(files):
    _, editor = text_editor(files, b"    foo\n", KeyEvent("end"), KeyEvent("enter"), KeyEvent("enter"),
                            KeyEvent("enter"))
    assert editor.document.encode() == b"    foo\n\n\n\n"
    assert (editor.line, editor.col) == (3, 4)


def test_without_autoindent_enter_after_enter_stays_at_the_start(files):
    SETTINGS.editor.auto_indent = False
    _, editor = text_editor(files, b"    foo\n", KeyEvent("end"), KeyEvent("enter"), KeyEvent("enter"))
    assert editor.document.encode() == b"    foo\n\n\n"
    assert (editor.line, editor.col) == (2, 0)


def test_enter_on_a_blank_line_follows_the_cursor(files):
    _, editor = text_editor(files, b"    foo\n      \nbar\n", *at(1, 2), KeyEvent("enter"))
    assert editor.document.encode() == b"    foo\n\n\nbar\n"
    assert (editor.line, editor.col) == (2, 2)


def test_enter_on_a_blank_line_keeps_its_tabs_up_to_the_cursor(files):
    _, editor = text_editor(files, b"\t\t\n", KeyEvent("end"), KeyEvent("enter"))
    assert editor.document.encode() == b"\n\n"
    assert (editor.line, editor.col) == (1, 16)


# -- F6: duplicate line -------------------------------------------------------------------------------


def test_f6_puts_a_copy_of_the_line_under_it_and_the_cursor_stays(files):
    _, editor = text_editor(files, b"one\r\ntwo\r\n", KeyEvent("right"), KeyEvent("f6"))
    assert editor.document.encode() == b"one\r\none\r\ntwo\r\n"
    assert (editor.line, editor.col) == (0, 1)


def test_the_last_line_without_an_ending_is_copied_too_and_undo_takes_it_back(files):
    _, editor = text_editor(files, b"a\nlast", KeyEvent("down"), KeyEvent("f6"))
    assert editor.document.encode() == b"a\nlast\nlast"
    _, editor = text_editor(files, b"a\nlast", KeyEvent("down"), KeyEvent("f6"),
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"a\nlast"


# -- the word's and the line's case ----------------------------------------------------------------


def test_ctrl_bracket_keys_change_the_case_of_the_word_at_the_cursor(files):
    _, editor = text_editor(files, b"one two.three\n", *at(0, 5), KeyEvent("[", ctrl=True))
    assert editor.document.encode() == b"one TWO.three\n" and (editor.line, editor.col) == (0, 5)
    _, editor = text_editor(files, b"ONE TWO\n", KeyEvent("]", ctrl=True))
    assert editor.document.encode() == b"one TWO\n"
    _, editor = text_editor(files, b"oNE two\n", KeyEvent("\\", ctrl=True))
    assert editor.document.encode() == b"One two\n"


def test_the_word_just_behind_the_cursor_counts(files):
    _, editor = text_editor(files, b"abc def\n", *at(0, 3), KeyEvent("/", alt=True))
    assert editor.document.encode() == b"Abc def\n"


def test_with_shift_or_the_line_command_the_whole_line_changes_and_loses_its_trailing_blanks(files):
    _, editor = text_editor(files, b"abc def  \n", KeyEvent("[", ctrl=True, shift=True))
    assert editor.document.encode() == b"ABC DEF\n"


@pytest.mark.parametrize("key", [KeyEvent("?", "?", alt=True), KeyEvent("/", alt=True, shift=True)])
def test_alt_shift_slash_capitalizes_the_whole_line(files, key):
    # ``kbAltSlash`` with Shift: ``CapString``, however the terminal sends it.
    _, editor = text_editor(files, b"abc def\n", *at(0, 3), key)
    assert editor.document.encode() == b"Abc Def\n"


@pytest.mark.usefixtures("wordstar")
@pytest.mark.parametrize("key, expected", [("[", b"ABC DEF\n"), ("]", b"abc def\n"), ("\\", b"Abc Def\n")])
def test_ctrl_k_then_the_ctrl_bracket_keys_change_the_blocks_case(files, key, expected):
    _, editor = text_editor(files, b"aBC dEF\n", KeyEvent("end", shift=True), *chord(KeyEvent(key, ctrl=True)))
    assert editor.document.encode() == expected


def bar_state(a):
    """The bar's highlighted entry, and whether a box is dropped from it."""
    session = a.shell.menu.session
    return a.shell.menu.entries()[a.shell.menu.current], bool(session is not None and session.boxes)


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_ctrl_q_opens_the_menu_as_f10_does(files):
    seen = []
    text_editor(files, b"abc\n", *chord(ctrl("q")), lambda a: seen.append(bar_state(a) + (editor_window(a),)))
    entry, dropped, window = seen[0]
    assert entry is window.edit_menu and dropped


def test_f10_in_the_editor_drops_the_editor_menu(files):
    # DN's editor window had ``dlgEditorMenu`` as a bar of its own, which
    # ``cmMenu`` reached first.
    seen = []
    text_editor(files, b"abc\n", KeyEvent("f10"), lambda a: seen.append(bar_state(a) + (editor_window(a),)))
    entry, dropped, window = seen[0]
    assert entry is window.edit_menu and dropped


def test_file_main_menu_goes_to_the_bars_first_entry(files):
    seen = []
    text_editor(files, b"abc\n", chosen("File", "Main menu"), lambda a: None,
                lambda a: seen.append((a.shell.menu.current, bar_state(a)[1])))
    assert seen == [(0, False)]


def test_a_blank_line_or_no_word_changes_nothing(files):
    _, editor = text_editor(files, b"   \n", KeyEvent("[", ctrl=True))
    assert editor.document.encode() == b"   \n" and not editor.modified
    _, editor = text_editor(files, b"(x)\n", KeyEvent("[", ctrl=True))
    assert editor.document.encode() == b"(x)\n"


def test_one_undo_takes_the_change_back(files):
    _, editor = text_editor(files, b"abc\n", KeyEvent("[", ctrl=True), KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"abc\n"


# -- Optimal fill ----------------------------------------------------------------------------------


def test_optimal_fill_makes_blanks_reaching_a_tab_stop_tabs():
    from navigator.lib.editor.columns import optimal_fill

    assert optimal_fill("        x") == "\tx"
    assert optimal_fill("  a     b") == "  a\tb"
    assert optimal_fill("abc d   e") == "abc d\te"     # one blank ending a chunk stays
    assert optimal_fill("   ") == "   "               # a chunk the line ends inside stays
    assert optimal_fill("a\t  b        c") == "a\t  b\t   c"


def test_f2_with_optimal_fill_writes_tabs_and_the_text_keeps_its_blanks(files):
    SETTINGS.editor.optimal_fill = True
    _, editor = text_editor(files, b"        x\n", KeyEvent("end"), *typed("!"), lambda a: None,
                            KeyEvent("f2"), IDLE)
    assert (files / "text.txt").read_bytes() == b"\tx!\n"
    assert editor.document.lines[0] == "        x!" and not editor.modified


def test_f2_with_create_backup_keeps_the_old_file_and_save_as_does_not(files):
    SETTINGS.editor.create_backup = True
    (files / "copy.txt").write_bytes(b"old copy")
    text_editor(files, b"first\n", *typed("x"), KeyEvent("f2"), IDLE,
                KeyEvent("f2", shift=True), lambda a: None, *typed("copy.txt"), KeyEvent("enter"),
                lambda a: None, KeyEvent("y", alt=True), IDLE)
    assert (files / "text.txt.bak").read_bytes() == b"first\n"
    assert (files / "text.txt").read_bytes() == b"xfirst\n"
    assert (files / "copy.txt").read_bytes() == b"xfirst\n"
    assert not (files / "copy.txt.bak").exists()


# -- Lock edited files ---------------------------------------------------------------


@pytest.fixture
def locks():
    """Another program's locks, as a descriptor of their own; all let go after."""
    import fcntl

    from navigator.lib.editor import lock

    held = []

    def hold(path):
        descriptor = os.open(path, os.O_RDONLY)
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        held.append(descriptor)
        return descriptor

    yield hold
    for descriptor in held:
        os.close(descriptor)
    for descriptor, _ in list(lock._held.values()):
        os.close(descriptor)
    lock._held.clear()


def lockable(path) -> bool:
    """Whether another program could take *path*'s lock now."""
    import fcntl

    descriptor = os.open(path, os.O_RDONLY)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except BlockingIOError:
        return False
    finally:
        os.close(descriptor)


def test_a_lock_is_shared_within_the_program_and_the_last_release_frees_it(tmp_path, locks):
    from navigator.lib.editor import lock

    path = tmp_path / "a.txt"
    path.write_bytes(b"x")
    first, second = lock.take(path), lock.take(path)
    assert first == second and not lockable(path)
    assert not lock.locked_elsewhere(path)  # ours: a write of our own goes ahead
    lock.release(first)
    assert not lockable(path)
    lock.release(second)
    assert lockable(path)
    assert lock.take(tmp_path / "missing") is None


def test_a_file_another_program_holds_is_not_written(tmp_path, locks):
    from navigator.lib.editor import lock

    path = tmp_path / "a.txt"
    path.write_bytes(b"old")
    locks(path)
    assert lock.take(path) is None and lock.locked_elsewhere(path)
    with pytest.raises(OSError, match="locked by another program"):
        write_file(path, b"new")
    assert path.read_bytes() == b"old"


def test_with_lock_file_the_editor_holds_its_file_across_saves_until_closed(files, locks):
    SETTINGS.editor.lock_file = True
    seen = {}
    path = files / "text.txt"
    path.write_bytes(b"first\n")
    run_app(navigator(files), [
        KeyEvent("end"), KeyEvent("f4"), IDLE, lambda a: seen.update(opened=lockable(path)),
        *typed("x"), KeyEvent("f2"), IDLE,
        lambda a: seen.update(saved=lockable(path)),
        KeyEvent("escape"), lambda a: None, lambda a: seen.update(closed=lockable(path)),
    ])
    assert path.read_bytes() == b"xfirst\n"
    assert seen == {"opened": False, "saved": False, "closed": True}


def test_without_lock_file_the_editor_holds_nothing(files, locks):
    seen = []
    text_editor(files, b"first\n", lambda a: seen.append(lockable(files / "text.txt")))
    assert seen == [True]


def test_f2_on_a_file_another_program_holds_says_so_and_keeps_the_text_changed(files, locks):
    said = []
    (files / "text.txt").write_bytes(b"first\n")
    locks(files / "text.txt")
    _, editor = text_editor(files, b"first\n", *typed("x"), KeyEvent("f2"),
                            Until(lambda a: a.modal is not None),
                            lambda a: said.append(a.modal.prompt if a.modal else None))
    assert said[0] and "locked by another program" in said[0]
    assert (files / "text.txt").read_bytes() == b"first\n" and editor.modified


def test_f2_without_create_backup_makes_none(files):
    text_editor(files, b"first\n", *typed("x"), KeyEvent("f2"), IDLE)
    assert not (files / "text.txt.bak").exists()


def test_without_optimal_fill_the_blanks_are_written_as_they_are(files):
    _, editor = text_editor(files, b"        x\n", KeyEvent("end"), *typed("!"), lambda a: None,
                            KeyEvent("f2"), IDLE)
    assert (files / "text.txt").read_bytes() == b"        x!\n"


@pytest.mark.usefixtures("wordstar")
def test_ctrl_k_w_writes_the_block_filled_too(files):
    SETTINGS.editor.optimal_fill = True
    block_file(files, b"        a\n", KeyEvent("end", shift=True), *chord("w"), *answer("part.txt"), IDLE)
    assert (files / "part.txt").read_bytes() == b"\ta"


def test_optimal_fill_switches_and_is_ticked(files):
    from navigator.widgets.editor.commands import SwitchFill

    seen = []
    text_editor(files, b"x\n", lambda a: seen.append(editor_window(a).editor.checks(SwitchFill())),
                lambda a: a.spawn(editor_window(a).editor.on_switch_fill(SwitchFill())), lambda a: None,
                lambda a: seen.append(editor_window(a).editor.checks(SwitchFill())))
    assert seen == [False, True]


# -- Current line and column highlight -------------------------------------------------------------


def editor_cells(files, text, *keys):
    """The editor after *keys*, and a reader of its painted cell at (row, column) of its own."""
    (files / "text.txt").write_bytes(text)
    SETTINGS.interface.store_editor_position = False
    app = navigator(files)
    seen = {}

    def look(a):
        buffer = screen(a)
        editor = editor_window(a).editor
        ox, oy = editor.offset()
        seen["editor"] = editor
        seen["cell"] = lambda row, col: buffer.get(ox + editor.x + col, oy + editor.y + row)

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *keys, look])
    return seen["editor"], seen["cell"]


def test_the_current_line_is_painted_in_its_own_colour(files):
    SETTINGS.editor.highlight_line = True
    editor, cell = editor_cells(files, b"one\ntwo\n", KeyEvent("down"))
    lit = editor.part_style("current_line")
    assert cell(1, 0) == ("t", lit) and cell(1, 10)[1] == lit   # past the text too
    assert cell(0, 0) == ("o", editor.style)


def test_a_block_on_the_current_line_takes_current_line_selected(files):
    SETTINGS.editor.highlight_line = True
    editor, cell = editor_cells(files, b"one\n", KeyEvent("right", shift=True))
    assert cell(0, 0)[1] == editor.part_style("current_line_selected")


def test_the_current_column_is_lit_on_every_row(files):
    SETTINGS.editor.highlight_column = True
    editor, cell = editor_cells(files, b"one\ntwo\n", KeyEvent("right"))
    lit = editor.part_style("current_column")
    assert cell(0, 1) == ("n", lit) and cell(1, 1) == ("w", lit)
    assert cell(5, 1)[1] == lit                                   # a row past the text
    assert cell(0, 0)[1] == editor.style


def test_neither_is_lit_by_default(files):
    editor, cell = editor_cells(files, b"one\n")
    assert cell(0, 0)[1] == editor.style


def test_both_switch_and_are_ticked(files):
    from navigator.widgets.editor.commands import SwitchHiColumn, SwitchHiLine

    seen = []

    def look(a):
        editor = editor_window(a).editor
        seen.append((editor.checks(SwitchHiLine()), editor.checks(SwitchHiColumn())))

    text_editor(files, b"x\n", look,
                lambda a: a.spawn(editor_window(a).editor.on_switch_hi_line(SwitchHiLine())),
                lambda a: None,
                lambda a: a.spawn(editor_window(a).editor.on_switch_hi_column(SwitchHiColumn())),
                lambda a: None, look)
    assert seen == [(False, False), (True, True)]


# -- the option strip and hidden characters ---------------------------------------------------


def strip_span(window, command):
    """The option strip's ``(start, end, item, label)`` for *command*."""
    return next(span for span in window.options.spans if span[2].command is command)


def click_option(command, window_of=None):
    """A left click on the option strip's item for *command*, through the screen."""
    from navkit.events import MouseClickEvent

    def action(app):
        window = (window_of or editor_window)(app)
        strip = window.options
        start, _end, _item, _label = strip_span(window, command)
        ox, oy = strip.offset()
        x, y = ox + strip.x + start, oy + strip.y
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="press"))
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="release"))
    return action


def strip_look(app, command, window_of=None):
    """The style the option strip paints *command*'s item in, read off the screen."""
    window = (window_of or editor_window)(app)
    strip = window.options
    buffer = screen(app)
    start, _end, _item, _label = strip_span(window, command)
    ox, oy = strip.offset()
    return buffer.get(ox + strip.x + start, oy + strip.y)[1]


def test_the_option_strip_sits_on_the_bottom_frame_before_the_corner(files):
    from navigator.widgets.editor.commands import ChooseFileType, SwitchBlock, SwitchInsert

    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE])
    window = editor_window(app)
    strip, hbar = window.options, window.hbar
    assert strip.visible and strip.y == window.height - 1
    assert strip.x + strip.width == window.width - 3
    assert hbar.x + hbar.width == strip.x - 1
    assert [span[2].command for span in strip.spans][:2] == [SwitchInsert, SwitchBlock]
    assert strip.spans[-1][2].command is ChooseFileType


@pytest.mark.parametrize("tier, expected", [
    (1, ["Ins", "-", "Indent", "Wrap", "Brk", "Hi", "Show", "plain"]),
    (2, ["⌶", "↔", "⇥", "↩", "()", "§", "¶", "plain"]),
])
def test_the_strip_spells_each_option_for_the_glyph_tier(files, tier, expected):
    from dataclasses import replace

    from navkit.capabilities import FULL

    # Wide enough for every item: at 80 columns the ascii words no longer fit
    # beside the line-ending and encoding markers, and the file type goes first.
    app = Navigator(files, files, terminal=FakeTerminal(90, 24, info=replace(FULL, glyphs=tier)))
    # The file type is "auto" until the lexing thread has said: wait for its answer.
    run_app(app, [KeyEvent("end"), KeyEvent("f4"),
                  Until(lambda a: editor_window(a) is not None and editor_window(a).editor.lexer_name is not None),
                  IDLE])
    labels = [span[3] for span in editor_window(app).options.spans]
    assert labels == expected


def test_every_strip_symbol_is_one_cell_wide():
    from navkit.screen import char_width
    from navigator.lib.viewer import HIDDEN_MARKS
    from navigator.widgets.editor import option_items

    symbols = [option_items.STREAM_BLOCKS, option_items.COLUMN_BLOCKS, option_items.INSERT, option_items.INDENT, option_items.WRAP, option_items.BRACKETS,
               option_items.HIGHLIGHT, option_items.HIDDEN]
    for unicode, nerd in symbols:
        assert all(char_width(char) == 1 for char in unicode + nerd)
    assert all(char_width(mark) == 1 for pair in HIDDEN_MARKS.values() for mark in pair)


def test_an_option_switched_by_key_or_menu_lights_on_the_strip(files):
    from navigator.widgets.editor.commands import SwitchInsert, SwitchSave

    app = navigator(files)
    seen = {}

    def look(name):
        def action(a):
            strip = editor_window(a).options
            seen[name] = (strip_look(a, SwitchInsert), strip_look(a, SwitchSave),
                          strip.part_style("item"), strip.part_style("item", checked=True))
        return action

    def wrap_by_menu(a):
        a.spawn(editor_window(a).editor.emit(SwitchSave()))

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, look("before"),
                  KeyEvent("insert"), wrap_by_menu, lambda a: None, look("after")])
    insert, wrap, plain, lit = seen["before"]
    assert lit != plain and insert == plain and wrap == plain
    insert, wrap, plain, lit = seen["after"]
    assert insert == lit and wrap == lit


def test_a_click_on_the_strip_switches_the_option_and_leaves_the_window(files):
    from navigator.widgets.editor.commands import SwitchIndent, SwitchInsert

    app = navigator(files)
    seen = {}

    def before(a):
        window = editor_window(a)
        seen["rect"] = (window.x, window.y, window.width, window.height)
        seen["indent"] = window.editor.auto_indent

    # F4 reads the file on a thread: the window comes when it is read.
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), Until(lambda a: editor_window(a) is not None), before,
                  click_option(SwitchIndent), click_option(SwitchInsert), lambda a: None])
    window = editor_window(app)
    assert window.editor.auto_indent is not seen["indent"]
    assert window.editor.overwrite
    assert (window.x, window.y, window.width, window.height) == seen["rect"]


def test_the_strip_names_the_lexer_and_a_click_offers_file_types(tmp_path, quiet_console):
    from navml.widgets.menu.popup_menu import PopupMenu
    from navigator.widgets.editor.commands import ChooseFileType

    (tmp_path / "dir").mkdir()
    (tmp_path / "script.py").write_text("import os\n")
    app = navigator(tmp_path)
    seen = {}
    # The lexer is found on a thread IDLE does not wait for: wait for its answer.
    lexed = Until(lambda a: editor_window(a) is not None and editor_window(a).editor.lexer_name is not None)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), lexed,
                  lambda a: seen.update(label=strip_span(editor_window(a), ChooseFileType)[3]),
                  click_option(ChooseFileType), lambda a: None,
                  lambda a: seen.update(popup=isinstance(a.modal, PopupMenu),
                                        title=getattr(getattr(a.modal, "box", None), "title", None)),
                  KeyEvent("escape")])
    assert seen["label"].endswith("python")
    assert seen["popup"] and seen["title"] == "File type"


@pytest.mark.parametrize("file_type, extension", [("", "py"), ("rust", "rs"), ("bash", "sh"), ("java", "java"), ("kotlin", "kt"),
    ("ruby", "rb"), ("sql", "sql"), ("none", "txt")])
def test_the_strip_s_file_type_icon_follows_the_chosen_type(tmp_path, quiet_console, file_type, extension):
    from dataclasses import replace

    from navkit.capabilities import FULL
    from navigator.lib.appearance import icons
    from navigator.widgets.editor.commands import ChooseFileType

    (tmp_path / "dir").mkdir()
    (tmp_path / "script.py").write_text("import os\n")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24, info=replace(FULL, glyphs=3)))
    seen = {}

    def choose(a):
        editor_window(a).editor.file_type = file_type

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, choose, lambda a: None,
                  lambda a: seen.update(label=strip_span(editor_window(a), ChooseFileType)[3])])
    assert seen["label"].startswith(icons.BY_EXTENSION[extension] + " ")


def test_the_file_type_menu_wears_icons_once_the_window_is_on_a_nerd_desktop(tmp_path, quiet_console):
    from dataclasses import replace

    from navkit.capabilities import FULL
    from navigator.lib.appearance import icons
    from navigator.widgets.editor.commands import SetFileType

    (tmp_path / "dir").mkdir()
    (tmp_path / "script.py").write_text("import os\n")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24, info=replace(FULL, glyphs=3)))
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, lambda a: seen.update(
        text=editor_window(a).edit_menu_file_type.item_for(SetFileType("rust")).text)])
    assert seen["text"] == f"{icons.BY_EXTENSION['rs']} ~R~ust"


def test_the_strip_follows_its_setting_and_the_scroll_bar_takes_the_room_back(files):
    app = navigator(files)
    seen = {}

    def off(a):
        SETTINGS.editor.show_options = False

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, off, lambda a: None,
                  lambda a: seen.update(visible=editor_window(a).options.visible,
                                        hbar=editor_window(a).hbar.width,
                                        x=editor_window(a).hbar.x,
                                        marks=editor_window(a).marks.x + editor_window(a).marks.width,
                                        width=editor_window(a).width)])
    assert not seen["visible"]
    # From column 24, or after the line-ending and encoding markers, to the corner.
    assert seen["x"] == max(24, seen["marks"] + 1)
    assert seen["hbar"] == seen["width"] - 2 - seen["x"]


def test_a_narrow_window_drops_the_last_items_and_the_scroll_bar(files):
    from navigator.widgets.editor.commands import ChooseFileType

    app = Navigator(files, files, terminal=FakeTerminal(40, 24))
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE])
    window = editor_window(app)
    commands = [span[2].command for span in window.options.spans]
    assert ChooseFileType not in commands and commands
    assert not window.hbar.visible
    assert window.info.width == len(window.editor.info_text)


def hidden_rows(tmp_path, data: bytes, *keys, tier=2):
    """The editor's first rows painted with *Hidden characters* on, and the editor."""
    from dataclasses import replace

    from navkit.capabilities import FULL

    (tmp_path / "dir").mkdir()
    (tmp_path / "text.txt").write_bytes(data)
    SETTINGS.interface.store_editor_position = False
    SETTINGS.editor.show_hidden = True
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24, info=replace(FULL, glyphs=tier)))
    seen = {}

    def look(a):
        buffer = screen(a)
        editor = editor_window(a).editor
        ox, oy = editor.offset()
        seen["rows"] = ["".join(buffer.get(ox + editor.x + x, oy + editor.y + y)[0] or " "
                                for x in range(12)).rstrip() for y in range(4)]
        seen["cell"] = lambda row, col: buffer.get(ox + editor.x + col, oy + editor.y + row)
        seen["editor"] = editor

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *keys, look])
    return seen


def test_hidden_characters_mark_blanks_tabs_and_each_kind_of_ending(tmp_path, quiet_console):
    seen = hidden_rows(tmp_path, b"a b\tc  \r\nx\ny\rlast")
    assert seen["rows"] == ["a·b→    c··⏎", "x↓", "y←", "last"]


def test_hidden_characters_in_ascii(tmp_path, quiet_console):
    seen = hidden_rows(tmp_path, b"a b\tc\r\nx\ny\rz", tier=1)
    assert seen["rows"] == ["a.b>    c$", "x$", "y<", "z"]


def test_hidden_marks_are_faint_in_the_colours_under_them_and_change_nothing(tmp_path, quiet_console):
    SETTINGS.editor.highlight_line = True
    data = b"a b\r\n"
    seen = hidden_rows(tmp_path, data, KeyEvent("right", shift=True), KeyEvent("right", shift=True))
    editor, cell = seen["editor"], seen["cell"]
    selected = editor.part_style("current_line_selected")
    current = editor.part_style("current_line")
    assert cell(0, 1) == ("·", selected.derive(dim=True))   # in the block
    assert cell(0, 3) == ("⏎", current.derive(dim=True))    # past the text, on the current line
    assert (editor.line, editor.col) == (0, 2)
    assert editor.document.encode() == data


def test_hidden_characters_switch_from_the_menu_and_the_strip(files):
    from navigator.widgets.editor.commands import SwitchHiddenChars

    app = navigator(files)
    seen = []
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  lambda a: a.spawn(editor_window(a).editor.emit(SwitchHiddenChars())), lambda a: None,
                  lambda a: seen.append(editor_window(a).editor.show_hidden),
                  click_option(SwitchHiddenChars), lambda a: None,
                  lambda a: seen.append(editor_window(a).editor.show_hidden)])
    assert seen == [True, False]


def test_ctrl_shift_8_switches_hidden_characters(files):
    app = navigator(files)
    seen = []
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  KeyEvent("8", ctrl=True, shift=True),
                  lambda a: seen.append(editor_window(a).editor.show_hidden)])
    assert seen == [True]


def test_the_block_kind_moves_from_the_info_line_to_the_strip(files):
    from navigator.widgets.editor.commands import SwitchBlock

    app = navigator(files)
    seen = {}

    def look(a):
        window = editor_window(a)
        seen.update(info=window.editor.info_text, lit=strip_look(a, SwitchBlock),
                    want=window.options.part_style("item", checked=True),
                    label=strip_span(window, SwitchBlock)[3])

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  click_option(SwitchBlock), lambda a: None, look])
    assert "(" not in seen["info"]
    assert editor_window(app).editor.vertical_blocks
    assert seen["lit"] == seen["want"]
    assert seen["label"] == "\uf07d"   # nf-fa-arrows_v: the fake terminal is Nerd


def test_ctrl_a_selects_the_whole_text(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, KeyEvent("a", ctrl=True)])
    editor = editor_window(app).editor
    start, end = editor.block
    lines = editor.document.lines
    assert (start.line, start.index) == (0, 0)
    assert (end.line, end.index) == (len(lines) - 1, len(lines[-1]))


def test_alt_shift_o_unindents_the_block_by_one_blank(tmp_path, quiet_console):
    (tmp_path / "dir").mkdir(exist_ok=True)
    (tmp_path / "text.txt").write_text("    a\n    b\n")
    app = navigator(tmp_path)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, KeyEvent("a", ctrl=True),
                  KeyEvent("o", "O", alt=True, shift=True)])
    assert editor_window(app).editor.document.encode() == b"   a\n   b\n"


def test_every_entry_on_the_editor_s_menu_shows_its_key(files):
    from navml.widgets.menu.commands import ShowContextMenu
    from navml.widgets.menu.menu_box.menu_box import key_caption
    from navml.widgets.menu.menu_item import MenuItem
    from navml.widgets.menu.popup_menu import PopupMenu
    from navml.widgets.menu.sub_menu import SubMenu

    app = navigator(files)
    missing = []

    def popup(a):
        return next((c for c in a.root.children if isinstance(c, PopupMenu)), None)

    def look(a):
        editor = editor_window(a).editor

        def walk(entries):
            for entry in entries:
                if isinstance(entry, SubMenu):
                    walk(entry.entries())
                elif isinstance(entry, MenuItem) and not key_caption(entry, a, editor):
                    missing.append(entry.text)

        walk(popup(a).box.entries())

    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  lambda a: a.spawn(editor_window(a).editor.emit(ShowContextMenu())),
                  Until(lambda a: popup(a) is not None), look])
    assert missing == []


def test_the_scroll_bars_show_only_while_there_is_more_than_the_area_holds(files):
    """A departure, asked for, as the viewer's: DN's editor had both bars always."""
    app = navigator(files)
    seen = {}

    def look(key):
        def act(a):
            window = editor_window(a)
            seen[key] = (window.vbar.visible, window.hbar.visible)
        return act

    run_app(app, [
        KeyEvent("end"), KeyEvent("f4"), Until(lambda a: editor_window(a) is not None), IDLE,
        look("short"),
        KeyEvent("end"), PasteEvent("x" * 90), look("wide"),
        KeyEvent("home"), look("wide, scrolled back"),
        KeyEvent("ctrl+end"), PasteEvent("\n" * 25), look("long"),
    ], timeout=15)
    assert seen["short"] == (False, False)
    assert seen["wide"] == (False, True)
    # The wide line is still on screen, so the bar stays.
    assert seen["wide, scrolled back"] == (False, True)
    assert seen["long"][0] is True


# -- Tab is DN's DoTab: under the next word of the line above ------------------------------------------


@pytest.mark.parametrize("above, column, landed", [
    ("foo bar", 0, 4),       # past the rest of foo and its blank: onto bar
    ("foo bar", 1, 4),
    ("foo    bar", 0, 7),    # over a run of blanks
    ("foo bar", 3, 8),       # DN's repeat moves before it looks: from under a blank, past the next word too
    ("foo", 0, 4),           # a word to the end of the line above: one past its end, as DoTab's last space
    ("foo", 3, None),        # past the end of the line above: MakeTab's stop instead
    ("", 0, None),
    ("\tx", 0, 8),           # a tab above is the blanks it shows: under the x
    ("日本 x", 0, 5),         # a wide character's two columns are its word's
])
def test_smart_tab_is_dos_navigators_do_tab(above, column, landed):
    from navigator.lib.editor.columns import smart_tab

    assert smart_tab(above, column, 8) == landed


def test_tab_lines_up_under_the_next_word_of_the_line_above(files):
    _, editor = text_editor(files, b"int  count;\nx\n", KeyEvent("down"), KeyEvent("tab"))
    assert editor.document.encode() == b"int  count;\n     x\n" and (editor.line, editor.col) == (1, 5)


def test_tab_on_the_first_line_or_past_the_end_above_goes_to_the_next_stop(files):
    _, editor = text_editor(files, b"ab\ncd\n", KeyEvent("tab"))
    assert editor.document.encode() == b"        ab\ncd\n"
    _, editor = text_editor(files, b"ab\ncdef\n", KeyEvent("down"), KeyEvent("end"), KeyEvent("tab"))
    assert editor.document.encode() == b"ab\ncdef    \n"


def test_tab_in_overwrite_goes_under_the_next_word_and_blanks_what_it_crosses(files):
    # ``InsertSpace`` in overwrite: ``WorkString[LastX + 1] := ' '`` for each column crossed.
    _, editor = text_editor(files, b"int  count;\nabcdefghijk\n", KeyEvent("down"), KeyEvent("insert"),
                            KeyEvent("tab"))
    assert editor.document.encode() == b"int  count;\n     fghijk\n" and (editor.line, editor.col) == (1, 5)


def test_tab_in_overwrite_past_the_end_moves_on_and_writes_nothing_until_typing(files):
    _, editor = text_editor(files, b"ab\n", KeyEvent("end"), KeyEvent("insert"), KeyEvent("tab"))
    assert editor.document.encode() == b"ab\n" and editor.col == 8
    _, editor = text_editor(files, b"ab\n", KeyEvent("end"), KeyEvent("insert"), KeyEvent("tab"), *typed("x"))
    assert editor.document.encode() == b"ab      x\n"


def test_backspace_in_overwrite_makes_a_blank_and_never_joins(files):
    _, editor = text_editor(files, b"abcd\nef\n", *at(0, 3), KeyEvent("insert"), KeyEvent("backspace"),
                            KeyEvent("backspace"))
    assert editor.document.encode() == b"a  d\nef\n" and (editor.line, editor.col) == (0, 1)
    _, editor = text_editor(files, b"abcd\nef\n", KeyEvent("down"), KeyEvent("insert"), KeyEvent("backspace"))
    assert editor.document.encode() == b"abcd\nef\n" and (editor.line, editor.col) == (1, 0)
    assert not editor.modified


def test_backspace_in_overwrite_after_a_wide_character_leaves_two_blanks_and_undoes_as_one(files):
    # Two Rights: over ``a``, then over the wide character, to column 3.
    _, editor = text_editor(files, "a中b\n".encode(), *at(0, 2), KeyEvent("insert"), KeyEvent("backspace"))
    assert editor.document.encode() == b"a  b\n" and editor.col == 1
    _, editor = text_editor(files, "a中b\n".encode(), *at(0, 2), KeyEvent("insert"), KeyEvent("backspace"),
                            KeyEvent("backspace"), KeyEvent("z", ctrl=True))
    assert editor.document.encode() == "a中b\n".encode()


def test_ctrl_n_splits_as_enter_does_and_keeps_the_cursor(files):
    from navigator.widgets.editor.commands import InsertLine

    SETTINGS.editor.auto_indent = True
    try:
        _, editor = text_editor(files, b"  abc  def\n", *at(0, 7),
                                lambda a: a.spawn(a.run_command(InsertLine, editor_window(a).editor)), IDLE)
    finally:
        SETTINGS.editor.auto_indent = False
    assert editor.document.encode() == b"  abc\n  def\n" and (editor.line, editor.col) == (0, 7)


@pytest.mark.parametrize("line, added", [(1, True), (0, False)])
def test_ctrl_n_in_overwrite_adds_a_line_on_the_last_only(files, line, added):
    from navigator.widgets.editor.commands import InsertLine

    # No break after "def": it is the last line.
    _, editor = text_editor(files, b"abc\ndef", *at(line, 1), KeyEvent("insert"),
                            lambda a: a.spawn(a.run_command(InsertLine, editor_window(a).editor)), IDLE)
    assert len(editor.document) == (3 if added else 2) and (editor.line, editor.col) == (line, 1)
    assert editor.document.lines[:2] == ["abc", "def"]


@pytest.mark.parametrize("start, stop, blanks", [
    (0, 8, "\t"), (3, 16, "\t\t"), (3, 12, "\t    "), (8, 8, ""), (3, 6, "   "), (9, 7, ""),
])
def test_fill_is_tabs_to_each_stop_then_spaces(start, stop, blanks):
    from navigator.lib.editor.columns import fill

    assert fill(start, stop, 8) == blanks


def tabbed(files, text, *keys):
    """*text* in an editor with *Tab characters* on, then *keys*."""
    SETTINGS.editor.insert_tabs = True
    return text_editor(files, text, *keys)


def test_with_tab_characters_tab_types_a_tab_and_smart_tab_lines_up_by_width(files):
    _, editor = tabbed(files, b"x\n", KeyEvent("tab"))
    assert editor.document.lines[0] == "\tx"
    # Under ``int  count;``: Smart tab's column, 5, reached with blanks (no stop on the way).
    _, editor = tabbed(files, b"int  count;\n\n", KeyEvent("down"), KeyEvent("tab"))
    assert editor.document.lines[1] == "     " and editor.col == 5
    above = "abcdefghij" + " " * 9 + "next"
    _, editor = tabbed(files, (above + "\n\n").encode(), KeyEvent("down"), KeyEvent("tab"))
    assert editor.document.lines[1] == "\t\t   " and editor.col == 19


def test_past_the_lines_end_a_tab_fills_from_where_the_text_ends(files):
    SETTINGS.editor.insert_tabs = True
    # Five columns along a two-character line: the cursor in the virtual space past its end.
    _, editor = text_editor(files, b"ab\n", lambda a: editor_window(a).editor._move_to(0, 5),
                            KeyEvent("tab"))
    assert editor.document.lines[0] == "ab\t" and editor.col == 8


def test_tab_characters_unindent_and_indent_a_stream_block_with_tabs(files):
    SETTINGS.editor.backspace_unindents = True
    _, editor = tabbed(files, b"\tone\n\t\ttwo\n", KeyEvent("down"), KeyEvent("end"),
                       KeyEvent("home"), *[KeyEvent("right")] * 2, KeyEvent("backspace"))
    assert editor.document.lines[1] == "\ttwo"
    _, editor = tabbed(files, b"one\ntwo\n", KeyEvent("down", shift=True), KeyEvent("tab"))
    assert editor.document.lines[:2] == ["\tone", "two"]
    SETTINGS.editor.vertical_blocks = True
    _, editor = tabbed(files, b"one\ntwo\n", KeyEvent("right", shift=True), KeyEvent("down", shift=True),
                       KeyEvent("tab"))
    assert editor.document.lines[:2] == [" " * 8 + "one", " " * 8 + "two"]  # a rectangle keeps blanks


def test_editor_options_tab_characters_switches_it_ticked_and_the_strip_shows_it(files):
    from navigator.widgets.editor.commands import SwitchTabs

    seen = {}
    _, editor = text_editor(files, b"x\n", chosen("Options", "Tab characters"), IDLE,
                            lambda a: seen.update(ticked=editor_window(a).editor.checks(SwitchTabs())))
    assert editor.insert_tabs is True and seen["ticked"] is True
    from navigator.widgets.editor.option_items import editor_items

    # On the strip only while on, lit.
    assert [item.command for item in editor_items(editor) if item.label()].count(SwitchTabs) == 1
    editor.insert_tabs = False
    assert all(item.label() == "" for item in editor_items(editor) if item.command is SwitchTabs)


def test_one_undo_takes_a_smart_tab_back_whole(files):
    _, editor = text_editor(files, b"int  count;\nx\n", KeyEvent("down"), KeyEvent("tab"),
                            KeyEvent("backspace", alt=True))
    assert editor.document.encode() == b"int  count;\nx\n"


# -- the commands the default keys leave unbound are on the Editor menu --------------------------------


def chosen(*captions):
    """The Editor menu's entry at *captions*, run as choosing it does."""
    from test_nav import _entry

    def act(a):
        entry = _entry(editor_window(a).edit_menu, *captions)
        a.spawn(a.run_command(entry.command, editor_window(a).editor))
    return act


def menu_names(menu) -> set[str]:
    """The ``keybindings.ini`` names of every command on *menu*, its submenus' too:
    the class's, and a variant's field (``place_marker_3``) -- as Key bindings names them."""
    import dataclasses

    from navigator.lib.config.keybindings import _snake, _suffix

    found = set()
    for entry in menu.entries():
        command = getattr(entry, "command", None)
        if command is not None:
            # ``command: BlockStart`` in markup is the class; ``PlaceMarker(3)`` an instance.
            cls = command if isinstance(command, type) else type(command)
            name = _snake(cls.__name__)
            if not isinstance(command, type) and dataclasses.is_dataclass(command):
                for field in dataclasses.fields(command):
                    name += _suffix(getattr(command, field.name), field.name)
            found.add(name)
        if hasattr(entry, "entries"):
            found |= menu_names(entry)
    return found


# -- Line numbers: the gutter (a departure, off by default) ------------------------------------------


def numbered(files, count, *keys, width=60, height=16):
    """A *count*-line text.txt in an editor with *Line numbers* on, then *keys*: the app and its window."""
    SETTINGS.editor.line_numbers = True
    SETTINGS.interface.store_editor_position = False
    (files / "text.txt").write_text("".join(f"line {n}\n" for n in range(count)))
    app = Navigator(files, files, terminal=FakeTerminal(width, height))
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, *keys])
    return app, editor_window(app)


def test_line_numbers_number_each_row_and_the_editor_is_narrowed_by_the_gutter(files):
    from navigator.widgets.editor.file_editor import gutter_width

    app, window = numbered(files, 12, KeyEvent("down"), KeyEvent("down"))
    gutter, editor = window.gutter, window.editor
    assert gutter.visible and gutter.width == 3 == gutter_width(13)
    assert editor.x == gutter.x + gutter.width and editor.width == window.width - 2 - gutter.width
    buffer = screen(app)
    ox, oy = gutter.offset()
    rows = ["".join(buffer.get(ox + gutter.x + x, oy + gutter.y + y)[0] for x in range(9)) for y in range(12)]
    assert rows[0] == " 1 line 0" and rows[9] == "10 line 9" and rows[11] == "12 line 1"[:9]
    current = buffer.get(ox + gutter.x, oy + gutter.y + 2)[1]
    other = buffer.get(ox + gutter.x, oy + gutter.y + 1)[1]
    assert current == gutter.part_style("current") and other == gutter.style and current != other


def test_the_gutter_widens_with_the_line_count_and_the_cursors_column_stays(files):
    _, window = numbered(files, 9)
    assert window.gutter.width == 3  # two digits at least, so the tenth line moves nothing
    _, window = numbered(files, 9, KeyEvent("end", ctrl=True), PasteEvent("x\n" * 95),
                         KeyEvent("up"), KeyEvent("home"), KeyEvent("right"))
    assert window.gutter.width == 4 and window.editor.col == 1


def test_after_scrolling_the_first_rows_number_is_the_top_line(files):
    app, window = numbered(files, 100, KeyEvent("pagedown"), KeyEvent("pagedown"))
    editor = window.editor
    assert editor.top > 0
    buffer = screen(app)
    ox, oy = window.gutter.offset()
    first = "".join(buffer.get(ox + window.gutter.x + x, oy + window.gutter.y)[0] for x in range(3))
    assert first.strip() == str(editor.top + 1)


def test_line_numbers_are_off_by_default_and_the_editor_keeps_its_place(files):
    app = navigator(files)
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE])
    window = editor_window(app)
    assert not window.gutter.visible and window.gutter.width == 0
    assert (window.editor.x, window.editor.width) == (1, window.width - 2)


def test_a_click_on_a_number_takes_the_cursor_to_its_line(files):
    from navkit.events import MouseClickEvent

    _, window = numbered(files, 12, KeyEvent("end"),
                         lambda a: a.spawn(editor_window(a).gutter.on_mouse_click(
                             MouseClickEvent(x=1, y=5, button="left", action="press"))), IDLE)
    assert (window.editor.line, window.editor.col) == (5, 0)


def test_editor_options_line_numbers_switches_the_gutter_and_is_ticked(files):
    from navigator.widgets.editor.commands import SwitchLineNumbers

    seen = {}
    _, editor = text_editor(files, b"x\n", chosen("Options", "Line numbers"), IDLE,
                            lambda a: seen.update(ticked=editor_window(a).editor.checks(SwitchLineNumbers()),
                                                  width=editor_window(a).gutter.width))
    assert editor.line_numbers is True and seen["ticked"] is True and seen["width"] == 3


def test_on_a_mirrored_screen_the_numbers_are_right_of_the_text_and_read_left_to_right(files):
    SETTINGS.editor.line_numbers = True
    (files / "text.txt").write_text("".join(f"l{n}\n" for n in range(12)))
    app = Navigator(files, files, terminal=FakeTerminal(40, 16))
    app.direction = "rtl"
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE, lambda a: None])
    rows = ["".join(app._front.get(x, y)[0] or " " for x in range(40)) for y in range(16)]
    tenth = next(row for row in rows if "10" in row and "l9" in row)
    # The gutter on the right of the text, its digits in order.
    assert tenth.index("l9") < tenth.index("10")


def test_every_editor_command_the_default_keys_leave_unbound_is_on_the_menu(files):
    import configparser
    import importlib.resources

    text = importlib.resources.files("navigator.assets.keymaps").joinpath("keybindings_default.ini").read_text()
    parser = configparser.ConfigParser(inline_comment_prefixes=("#",), interpolation=None)
    parser.read_string(text)
    unbound = {name for name, value in parser["editor"].items() if not value.strip()}
    #: What is on the menu by another name, or has a key elsewhere.
    allowed = {
        "open_menu": "F10, the application's: ^K^Q is the WordStar sets' other key for it",
    }
    app = navigator(files)
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f4"), IDLE,
                  lambda a: seen.update(on_menu=menu_names(editor_window(a).edit_menu))])
    missing = sorted(unbound - set(allowed) - seen["on_menu"])
    assert missing == [], missing


def test_mark_start_and_end_from_the_menu_mark_the_block_and_go_to_its_start(files):
    _, editor = text_editor(files, b"abcdef\n", KeyEvent("right"), chosen("Block", "Mark start"), IDLE,
                            *[KeyEvent("right")] * 3, chosen("Block", "Mark end"), IDLE,
                            KeyEvent("end"), chosen("Block", "Go to block start"), IDLE)
    assert editor.block_text == "bcd" and (editor.line, editor.col) == (0, 1)


def test_a_marker_placed_from_the_menu_is_gone_back_to_and_an_unplaced_one_is_greyed(files):
    from navigator.widgets.editor.commands import GotoMarker

    seen = {}

    def look(a):
        editor = editor_window(a).editor
        seen["five"] = a.command_disabled_reason(GotoMarker(5), editor)

    _, editor = text_editor(files, b"one\ntwo\nthree\n", KeyEvent("down"), KeyEvent("right"),
                            chosen("Search", "Place marker", "Marker 3"), IDLE,
                            KeyEvent("down"), KeyEvent("end"), look,
                            chosen("Search", "Go to marker", "Marker 3"), IDLE)
    assert (editor.line, editor.col) == (1, 1)
    assert seen["five"] == "Marker 5 is not placed"


def test_delete_word_right_and_to_end_of_line_from_the_menu(files):
    _, editor = text_editor(files, b"abc def ghi\n", chosen("Delete", "Delete word right"), IDLE)
    assert editor.document.encode() == b"def ghi\n"
    _, editor = text_editor(files, b"abc def ghi\n", *[KeyEvent("right")] * 4, chosen("Delete", "Delete to end of line"), IDLE)
    assert editor.document.encode() == b"abc \n"



def test_ctrl_y_on_the_last_line_empties_it_and_stays(files):
    _, editor = text_editor(files, b"a\nbc", KeyEvent("down"), KeyEvent("end"), KeyEvent("y", ctrl=True))
    assert editor.document.lines == ["a", ""]
    assert (editor.line, editor.col) == (1, 0)


def test_repeated_ctrl_y_on_one_line_is_one_undo_step(files):
    _, editor = text_editor(files, b"1\n2\n3\n4\n", *[KeyEvent("y", ctrl=True)] * 3, KeyEvent("z", ctrl=True))
    assert editor.document.encode() == b"1\n2\n3\n4\n"
    _, editor = text_editor(files, b"1\n2\n3\n4\n", KeyEvent("y", ctrl=True), KeyEvent("down"), KeyEvent("up"),
                            KeyEvent("y", ctrl=True), KeyEvent("z", ctrl=True))
    assert editor.document.encode() == b"2\n3\n4\n"  # a move between: the second press undone alone


@pytest.mark.parametrize(("text", "after"), [(b"ab\n   cd\n", b"abcd\n"), (b"ab\n\n  x\n", b"abx\n"),
                                             (b"ab\n", b"ab")])  # the empty last line joined, as Del
def test_ctrl_t_at_a_line_s_end_joins_and_eats_the_leading_blanks(files, text, after):
    _, editor = text_editor(files, text, KeyEvent("end"), chosen("Delete", "Delete word right"), IDLE,
                            KeyEvent("z", ctrl=True), KeyEvent("end"), chosen("Delete", "Delete word right"), IDLE)
    assert editor.document.encode() == after  # one undo step took it all back


@pytest.mark.parametrize(("text", "after"), [(b"foo. \n", b"foo.\n"), (b"foo.\n", b"foo\n"),
                                             (b"foo bar\n", b"foo \n"), (b"foo   \n", b"\n")])
def test_ctrl_backspace_stops_at_punctuation(files, text, after):
    _, editor = text_editor(files, text, *[KeyEvent("right")] * (len(text) - 1), KeyEvent("backspace", ctrl=True))
    assert editor.document.encode() == after


def test_ctrl_backspace_at_column_0_only_joins(files):
    _, editor = text_editor(files, b"foo. \nbar\n", KeyEvent("down"), KeyEvent("backspace", ctrl=True))
    assert editor.document.encode() == b"foo. bar\n"
    assert (editor.line, editor.col) == (0, 5)

# -- ``StatusDef hcEditor``'s other keys: F5, Ctrl+F6, Shift+F4 -------------------------------------


def test_f5_switches_vertical_blocks_and_is_refused_under_soft_wrap(files):
    seen = []
    app, editor = text_editor(files, b"abc\n", lambda a: seen.append(editor_window(a).editor.vertical_blocks),
                              KeyEvent("f5"), lambda a: seen.append(editor_window(a).editor.vertical_blocks),
                              KeyEvent("f5"), lambda a: seen.append(editor_window(a).editor.vertical_blocks),
                              lambda a: setattr(editor_window(a).editor, "soft_wrap", True),
                              KeyEvent("f5"), lambda a: seen.append(editor_window(a).editor.vertical_blocks))
    assert seen == [False, True, False, False]


def test_the_key_bar_names_f5_in_the_editor(files):
    from navigator.widgets.editor.commands import SwitchBlock

    seen = {}
    text_editor(files, b"abc\n", lambda a: seen.update(keys={k: type(c) for k, c in a.bindings().items()}))
    assert seen["keys"]["f5"] is SwitchBlock


def test_ctrl_f6_opens_the_calculator_from_the_editor(files):
    from navigator.widgets.shell.calculator_window import CalculatorWindow

    seen = []
    app, _ = text_editor(files, b"abc\n", KeyEvent("f6", ctrl=True), lambda a: None,
                         lambda a: seen.append(type(a.shell.desktop.active_window)),
                         KeyEvent("escape"), lambda a: None)
    assert seen == [CalculatorWindow]


def test_shift_f4_asks_for_a_file_to_edit_from_the_editor(files):
    seen = []
    app, _ = text_editor(files, b"abc\n", KeyEvent("f4", shift=True), lambda a: None,
                         lambda a: seen.append(type(a.modal).__name__ if a.modal else None), KeyEvent("escape"))
    assert seen[0] == "FileDialog"


def test_a_save_rereads_the_information_panel_and_the_trees_count(files, monkeypatch):
    """``FileChanged``: ``cmRereadInfo`` and ``cmRereadTree`` beside ``cmRereadDir``."""
    from navigator.widgets.editor.edit_window.edit_window import FileSaved
    from navigator.widgets.tree.tree_window import TreeWindow

    elsewhere = files / "dir"
    shown = []
    seen = {}

    def arrange(a):
        a.manager.switch_view(a.manager.info)
        monkeypatch.setattr(a.manager.info, "show", lambda *args, **kw: shown.append(args))
        tree = a.shell.desktop.open(TreeWindow(start=files)).tree
        tree._counts[elsewhere] = (1, 1)
        seen["tree"] = tree

    run_app(navigator(files), [arrange, lambda a: shown.clear(),
                               lambda a: a.spawn(a.shell.on_file_saved(FileSaved(elsewhere / "new.txt"))),
                               lambda a: None])
    assert shown, "the information panel read again"
    assert elsewhere not in seen["tree"]._counts


def test_the_queries_cut_the_path_as_dn_s_cut_did():
    """``Cut(S, Len)``: two characters, ``...``, the end -- ``Len - 1`` in all."""
    from navigator.widgets.editor.edit_window.edit_window import cut_path

    assert cut_path("short") == "short"
    path = "/home/someone/projects/navigator/text.txt"  # 41 characters
    cut = cut_path(path)
    assert len(cut) == 29 and cut.startswith("/h...") and cut.endswith(path[-24:])
