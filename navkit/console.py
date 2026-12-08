"""The screen a child program paints on.

This is the other half of :mod:`navkit.terminal`.  There, bytes arriving from
the user are decoded into events; here, bytes arriving from a program
Navigator started are decoded into cells.  Having them -- rather than letting
them go straight to the terminal -- is the whole point: DOS Navigator could
show the last program's output behind its panels because in DOS there was one
screen and the output was still sitting in it.  A terminal will not hand its
cells back, so the only way to have them is to have been the one who received
them.

The emulation itself is `pyte`_, which is a complete and well-tested VT
implementation and the one run-time dependency Navigator carries.  What lives
here is the translation between pyte's idea of a screen and navkit's:

* pyte stores colours as *names* (``"brown"``, ``"brightblue"``) or six-digit
  hex strings, where :class:`~navkit.style.Style` wants a palette index or an
  ``(r, g, b)`` triple.  :data:`PALETTE_NAMES` is the whole of that seam.
* pyte's grid is a sparse mapping; navkit's is a list of rows.  The mirror
  below converts only the rows pyte reports as dirty, so a screenful of output
  costs one row conversion per line that actually changed, and painting the
  console costs one bulk row copy per frame.

The two happen to agree on the thing that would have been painful to
reconcile: a double-width character occupies its own cell plus a following
cell holding ``""``.

.. _pyte: https://github.com/selectel/pyte
"""

from __future__ import annotations

import codecs
import os
import shutil
import unicodedata
import subprocess
from functools import lru_cache

import re
from collections import defaultdict
from typing import Any, Callable

import pyte
from pyte import graphics as _graphics
from pyte.screens import Char, StaticDefaultDict

from navkit import graphemes
from navkit.bidi import LaidCell, order_cells
from navkit.capabilities import is_utf8
from navkit.screen import ScreenBuffer, Surface, char_width
from navkit.style import Color, Style

#: How many lines of scrollback a console keeps by default.
DEFAULT_HISTORY = 2000

#: pyte's colour names, in the order of the sixteen palette registers.  pyte
#: takes its names from the SGR tables -- 33 is "brown" and 93 is
#: "brightbrown" -- so these are not navkit's constant names, but they land on
#: navkit's indices, which is what a pinned palette resolves.
PALETTE_NAMES: dict[str, Color] = {
    "black": 0,
    "red": 1,
    "green": 2,
    "brown": 3,
    "blue": 4,
    "magenta": 5,
    "cyan": 6,
    "white": 7,
    "brightblack": 8,
    "brightred": 9,
    "brightgreen": 10,
    "brightbrown": 11,
    "brightblue": 12,
    "brightmagenta": 13,
    "brightcyan": 14,
    "brightwhite": 15,
    # pyte 0.8.2 misspells the background form of bright magenta in
    # `graphics.BG_AIXTERM`.  Carrying the typo is what keeps `ESC [ 105 m`
    # from silently losing its colour; the correct spelling is above, so this
    # costs nothing if a later release fixes it.
    "bfightmagenta": 13,
}

#: The hex strings pyte produces for the first sixteen entries of the 256
#: colour cube, mapped back to the index they came from.  Without this
#: ``ESC [ 38;5;4 m`` would arrive as an ``(r, g, b)`` triple and step around
#: the pinned palette, so the same blue would come out two different colours
#: depending on which escape asked for it.  Index 16 of the cube is also pure
#: black and folds onto index 0, which is the colour it already was.
_INDEXED_HEX: dict[str, Color] = {
    hexcode: index
    for index, hexcode in enumerate(_graphics.FG_BG_256[:16])
}


@lru_cache(maxsize=256)
def color_of(name: str) -> Color | None:
    """Translate one pyte colour name into a navkit colour.

    ``None`` for ``"default"`` -- meaning the terminal's own -- an index where
    the colour came from the sixteen, and an ``(r, g, b)`` triple otherwise.
    """
    if name == "default":
        return None
    indexed = PALETTE_NAMES.get(name)
    if indexed is not None:
        return indexed
    indexed = _INDEXED_HEX.get(name)
    if indexed is not None:
        return indexed
    try:
        packed = int(name, 16)
    except ValueError:
        return None
    return ((packed >> 16) & 0xFF, (packed >> 8) & 0xFF, packed & 0xFF)


