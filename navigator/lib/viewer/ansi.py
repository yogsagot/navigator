"""ANSI art for F3's Markup view: a ``.ans`` file painted in its own colours.

A departure, asked for: DOS Navigator's viewer showed such a file's escape codes as
text.  ANSI art -- screens drawn for BBSes and DOS with ``ESC[`` codes, and Help's
own screenshots (``tools/screenshot.py`` writes them) -- is text, colours and
cursor movements, which is what a terminal does with it: so it is played into a
``pyte`` screen (the VT emulator behind ``navkit/console.py``), and the cells it
ends with are the picture.  Nothing here knows of widgets: bytes in, a
:class:`~navigator.lib.viewer.layout.Layout` of picture rows out.

What a file of the 1990s expects, and a terminal today would not do:

* **The code page.**  Text that is not UTF-8 is read as code page 437, the IBM
  PC's -- its block and line characters are what ANSI art is drawn with -- unless
  the viewer was told another encoding.
* **The width.**  Lines are as wide as the screen the art was drawn on, wrapping
  there with no line end: 80 columns, or what the SAUCE record at the file's end
  says.  A UTF-8 file that only colours its text, never moving the cursor, is as
  wide as its widest line instead: its lines end where they mean to (Help's
  screenshots are cropped, narrower or wider than 80), and the columns past
  them would be painted black.
* **The end.**  ``^Z`` ends the text; the SAUCE record and its comments after
  it are not drawn.
* **The colours.**  The sixteen are the VGA adapter's (``VGA_PALETTE``), not the
  terminal's theme, so the art looks as it was drawn; bold makes the first eight
  bright, and blink a bright background (iCE colours), as the art's tools meant.
  The default is light grey on black.
"""

from __future__ import annotations

import re
import unicodedata

from navkit.capabilities import VGA_PALETTE
from navkit.screen import char_width
from navkit.style import Style

from navigator.lib.viewer.layout import UNICODE, ASCII, Builder, Layout, line_starts

#: The art's screen: as wide as DOS's, and the most rows it may fill.
WIDTH = 80
MAX_WIDTH = 400
MAX_ROWS = 10_000

#: pyte's colour names, as ANSI's index; ``bright...`` is eight on.
_NAMES = {"black": 0, "red": 1, "green": 2, "brown": 3, "blue": 4, "magenta": 5, "cyan": 6, "white": 7}
_DEFAULT_FG, _DEFAULT_BG = 7, 0
#: An escape that is anything but a colour (``ESC[...m``): a cursor movement, a clear.
_MOVES = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-ln-~]|\x1b[@-Z\\-_]")
_ESCAPES = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b[@-Z\\-_]")


def sauce(data: bytes) -> tuple[bytes, int, bool]:
    """*data* without its SAUCE record (the art's metadata, its last 128
    bytes) and anything after ``^Z``; the width the record gives a character
    file (0 when it gives none); and whether there was a record."""
    width = 0
    found = len(data) >= 128 and data[-128:-121] == b"SAUCE00"
    if found:
        record = data[-128:]
        data_type, file_type = record[94], record[95]
        if data_type == 1 and file_type in (0, 1, 2):  # ASCII, ANSi, ANSiMation
            width = int.from_bytes(record[96:98], "little")
        data = data[:-128]
    end = data.find(b"\x1a")
    if end >= 0:
        data = data[:end]
    return data, width, found


