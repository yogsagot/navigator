"""F3 on ANSI art: ``navigator/lib/viewer/ansi.py`` and the viewer painting it in its colours (a departure)."""

from __future__ import annotations

import pytest

from conftest import IDLE, FakeTerminal, Until, run_app
from navkit.capabilities import VGA_PALETTE
from navkit.events import KeyEvent
from navkit.screen import ScreenBuffer

from navigator.__main__ import Navigator
from navigator.lib.viewer import ansi
from navigator.settings import SETTINGS

RED, YELLOW, BLUE, GREY, BLACK = VGA_PALETTE[1], VGA_PALETTE[11], VGA_PALETTE[4], VGA_PALETTE[7], VGA_PALETTE[0]


def sauce_record(width: int) -> bytes:
    """A SAUCE record of an ANSi file *width* columns wide."""
    record = bytearray(128)
    record[0:7] = b"SAUCE00"
    record[94], record[95] = 1, 1
    record[96:98] = width.to_bytes(2, "little")
    return bytes(record)


# -- reading the art -----------------------------------------------------------


def test_colours_are_the_vga_sixteen_and_bold_makes_them_bright():
    rows = ansi.cells(b"\x1b[31mr\x1b[1;33;44my\x1b[0mz")
    (r, red), (y, bright), (z, plain) = rows[0][:3]
    assert (r, red.fg, red.bg) == ("r", RED, BLACK)
    assert (y, bright.fg, bright.bg) == ("y", YELLOW, BLUE)
    assert (z, plain.fg, plain.bg) == ("z", GREY, BLACK)


def test_256_and_true_colours_and_reverse():
    rows = ansi.cells(b"\x1b[38;2;1;2;3ma\x1b[0;7;31mb")
    assert rows[0][0][1].fg == (1, 2, 3)
    assert (rows[0][1][1].fg, rows[0][1][1].bg) == (BLACK, RED)


def test_code_page_437_blocks_and_lines_wrapping_at_80():
    art = bytes([0xDB, 0xB0, 0xB1, 0xB2]) + b"x" * 80
    rows = ansi.cells(art)
    assert "".join(char for char, _ in rows[0][:4]) == "█░▒▓"
    assert len(rows) == 2 and rows[1][3][0] == "x" and rows[1][4][0] == " "  # 84 characters, 80 columns


def test_cursor_movements_draw_where_they_say():
    rows = ansi.cells(b"ab\x1b[5Cc\r\n\x1b[2;3Hd")
    assert "".join(char for char, _ in rows[0][:8]) == "ab     c"
    assert rows[1][2][0] == "d"


def test_the_sauce_record_gives_the_width_and_is_not_drawn():
    rows = ansi.cells(b"x" * 50 + b"\x1a" + sauce_record(40))
    assert [len(row) for row in rows] == [40, 40]
    assert "SAUCE" not in "".join(char for row in rows for char, _ in row)


def test_a_utf8_file_is_read_as_utf8_and_as_wide_as_its_widest_line():
    line = "─" * 84
    rows = ansi.cells(f"\x1b[0;38;2;9;9;9;48;2;0;0;0m{line}\x1b[0m\n".encode())
    assert len(rows) == 1 and len(rows[0]) == 84 and rows[0][83][0] == "─"


def test_two_cp437_bytes_that_happen_to_be_utf8_are_still_cp437():
    assert ansi.decode(bytes([0xDB, 0xB0]), "utf-8") == ("█░", False)
    assert ansi.decode("Rīki ─".encode(), "utf-8") == ("Rīki ─", True)


def test_navigators_own_screenshot_reads_as_help_reads_it():
    from pathlib import Path

    from navigator.lib.help import ansi as help_ansi

    shot = Path(__file__).resolve().parent.parent / "docs" / "en" / "shots" / "viewer.ans"
    data = shot.read_bytes()
    ours = ansi.cells(data)
    theirs = help_ansi.read(data.decode("utf-8"))
    assert len(ours) == len(theirs)
    for mine, help_row in zip(ours, theirs):
        assert [(c, s.fg, s.bg) for c, s in mine[:len(help_row)]] == [(c, s.fg, s.bg) for c, s in help_row]