@lru_cache(maxsize=256)
def _style(
    fg: str, bg: str, bold: bool, italics: bool, underscore: bool, reverse: bool,
    strikethrough: bool = False,
) -> Style:
    return Style(
        fg=color_of(fg),
        bg=color_of(bg),
        bold=bold,
        italic=italics,
        underline=underscore,
        reverse=reverse,
        strike=strikethrough,
        # The program asked for the terminal's colours, not DOS Navigator's.
        terminal_palette=True,
    )


def style_of(char: Char) -> Style:
    """The :class:`~navkit.style.Style` a pyte cell is asking for.

    Memoised on the cell's *appearance* rather than on the cell.  A ``Char``
    carries its character too, so caching the whole of it would key the table
    by ``(character, appearance)`` and miss on every new letter; a screen full
    of program output has thousands of cells and a handful of appearances
    between them, which is the ratio worth exploiting.

    pyte's ``blink`` has nowhere to go -- DOS Navigator's cells had no
    blinking either; ``strikethrough`` is ``Style.strike``.
    """
    return _style(
        char.fg, char.bg, char.bold, char.italics, char.underscore, char.reverse,
        char.strikethrough,
    )


#: The private modes that switch to the alternate screen: 47 and 1047 swap
#: the buffer, 1049 saves the cursor as well.  xterm's, and what every
#: full-screen program's ``smcup`` sends.
ALT_SCREEN_MODES = frozenset({47, 1047, 1049})

#: The private modes that turn mouse reporting on, least to most: X10 (press
#: only), normal (press and release), button-event (and drags), any-event.
MOUSE_MODES = (9, 1000, 1002, 1003)

#: DECCKM, application cursor keys.
_DECCKM = 1 << 5
#: SGR mouse encoding, ``CSI < b ; x ; y M``.
_MOUSE_SGR = 1006 << 5


def _cell_width(char: str) -> int:
    """pyte's measure of a character, made navkit's (``char_width``).

    wcwidth 0.8 gives a spacing vowel sign (Devanagari's ा and ि, category
    Mc) no width, and pyte stops drawing at a character of no width it cannot
    combine: a line of Hindi came out as its first syllable.  navkit paints
    such a sign in a cell of its own, as glibc and the terminals do, and the
    console has to agree with the screen it is drawn on."""
    return char_width(char)


# pyte reads ``wcwidth`` from its own module when it draws; this process uses
# pyte for the console alone.
pyte.screens.wcwidth = _cell_width


def _loose_mark(char: str) -> bool:
    """A zero-width mark pyte would not combine: no combining class (Thai's
    vowel and tone marks, many Indic vowel signs; and a spacing vowel sign
    where the terminal folds it into its letter, :data:`navkit.graphemes.MARKS`)."""
    return graphemes.is_mark(char) and not unicodedata.combining(char)