def decode(data: bytes, codec: str, *, dos: bool = False) -> tuple[str, bool]:
    """The text, and whether it was UTF-8: *codec* when the viewer was told
    one other than UTF-8, else UTF-8 when it reads as UTF-8 text -- not *dos*
    (a SAUCE record says the 1990s), and either some character past U+07FF (a
    frame, a block, a CJK letter) or none but letters beyond ASCII -- else code
    page 437.  The test is that strict because two CP437 bytes are often a
    UTF-8 character: ``█░`` reads as an Arabic-Indic digit."""
    if codec.lower().replace("_", "-") not in ("utf-8", "utf8"):
        try:
            return data.decode(codec, errors="replace"), False
        except LookupError:
            pass
    if not dos:
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            pass
        else:
            beyond = [char for char in text if ord(char) > 0x7F]
            if (not beyond or any(ord(char) > 0x7FF for char in beyond)
                    or all(unicodedata.category(char).startswith("L") for char in beyond)):
                return text, True
    return data.decode("cp437"), False


def widest(text: str) -> int:
    """The widest line's columns, its escapes not counted."""
    return max((sum(char_width(char) for char in _ESCAPES.sub("", line) if char >= " ")
                for line in text.split("\n")), default=0)


def _colour(name: str, default: int, bright: bool) -> tuple[int, int, int]:
    """pyte's colour *name* as RGB: one of the sixteen, ``bright...``, a
    256-colour or true colour as six hex digits, or ``default``."""
    if name == "default":
        index = default
    elif name.startswith("bright") and name[6:] in _NAMES:
        index = _NAMES[name[6:]] + 8
    elif name in _NAMES:
        index = _NAMES[name] + (8 if bright else 0)
    else:
        try:
            return (int(name[0:2], 16), int(name[2:4], 16), int(name[4:6], 16))
        except ValueError:
            index = default
    return VGA_PALETTE[index]


def cells(data: bytes, codec: str = "utf-8") -> list[list[tuple[str, Style]]]:
    """*data*, ANSI art, played on a screen as wide as it was drawn for: its
    rows of ``(character, look)``, the blank rows after the last drawn left out."""
    import pyte

    data, width, dos = sauce(data)
    text, utf8 = decode(data, codec, dos=dos)
    text = text.replace("\r\n", "\n")
    if not width:
        # Text whose escapes are only colours is laid out by its line ends:
        # as wide as its widest line.  One that moves the cursor was drawn on
        # a screen, DOS's 80 columns.
        width = (widest(text) or WIDTH) if utf8 and not _MOVES.search(text) else WIDTH
    width = max(1, min(width, MAX_WIDTH))
    rows = min(MAX_ROWS, text.count("\n") + len(text) // width + 2)
    screen = pyte.Screen(width, rows)
    # A line end goes to the next line's start, as DOS's ANSI.SYS took it.
    screen.set_mode(pyte.modes.LNM)
    pyte.Stream(screen).feed(text)
    found: list[list[tuple[str, Style]]] = []
    last = -1
    for y in range(rows):
        line = screen.buffer[y]
        row: list[tuple[str, Style]] = []
        skip = False
        for x in range(width):
            if skip:  # the second column of a wide character
                skip = False
                row.append(("", row[-1][1]))
                continue
            char = line[x]
            fg = _colour(char.fg, _DEFAULT_FG, char.bold)
            bg = _colour(char.bg, _DEFAULT_BG, char.blink)
            if char.reverse:
                fg, bg = bg, fg
            data_ = char.data or " "
            if data_ != " " or bg != VGA_PALETTE[_DEFAULT_BG]:
                last = y
            if char_width(data_) == 2:
                skip = True
            row.append((data_, Style(fg=fg, bg=bg, underline=char.underscore, italic=char.italics,
                                     strike=char.strikethrough)))
        found.append(row)
    return found[: last + 1]


def render(data: bytes, width: int, *, codec: str = "utf-8", unicode: bool = True) -> Layout:
    """*data* as the Markup view shows it: one picture block, each row the
    art's own (wider than *width* is cut where the view ends)."""
    builder = Builder(line_starts(data), width, UNICODE if unicode else ASCII)
    builder.picture(cells(data, codec), 0)
    return builder.finish()


__all__ = ["MAX_ROWS", "MAX_WIDTH", "WIDTH", "cells", "decode", "render", "sauce", "widest"]