def test_the_layout_is_one_picture_block():
    layout = ansi.render(b"\x1b[31mhi\r\nthere", 78)
    assert len(layout.rows) == 2 and all(row.picture is not None for row in layout.rows)
    assert layout.rows[1].text.startswith("there")


# -- F3 -------------------------------------------------------------------------


@pytest.fixture
def art(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "art.ans").write_bytes(b"\x1b[1;33;44mHELLO\x1b[0m world\r\n" + bytes([0xDB, 0xB0]))
    return tmp_path


def screen(app) -> ScreenBuffer:
    from conftest import settle

    buffer = ScreenBuffer(80, 24)
    app.shell.layout(80, 24)
    settle()
    app.shell.render_tree(buffer)
    return buffer


def opened(app):
    from navigator.widgets.viewer.file_window import FileWindow

    window = app.shell.desktop.active_window
    return window if isinstance(window, FileWindow) else None


RENDERED = Until(lambda a: opened(a) is not None and opened(a).viewer.rendering)


def find(buffer: ScreenBuffer, text: str) -> tuple[int, int]:
    for y in range(buffer.height):
        row = "".join(buffer.get(x, y)[0] or " " for x in range(buffer.width))
        if text in row:
            return row.index(text), y
    raise AssertionError(f"{text!r} is not on the screen")


def test_f3_paints_the_art_in_its_colours_and_shift_f3_shows_the_escapes(art):
    app = Navigator(art, art, terminal=FakeTerminal(80, 24))
    seen = {}
    run_app(app, [
        KeyEvent("end"), KeyEvent("f3"), IDLE, RENDERED,
        lambda a: seen.update(painted=screen(a), label=opened(a).viewer.format_label()),
        KeyEvent("f3", shift=True), IDLE,
        lambda a: seen.update(raw=screen(a), rendering=opened(a).viewer.rendering),
    ])
    painted = seen["painted"]
    x, y = find(painted, "HELLO world")
    look = painted.get(x, y)[1]
    assert (look.fg, look.bg) == (YELLOW, BLUE)
    assert painted.get(x + 6, y)[1].bg == BLACK
    find(painted, "█░")
    find(painted, "{ANSI art}")
    # Shift+F3: the file's own text, its escapes shown, the mark kept to switch back.
    assert not seen["rendering"]
    find(seen["raw"], "[1;33;44mHELLO")
    find(seen["raw"], "{ANSI art}")


def test_the_setting_off_opens_the_text(art, monkeypatch):
    monkeypatch.setattr(SETTINGS.viewer, "render_ansi", False)
    app = Navigator(art, art, terminal=FakeTerminal(80, 24))
    seen = {}
    run_app(app, [KeyEvent("end"), KeyEvent("f3"), IDLE,
                  Until(lambda a: opened(a) is not None), IDLE,
                  lambda a: seen.update(rendering=opened(a).viewer.rendering)])
    assert seen["rendering"] is False


def test_the_strip_spells_it_ansi_or_with_shades():
    from types import SimpleNamespace

    from navkit.glyphs import GLYPHS_ASCII, GLYPHS_UNICODE
    from navigator.widgets.editor.option_items import _format_label

    assert _format_label(SimpleNamespace(render_format="ansi", glyphs=GLYPHS_ASCII)) == "ANSI"
    assert _format_label(SimpleNamespace(render_format="ansi", glyphs=GLYPHS_UNICODE)) == "▓▒"


def test_a_utf8_file_narrower_than_80_is_as_wide_as_its_widest_line():
    """A cropped screenshot: no black columns painted past its edge."""
    rows = ansi.cells("\x1b[0;38;2;9;9;9;48;2;1;1;1mabc\x1b[0m\n\x1b[0;38;2;9;9;9;48;2;1;1;1mde\x1b[0m\n".encode())
    assert [len(row) for row in rows] == [3, 3]