class _Screen(pyte.HistoryScreen):
    """pyte's screen with the two things a full-screen program needs of it.

    **The alternate screen.**  pyte records mode 1049 and does nothing about
    it, so ``htop`` drew over the shell's output and its last frame stayed
    there after it quit.  Here the main buffer is put aside on the way in and
    brought back on the way out, as xterm does; nothing scrolled off the
    alternate screen reaches the scrollback, which is the main screen's.

    **Answers.**  A program asking the terminal something -- where the cursor
    is, what the terminal is -- gets pyte's reply through
    :meth:`write_process_input`, which pyte leaves a no-op.  *respond* is
    where it goes, which is the pty; a curses program that asks and never
    hears back can sit waiting for an answer.
    """

    def __init__(self, columns: int, lines: int, history: int) -> None:
        self._main: Any = None
        self.respond: Callable[[bytes], None] | None = None
        #: The last character drawn, for ``REP`` to repeat.
        self._last = ""
        super().__init__(columns, lines, history=history)
        self.mode.add(BIDI_MODE)  # pyte's constructor sets the modes after its reset()

    # Three sequences the ``xterm-256color`` terminfo a child is given offers
    # and pyte does not implement, so they were dropped: ``rep`` (``CSI n b``),
    # which ncurses sends for a run of one character -- a blank stretch, a
    # meter's ``####`` -- and ``indn``/``rin`` (``CSI n S``/``CSI n T``),
    # scrolling the region.  ``htop`` repainting a grown screen was left with
    # its lines cut short and out of place.  :class:`_Stream` routes them here.

    def draw(self, data: str) -> None:
        # pyte joins a mark to the cell before it only when the mark has a
        # combining class, and stops drawing at any other zero-width
        # character: most Thai vowel and tone marks (U+0E31, U+0E34..) have
        # class 0, and "ยูทิลิตี" came out as "ยูท" with the rest of the line
        # lost.  Those marks are folded into their letter here instead.
        start = 0
        for index, char in enumerate(data):
            if char >= "\u0300" and _loose_mark(char):
                if index > start:
                    super().draw(data[start:index])
                self._combine(char)
                start = index + 1
        if start < len(data):
            super().draw(data[start:])
        if data:
            self._last = data[-1]

    def _combine(self, mark: str) -> None:
        """Put *mark* on the cell before the cursor, as pyte does a mark with a
        combining class."""
        x, y = self.cursor.x, self.cursor.y
        if x:
            line, column = self.buffer[y], x - 1
        elif y:
            line, column = self.buffer[y - 1], self.columns - 1
        else:
            return
        last = line[column]
        line[column] = last._replace(data=last.data + mark)
        self.dirty.add(y)

    def repeat_last(self, count: int = 1, *_: Any, private: bool = False, **__: Any) -> None:
        """``REP``: the last character drawn, *count* more times."""
        if private or not self._last:
            return
        self.draw(self._last * max(1, min(count, self.columns * self.lines)))

    def scroll_up(self, count: int = 1, *rest: Any, private: bool = False, **_: Any) -> None:
        """``SU``: the scrolling region up *count* rows, the cursor left where it is.

        A private form (``CSI ? Pi ; Pa ; Pv S``, xterm's graphics query) is
        no scroll and is dropped.
        """
        if private or rest:
            return
        self._scroll(count, up=True)

    def scroll_down(self, count: int = 1, *rest: Any, private: bool = False, **_: Any) -> None:
        """``SD``: the scrolling region down *count* rows.  With more than one
        parameter it is xterm's mouse highlight tracking instead, dropped."""
        if private or rest:
            return
        self._scroll(count, up=False)

    def _scroll(self, count: int, *, up: bool) -> None:
        top = self.margins.top if self.margins is not None else 0
        saved = (self.cursor.x, self.cursor.y)
        self.cursor.x, self.cursor.y = 0, top
        count = max(1, count)
        if up:
            pyte.Screen.delete_lines(self, count)
        else:
            pyte.Screen.insert_lines(self, count)
        self.cursor.x, self.cursor.y = saved

    @property
    def alternate(self) -> bool:
        return self._main is not None

    def write_process_input(self, data: str) -> None:
        if self.respond is not None:
            self.respond(data.encode())

    def set_mode(self, *modes: int, **kwargs: Any) -> None:
        if kwargs.get("private") and ALT_SCREEN_MODES.intersection(modes):
            self._enter_alternate(save_cursor=1049 in modes)
        super().set_mode(*modes, **kwargs)

    def reset_mode(self, *modes: int, **kwargs: Any) -> None:
        if kwargs.get("private") and ALT_SCREEN_MODES.intersection(modes):
            self._leave_alternate(restore_cursor=1049 in modes)
        super().reset_mode(*modes, **kwargs)

    def _enter_alternate(self, save_cursor: bool) -> None:
        if self._main is not None:
            return
        if save_cursor:
            self.save_cursor()
        self._main = self.buffer
        self.buffer = defaultdict(lambda: StaticDefaultDict(self.default_char))
        self.dirty.update(range(self.lines))

    def _leave_alternate(self, restore_cursor: bool) -> None:
        if self._main is None:
            return
        self.buffer, self._main = self._main, None
        if restore_cursor:
            self.restore_cursor()
        self.dirty.update(range(self.lines))

    # pyte hands a private CSI (``CSI ? ...``) to the plain handler with
    # ``private=True``, and most of them take no such keyword: ``mc`` sends
    # xterm's ``CSI ? Pm r`` (restore private modes) on the way out, and
    # ``set_margins`` raised.  A private form pyte has no meaning for is
    # dropped here; ``CSI ? K``, DECSEL, is an erase whatever it protects.

    def erase_in_line(self, how: int = 0, private: bool = False, **_: Any) -> None:
        super().erase_in_line(how)

    def index(self) -> None:
        if self._main is not None:
            # The alternate screen has no history: skip HistoryScreen's.
            pyte.Screen.index(self)
        else:
            super().index()

    def reset(self) -> None:
        self._main = None
        super().reset()
        # ECMA-48's BDSM starts implicit, as VTE's does: the screen lays a
        # line out.  A program that sends ``CSI 8 l`` lays out its own.
        self.mode.add(BIDI_MODE)

    @property
    def implicit_bidi(self) -> bool:
        return BIDI_MODE in self.mode

    def resize(self, lines: int | None = None, columns: int | None = None) -> None:
        """pyte's, and tab stops every eight columns for what a wider screen
        gains, as xterm sets them: pyte sets them once, for the width it
        started at, so on a grown screen a tab past the old edge stopped at
        the last column."""
        old = self.columns
        super().resize(lines, columns)
        if self.columns > old:
            self.tabstops.update(range((old + 7) // 8 * 8, self.columns, 8))


#: The charset the programs on the console write in: the terminal's
#: (:attr:`navkit.capabilities.TerminalInfo.charset`), which the application
#: sets here as it starts -- every child inherits the same locale, and a
#: console screen is made before there is an application to ask.
CHARSET = "utf-8"


class _Stream(pyte.ByteStream):
    """pyte's stream, dispatching the sequences :class:`_Screen` adds, and
    decoding what a program writes in *charset* rather than always UTF-8."""

    csi = {**pyte.ByteStream.csi, "b": "repeat_last", "S": "scroll_up", "T": "scroll_down"}

    def __init__(self, screen: Any, charset: str = "utf-8") -> None:
        super().__init__(screen)
        if not is_utf8(charset):
            # pyte decodes through ``utf8_decoder`` whatever it is.
            self.utf8_decoder = codecs.getincrementaldecoder(charset)("replace")


def _drop_private(name: str) -> Callable[..., None]:
    base = getattr(pyte.HistoryScreen, name)

    def handler(self: Any, *params: Any, private: bool = False, **_: Any) -> None:
        if not private:
            base(self, *params)

    handler.__name__ = name
    return handler


for _name in (
    "insert_characters", "cursor_up", "cursor_down", "cursor_forward",
    "cursor_back", "cursor_down1", "cursor_up1", "cursor_to_column",
    "cursor_position", "insert_lines", "delete_lines", "delete_characters",
    "erase_characters", "cursor_to_line", "clear_tab_stop",
    "select_graphic_rendition", "report_device_status", "set_margins",
):
    setattr(_Screen, _name, _drop_private(_name))
del _name

#: ``CSI > Pm m`` and friends: xterm's key-modifier and query forms, which
#: pyte skips the ``>`` of and then dispatches as the plain sequence -- so
#: vim's ``CSI > 4 ; 2 m`` arrived as underline and bold.  None of them draw.
_XTERM_GT = re.compile(rb"\x1b\[[>=][0-9;]*[a-zA-Z]")


#: ECMA-48's Bi-Directional Support Mode, a public mode (``CSI 8 h/l``).
BIDI_MODE = 8


class ConsoleScreen:
    """A terminal screen Navigator owns, and the cells it currently shows.

    Feed it the bytes a child program writes and it keeps a
    :class:`~navkit.screen.ScreenBuffer` up to date; :meth:`blit_into` paints
    that buffer wherever it is wanted.
    """

    def __init__(
        self,
        columns: int = 80,
        lines: int = 24,
        *,
        history: int = DEFAULT_HISTORY,
        charset: str | None = None,
    ):
        columns, lines = max(1, columns), max(1, lines)
        #: What the program writes and is typed at in (:data:`CHARSET`).
        self.charset = charset or CHARSET
        self.screen = _Screen(columns, lines, history)
        self.stream = _Stream(self.screen, self.charset)
        # The mirror.  pyte's buffer is a sparse mapping of rows to sparse
        # mappings of columns, which is the right shape for an emulator and
        # the wrong one for a blit; keeping a real grid beside it means the
        # per-frame cost is a row copy rather than a lookup per cell.
        self._mirror = ScreenBuffer(columns, lines)
        # What is shown: the mirror with each row laid out as a terminal lays
        # out a line -- Hebrew and Arabic in reading order, the paragraph
        # left to right as VTE's is -- and the order that made it, None for a
        # row that reads as written (nearly all of them).
        self._laid = ScreenBuffer(columns, lines)
        self._orders: list[list[LaidCell] | None] = [None] * lines
        self._synced = False

    # -- geometry ------------------------------------------------------------

    @property
    def columns(self) -> int:
        """The screen's width in cells."""
        return self.screen.columns

    @property
    def lines(self) -> int:
        """The screen's height in lines."""
        return self.screen.lines

    def resize(self, columns: int, lines: int) -> None:
        """Make the screen *columns* by *lines* (at least one of each), marking every line to be
        painted again."""
        columns, lines = max(1, columns), max(1, lines)
        if (columns, lines) == (self.screen.columns, self.screen.lines):
            return
        self.screen.resize(lines, columns)
        self._mirror.resize(columns, lines)
        self._laid.resize(columns, lines)
        self._orders = [None] * lines
        self.screen.dirty.update(range(lines))
        self._synced = False

    # -- input ---------------------------------------------------------------

    def feed(self, data: bytes) -> None:
        """Decode *data* onto the screen.

        ``ByteStream`` keeps whatever it cannot yet decode, so a UTF-8
        character or an escape sequence split across two reads is handled
        once the rest arrives -- the same guarantee
        :class:`~navkit.terminal.InputParser` gives in the other direction.
        """
        if data:
            if b"\x1b[>" in data or b"\x1b[=" in data:
                data = _XTERM_GT.sub(b"", data)
            try:
                self.stream.feed(data)
            except Exception:
                # A sequence pyte chokes on must not take the console with it:
                # its parser is a generator, which an exception closes for
                # good.  Start a fresh one; the rest of this read is lost,
                # and whatever the program draws next lands.
                self.stream = _Stream(self.screen, self.charset)
            self._synced = False

    def reset(self) -> None:
        """Clear the screen and its modes back to a fresh terminal's, marking every line to be
        painted again."""
        self.screen.reset()
        self.screen.dirty.update(range(self.screen.lines))
        self._synced = False

    # -- what the program asked the terminal for --------------------------------

    @property
    def respond(self) -> Callable[[bytes], None] | None:
        """Where the screen's answers to the program's queries are written."""
        return self.screen.respond

    @respond.setter
    def respond(self, callback: Callable[[bytes], None] | None) -> None:
        self.screen.respond = callback

    @property
    def application_cursor(self) -> bool:
        """DECCKM: the program wants its arrows as ``SS3``, not ``CSI``."""
        return _DECCKM in self.screen.mode

    @property
    def mouse_tracking(self) -> int:
        """The mouse mode the program turned on (9, 1000, 1002, 1003), or 0."""
        mode = self.screen.mode
        for tracking in reversed(MOUSE_MODES):
            if tracking << 5 in mode:
                return tracking
        return 0

    @property
    def mouse_sgr(self) -> bool:
        """Mode 1006: mouse reports in SGR's ``CSI < b ; x ; y M/m`` form."""
        return _MOUSE_SGR in self.screen.mode

    @property
    def alternate(self) -> bool:
        """A full-screen program is on the alternate screen."""
        return self.screen.alternate

    # -- scrollback ----------------------------------------------------------

    def prev_page(self) -> None:
        """Scroll one page back into history."""
        self.screen.prev_page()
        self._synced = False

    def next_page(self) -> None:
        """Scroll one page forward, back towards the live screen."""
        self.screen.next_page()
        self._synced = False

    def scroll(self, lines: int) -> None:
        """Scroll *lines* rows: back into history when negative, forward when positive.

        pyte only pages, by ``history.ratio`` of the screen, so the ratio is
        set for the one step to a fraction that rounds up to exactly *lines*
        (pyte takes the ceiling) and put back afterwards.

        Nothing on the alternate screen: it keeps no history
        (:attr:`scroll_extent`), and paging pyte's would move a full-screen
        program's display and drag the shell's lines into it.
        """
        if self.alternate:
            return
        count = min(abs(lines), self.lines)
        if not count:
            return
        screen = self.screen
        ratio = screen.history.ratio
        screen.history = screen.history._replace(ratio=(count - 0.5) / self.lines)
        try:
            if lines < 0:
                screen.prev_page()
            else:
                screen.next_page()
        finally:
            screen.history = screen.history._replace(ratio=ratio)
        self._synced = False

    def scroll_to_top(self) -> None:
        """Scroll back to the oldest line history keeps."""
        self._scroll_all(-self.lines)

    def scroll_to_bottom(self) -> None:
        """Scroll forward to the live screen."""
        self._scroll_all(self.lines)

    def _scroll_all(self, step: int) -> None:
        while True:
            position = self.screen.history.position
            self.scroll(step)
            if self.screen.history.position == position:
                return

    @property
    def scrolled_back(self) -> bool:
        """True when the view is somewhere above the live screen."""
        history = self.screen.history
        return history.position < history.size

    @property
    def scroll_extent(self) -> tuple[int, int]:
        """How many rows of history are above the view, and how many below it
        (back towards the live screen): what a scroll bar beside it shows.
        None either way while a full-screen program has the alternate screen,
        which keeps no history."""
        if self.alternate:
            return 0, 0
        history = self.screen.history
        return len(history.top), len(history.bottom)

    # -- selection -----------------------------------------------------------

    def text(self, start: tuple[int, int], end: tuple[int, int]) -> str:
        """The text shown from cell *start* through cell *end*, both ``(x, y)``.

        Read as a terminal reads a selection: row by row from *start* to
        *end*, inclusive, each row with its trailing blanks dropped and the
        rows joined by line breaks.  The trailing half of a wide character is
        no character at all and is skipped.  What is shown means what is on
        screen now -- history, when the view is scrolled back.

        The cells are painted ones; on a row laid out right to left in part,
        what they cover is copied in the order it was written, as a terminal
        copies it, so a pasted Hebrew word reads the right way round.
        """
        (sx, sy), (ex, ey) = sorted((start, end), key=lambda cell: (cell[1], cell[0]))
        self.sync()
        mirror = self._mirror
        rows = []
        for y in range(max(0, sy), min(self.lines - 1, ey) + 1):
            left = max(0, sx if y == sy else 0)
            right = min(self.columns, ex + 1 if y == ey else self.columns)
            columns = sorted(self.logical_x(x, y) for x in range(left, right))
            chars = (mirror.get(x, y)[0] for x in dict.fromkeys(columns))
            rows.append("".join(chars).rstrip())
        return "\n".join(rows)

    # -- painted and written columns ------------------------------------------

    def visual_x(self, x: int, y: int) -> int:
        """The painted column of written column *x* on row *y*."""
        self.sync()
        order = self._orders[y] if 0 <= y < len(self._orders) else None
        if order is None:
            return x
        if x >= self.columns:
            return x - (self.columns - len(order))
        return next((at for at, (column, _) in enumerate(order) if column == x), x)

    def logical_x(self, x: int, y: int) -> int:
        """The written column of painted column *x* on row *y* -- where a click
        lands for the program, and what a selection covers."""
        self.sync()
        order = self._orders[y] if 0 <= y < len(self._orders) else None
        if order is None:
            return x
        if 0 <= x < len(order):
            return order[x][0]
        return x + (self.columns - len(order))

    # -- output --------------------------------------------------------------

    @property
    def cursor(self) -> tuple[int, int, bool]:
        """``(x, y, hidden)`` for the child's cursor."""
        cursor = self.screen.cursor
        return cursor.x, cursor.y, bool(cursor.hidden)

    def sync(self) -> bool:
        """Bring the mirror up to date; return whether anything moved.

        Only the rows pyte marked dirty are converted, and the mark is cleared
        afterwards, which is the contract pyte documents for ``Screen.dirty``.
        """
        if self._synced:
            return False
        dirty = self.screen.dirty
        self._synced = True
        if not dirty:
            return False
        mirror, laid, columns = self._mirror, self._laid, self.screen.columns
        for y in sorted(dirty):
            if not 0 <= y < mirror.height:
                continue
            row = self.screen.buffer[y]
            cells = [(char.data, style_of(char)) for char in (row[x] for x in range(columns))]
            for x, (data, style) in enumerate(cells):
                # A cell holding "" is the trailing half of a wide character,
                # and set_cell wrote it when it wrote the character itself.
                mirror.set_cell(x, y, data, style)
            order, shown = self._lay_row(cells)
            self._orders[y] = order
            if order is None:
                laid.blit(mirror, 0, y, src_x=0, src_y=y, width=columns, height=1)
                continue
            for x, (data, style) in enumerate(shown):
                laid.set_cell(x, y, data, style)
        dirty.clear()
        return True

    def _lay_row(self, cells: list[tuple[str, Style]]) -> tuple[Any, list[tuple[str, Style]]]:
        """One row's written *cells* as painted: the bidi order (None when the
        row reads left to right) and the cells in it -- a row of history
        laid out exactly as a live one."""
        if not self.screen.implicit_bidi:
            return None, cells
        order = order_cells([data for data, _ in cells], detect=False)
        if order is None:
            return None, cells
        shown = [(char, cells[column][1]) for column, char in order]
        shown += [(" ", cells[-1][1])] * (len(cells) - len(order))  # what a lam-alef saved
        return order, shown

    def history_rows(self, count: int) -> list[list[tuple[str, Style]]]:
        """The last *count* rows of history above the live screen, oldest
        first, each laid out as a live row -- fewer when there are fewer, and
        none on the alternate screen, which keeps no history.  What a peek
        over the whole screen shows above the console's own rows."""
        if count <= 0 or self.alternate:
            return []
        columns = self.screen.columns
        top = list(self.screen.history.top)[-count:]
        rows = []
        for line in top:
            cells = [(line[x].data, style_of(line[x])) for x in range(columns)]
            rows.append(self._lay_row(cells)[1])
        return rows

    @property
    def surface(self) -> Surface:
        """The cells shown, synced as of this call: each row laid out, so a
        Hebrew word reads the right way round (:meth:`visual_x`)."""
        self.sync()
        return self._laid

    @property
    def written(self) -> Surface:
        """The cells as the child wrote them, column for column."""
        self.sync()
        return self._mirror

    def blit_into(self, surface: Surface, x: int = 0, y: int = 0) -> None:
        """Paint the console onto *surface* at *x*, *y*."""
        self.sync()
        surface.blit(self._laid, x, y)


def capture_host(lines: int) -> tuple[str, bytes] | None:
    """What the host kept of the real screen before we started, *lines* rows
    of it, and the name of the route that had it; None when no host offers it.

    Best effort, and usually impossible: output printed before Navigator ran
    belongs to the terminal, and no escape sequence asks for it back.  Where a
    host does keep it and will say so, this is the closest thing to what DOS
    Navigator got for free by reading video memory.  It runs other programs,
    so a caller on an event loop runs it on a thread and feeds what it returns
    (``Console.start_seeded``).
    """
    for name, capture in (
        ("tmux", _capture_tmux),
        ("kitty", _capture_kitty),
        ("vcsa", _capture_vcsa),
    ):
        try:
            data = capture(lines)
        except (OSError, ValueError, subprocess.SubprocessError):
            continue
        if data:
            return name, data
    return None


def _run(argv: list[str]) -> bytes | None:
    if shutil.which(argv[0]) is None:
        return None
    done = subprocess.run(argv, capture_output=True, timeout=2)
    return done.stdout if done.returncode == 0 else None


def _capture_tmux(lines: int) -> bytes | None:
    if not os.environ.get("TMUX"):
        return None
    # -e keeps the attributes, -p writes to stdout, -S starts `lines` rows
    # above the visible region so the seed is a full screen and not a stub.
    return _run(["tmux", "capture-pane", "-p", "-e", "-S", f"-{lines}"])


def _capture_kitty(lines: int) -> bytes | None:
    """kitty's copy, over its remote-control socket only.

    Without ``KITTY_LISTEN_ON`` ``kitty @`` talks through the terminal itself
    -- an escape sequence out, its answer read back from the tty -- which
    races whoever else reads the tty (Navigator's input, once it runs) and,
    where ``KITTY_WINDOW_ID`` was only inherited (a terminal or an IDE
    started from a kitty shell), waits out its whole timeout for an answer
    that never comes: two seconds of a start.  kitty refuses either way unless
    remote control is on, and a socket is what ``listen_on`` gives it.
    """
    if not os.environ.get("KITTY_WINDOW_ID") or not os.environ.get("KITTY_LISTEN_ON"):
        return None
    return _run(["kitty", "@", "get-text", "--extent", "screen", "--ansi"])


def _capture_vcsa(lines: int) -> bytes | None:
    """Read a Linux virtual console straight out of the kernel.

    ``/dev/vcsa<n>`` is this project's ancestor: four header bytes, then one
    attribute byte and one character byte per cell -- the layout DOS
    Navigator read at ``B800:0000``.  It exists only on a real VT, and only
    for a process that may open it.
    """
    tty = os.environ.get("TTY") or _controlling_tty()
    if not tty or not tty.startswith("/dev/tty") or not tty[8:].isdigit():
        return None
    with open(f"/dev/vcsa{tty[8:]}", "rb") as handle:
        raw = handle.read()
    if len(raw) < 4:
        return None
    rows, columns = raw[0], raw[1]
    cells = raw[4:]
    out: list[str] = []
    for row in range(rows):
        for column in range(columns):
            offset = (row * columns + column) * 2
            if offset + 1 >= len(cells):
                break
            char, attr = cells[offset], cells[offset + 1]
            # The VGA attribute byte: low nibble foreground, high nibble
            # background, with the top bit meaning bright background on a
            # console that is not blinking.
            out.append(f"\x1b[0;{30 + (attr & 7)};{40 + ((attr >> 4) & 7)}m")
            if attr & 0x08:
                out.append("\x1b[1m")
            out.append(chr(char) if 32 <= char < 127 else " ")
        out.append("\x1b[0m\r\n")
    return "".join(out).encode("utf-8", "replace")


def _controlling_tty() -> str | None:
    try:
        return os.ttyname(0)
    except OSError:
        return None
