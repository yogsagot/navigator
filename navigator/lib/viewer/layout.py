"""The rows a rendered document is painted from: what the viewer's Markdown
and HTML readings (:mod:`.markdown`, :mod:`.html`) have in common.

A reader walks its document and calls a :class:`Builder`'s block methods --
a heading, a paragraph, a code block, a table, a rule -- and pushes and pops
the containers rows are inside (a quote's gutter, a list item's bullet).  The
builder wraps, prefixes and draws, and hands back a :class:`Layout`.

**Rows are not byte ranges**, which text mode's are: a row carries ``src``,
the byte offset of the source line its block starts on (a code or table row,
of its own line), and ``block``, which block it belongs to.  That is what the
viewer keeps ``top`` at, so the scroll bar, the view history and switching back
to the source still have an offset to go by.

Three things are here for a reader of whole documents with links between them
(F1 Help, ``navigator/lib/help/``), and cost the viewer nothing: a heading's
**anchor** (:func:`slug`, GitHub's), the **links** of a layout
(:meth:`Layout.links`), and a **picture** block (:meth:`Builder.picture`),
whose rows carry cells already styled.
"""

from __future__ import annotations

import bisect
import unicodedata
from dataclasses import dataclass, field
from typing import Any

from navkit.bidi import text_rtl
from navkit.screen import Cell as ScreenCell
from navkit.screen import char_width

from navigator.lib import highlight

#: The most a file may hold to be rendered: it is read and parsed whole,
#: where text mode reads only the rows it shows.
RENDER_LIMIT = 4 * 1024 * 1024

#: Columns a code block is indented by, and a tab's stops inside one.
CODE_INDENT = 2
TAB_SIZE = 8

#: A cell: its character ("" for the second column of a wide one), its
#: classes, and the URL it links to.
Cell = tuple[str, tuple[str, ...], "str | None"]

#: A blank, of no class.
BLANK: Cell = (" ", (), None)


@dataclass(frozen=True, slots=True)
class Glyphs:
    """What rules, bullets, quotes and tables are drawn with."""

    bullet: str
    rule: str
    h1: str
    h2: str
    quote: str
    todo: str
    done: str
    #: A table's frame: across, down, the four corners, the four tees and the cross.
    box: str


UNICODE = Glyphs("•", "─", "═", "─", "│", "☐", "☒", "─│┌┐└┘├┤┬┴┼")
ASCII = Glyphs("*", "-", "=", "-", "|", "[ ]", "[x]", "-|+++++++++")


@dataclass(slots=True)
class Row:
    """One screen row of a laid-out document: its cells, and the source line and block it comes from."""

    cells: list[Cell]
    #: The byte offset of the source line the row's block (or line) starts on.
    src: int
    #: Which block the row belongs to: a search hit is looked for among one
    #: block's rows.
    block: int
    #: A row of a right-to-left paragraph or heading: what follows its first
    #: *lead* cells (a quote's gutter, a bullet) is ordered right to left and
    #: set against the right edge, as a browser sets ``dir="auto"`` text.
    rtl: bool = False
    lead: int = 0
    #: A row of a picture (:meth:`Builder.picture`): the cells as they are
    #: painted, their own colours and all, standing after the first *lead*
    #: cells.  ``cells`` then holds the same characters classed ``picture``,
    #: so whatever does not know of pictures still has a row of that width.
    picture: list[ScreenCell] | None = None

    @property
    def text(self) -> str:
        """The row's characters, as one string."""
        return "".join(char for char, _, _ in self.cells)


@dataclass(frozen=True, slots=True)
class Link:
    """One link of a layout: where it leads and the cells that are it.

    *spans* are ``(row, start, end)`` in the row's ``cells``, more than one
    when the link's text was wrapped.  They are positions in ``cells`` as
    laid out left to right; a right-to-left row is reordered when painted.
    *image*: the ``[alt]`` an image is shown as, its link the picture's file.
    """

    href: str
    spans: tuple[tuple[int, int, int], ...]
    image: bool = False

    @property
    def row(self) -> int:
        """The row the link begins on."""
        return self.spans[0][0]


@dataclass(slots=True, eq=False)
class Layout:
    """A rendered document laid out at one width: its rows, and where its headings and links are."""

    rows: list[Row] = field(default_factory=list)
    width: int = 0
    #: Each heading's anchor (:func:`slug`) and the row it begins on.
    anchors: dict[str, int] = field(default_factory=dict)
    #: Each row's ``src``, for ``bisect``; made on the first look.
    _srcs: list[int] = field(default_factory=list, repr=False)
    _links: list[Link] | None = field(default=None, repr=False)

    def links(self) -> list[Link]:
        """Every link, in reading order; made on the first look.

        A run of cells with one URL is a span; a span that ends its row and
        one with the same URL that begins the next row's text are one link,
        wrapped -- within one block, so two list items linking the same page
        stay two links.
        """
        if self._links is not None:
            return self._links
        found: list[Link] = []
        #: The last link, if it ran to the end of the row before this one.
        open_href: str | None = None
        for number, row in enumerate(self.rows):
            cells = row.cells
            at = 0
            first = True
            carried, open_href = open_href, None
            if number and self.rows[number - 1].block != row.block:
                carried = None
            while at < len(cells):
                href = cells[at][2]
                if href is None:
                    if at >= row.lead and cells[at][0] != " ":
                        first = False
                    at += 1
                    continue
                start = at
                image = "image" in cells[at][1]
                while at < len(cells) and cells[at][2] == href and ("image" in cells[at][1]) == image:
                    at += 1
                span = (number, start, at)
                if first and carried == href and found and found[-1].image == image:
                    found[-1] = Link(href, found[-1].spans + (span,), image)
                else:
                    found.append(Link(href, (span,), image))
                first = False
                if at == len(cells):
                    open_href = href
        self._links = found
        return found

    def row_for(self, offset: int) -> int:
        """The first row of the block holding byte *offset*: the last row whose
        ``src`` is at or before it, taken back to its block's first."""
        if len(self._srcs) != len(self.rows):
            self._srcs = [row.src for row in self.rows]
        index = max(0, bisect.bisect_right(self._srcs, offset) - 1)
        while index > 0 and self.rows[index - 1].block == self.rows[index].block \
                and self.rows[index - 1].src == self.rows[index].src:
            index -= 1
        return index

    def block_rows(self, index: int) -> range:
        """The rows of the block row *index* is in."""
        if not self.rows:
            return range(0)
        block = self.rows[index].block
        start = index
        while start > 0 and self.rows[start - 1].block == block:
            start -= 1
        end = index + 1
        while end < len(self.rows) and self.rows[end].block == block:
            end += 1
        return range(start, end)


def _cells(text: str, classes: tuple[str, ...] = (), link: str | None = None) -> list[Cell]:
    """*text* as cells, a wide character taking two, a control none."""
    cells: list[Cell] = []
    for char in text:
        width = char_width(char)
        if width == 0:
            if cells and ord(char) >= 0x20 and cells[-1][0]:
                # A combining mark joins the character before it.
                base, look, url = cells[-1]
                cells[-1] = (base + char, look, url)
            continue
        cells.append((char, classes, link))
        if width == 2:
            cells.append(("", classes, link))
    return cells


def _in_a_slug(char: str) -> bool:
    """Whether GitHub keeps *char* in a heading's anchor: a letter, a digit,
    ``_``, ``-``, a blank -- or a combining mark.  Python's ``\\w`` has no
    marks, and Thai, Devanagari, Bengali and the rest write vowels with them
    (``การคัดลอก``), as Arabic and Hebrew write harakat and niqqud: dropping
    them gave an anchor GitHub does not have."""
    return char.isalnum() or char in "_- " or unicodedata.category(char)[0] == "M"


def slug(text: str, taken: dict[str, int] | None = None) -> str:
    """The anchor GitHub gives a heading reading *text*: lower case, what is
    neither a letter, a mark, a digit, ``_``, ``-`` nor a blank dropped, blanks
    to hyphens.  With *taken* (anchors already given on the page, and how many
    times), a repeated heading is ``name-1``, ``name-2``, as GitHub numbers
    them; *taken* is updated.
    """
    name = "".join(filter(_in_a_slug, text.strip().lower())).replace(" ", "-")
    if taken is None:
        return name
    count = taken.get(name)
    taken[name] = 0 if count is None else count + 1
    if count is None:
        return name
    numbered = f"{name}-{count + 1}"
    taken.setdefault(numbered, 0)
    return numbered


def _wrap(cells: list[Cell], width: int) -> list[list[Cell]]:
    """*cells* broken into lines of at most *width* columns: at blanks, at a
    ``"\\n"`` cell (a hard break), and through a word longer than a line."""
    width = max(1, width)
    lines: list[list[Cell]] = []
    line: list[Cell] = []
    space: Cell | None = None
    word: list[Cell] = []

    def put_word() -> None:
        nonlocal line, space, word
        if not word:
            return
        gap = 1 if line and space is not None else 0
        if line and len(line) + gap + len(word) > width:
            lines.append(line)
            line, gap = [], 0
        if gap:
            line.append(space)
        while len(line) + len(word) > width:
            # Longer than a line: cut, never through a wide character.
            room = width - len(line)
            if room < len(word) and room > 0 and word[room][0] == "":
                room -= 1
            if room <= 0:
                lines.append(line)
                line = []
                continue
            line.extend(word[:room])
            word = word[room:]
            lines.append(line)
            line = []
        line.extend(word)
        word, space = [], None

    for cell in cells:
        char = cell[0]
        if char == "\n":
            put_word()
            lines.append(line)
            line, space = [], None
        elif char == " ":
            put_word()
            if line and space is None:
                space = cell
        else:
            word.append(cell)
    put_word()
    if line or not lines:
        lines.append(line)
    return lines


def _reads_rtl(cells: list[Cell]) -> bool:
    """Whether a paragraph of *cells* reads right to left: its first strong
    letter's direction, as ``dir="auto"`` decides."""
    return text_rtl("".join(cell[0] for cell in cells))


class Builder:
    """Rows made block by block, inside the containers pushed."""

    def __init__(self, line_starts: list[int], width: int, glyphs: Glyphs) -> None:
        self.line_starts = line_starts
        self.width = max(1, width)
        self.glyphs = glyphs
        self.layout = Layout(width=self.width)
        #: The containers the next row is inside: each a quote's gutter or a
        #: list item's bullet, ``[first, rest, used]``.
        self.prefixes: list[list[Any]] = []
        #: Classes every cell inside the current containers carries (a quote's).
        self.inside: list[tuple[str, ...]] = []
        self.block = 0
        #: Whether the next block is set off by a blank row.
        self.gap = False
        self.last_src = 0
        #: The anchors given so far, for :func:`slug` to number a repeat.
        self.slugs: dict[str, int] = {}

    # -- offsets --------------------------------------------------------------

    def line_src(self, number: int) -> int:
        """The byte offset of source line *number*, from 0."""
        return self.line_starts[max(0, min(number, len(self.line_starts) - 1))]

    # -- emitting -------------------------------------------------------------

    def room(self) -> int:
        """How many cells a row has after its containers' prefixes; 1 at least."""
        return max(1, self.width - sum(len(entry[1]) for entry in self.prefixes))

    def emit(self, cells: list[Cell], src: int, rtl: bool = False) -> None:
        """Add a row of *cells* from source offset *src*, behind its containers' prefixes (a container's first
        row gets its *first*, the rest its *rest*)."""
        prefix: list[Cell] = []
        for entry in self.prefixes:
            prefix.extend(entry[1] if entry[2] else entry[0])
            entry[2] = True
        self.layout.rows.append(Row(prefix + cells, src, self.block, rtl, len(prefix)))
        self.last_src = src

    def open_block(self) -> None:
        """A blank row before a block, unless it is the first or ``gap`` is off."""
        if self.gap and self.layout.rows:
            prefix: list[Cell] = []
            for entry in self.prefixes:
                prefix.extend(entry[1] if entry[2] else [BLANK] * len(entry[1]))
            while prefix and prefix[-1][0] == " ":
                prefix.pop()
            self.layout.rows.append(Row(prefix, self.last_src, self.block))
        self.gap = True
        self.block += 1

    def classes(self, *own: str) -> tuple[str, ...]:
        """The classes of every container the next row is inside, then *own*."""
        outer = tuple(name for group in self.inside for name in group)
        return outer + own

    def push(self, first: list[Cell], rest: list[Cell] | None = None,
             inside: tuple[str, ...] = ()) -> None:
        """A container: *first* before its first row, *rest* (blanks as wide,
        by default) before every other, *inside* on every cell within."""
        if rest is None:
            rest = [BLANK] * len(first)
        self.prefixes.append([first, rest, False])
        self.inside.append(inside)

    def pop(self) -> None:
        """Leave the innermost container."""
        if self.prefixes:
            self.prefixes.pop()
            self.inside.pop()

    def quote(self) -> None:
        """A quote's gutter pushed: every row inside starts ``│ ``."""
        self.open_block()
        self.gap = False
        gutter = _cells(self.glyphs.quote + " ", ("quote",))
        self.push(gutter, gutter, ("quote",))

    def finish(self) -> Layout:
        """The layout made, empty rows at its end dropped."""
        while self.layout.rows and not self.layout.rows[-1].cells:
            self.layout.rows.pop()
        return self.layout

    # -- blocks ---------------------------------------------------------------

    def heading(self, level: int, cells: list[Cell], src: int) -> None:
        """*cells* (classed ``heading h<level>`` by the caller), wrapped; the
        first two levels underlined."""
        self.open_block()
        text = "".join(" " if char == "\n" else char for char, _, _ in cells)
        self.layout.anchors[slug(text, self.slugs)] = len(self.layout.rows)
        rtl = _reads_rtl(cells)
        lines = _wrap(cells, self.room())
        for line in lines:
            self.emit(line, src, rtl)
        under = {1: self.glyphs.h1, 2: self.glyphs.h2}.get(level)
        if under:
            span = max((len(line) for line in lines), default=0)
            self.emit(_cells(under * span, self.classes("heading", f"h{level}", "underline")), src, rtl)

    def paragraph(self, cells: list[Cell], src: int, *, tight: bool = False) -> None:
        """*cells* wrapped to the room there is.  *tight*, a tight list item's
        text: no blank row before it when the item has just begun."""
        if tight and not self.gap:
            self.block += 1
            self.gap = True
        else:
            self.open_block()
        rtl = _reads_rtl(cells)
        for line in _wrap(cells, self.room()):
            self.emit(line, src, rtl)

    def rule(self, src: int) -> None:
        """A horizontal rule across the room left, a block of its own, from source offset *src*."""
        self.open_block()
        self.emit(_cells(self.glyphs.rule * self.room(), self.classes("rule")), src)

    def picture(self, rows: list[list[ScreenCell]], src: int) -> bool:
        """A picture: *rows* of cells painted as they are (a screenshot's,
        ``navigator/lib/help/ansi.py``), one layout row each.

        Never wrapped or cut: one wider than the room there is makes rows
        wider than the layout, as a code block's are, and whoever paints
        them scrolls sideways (Help does).  False, and nothing emitted, only
        when there are no rows, and the caller shows its alt text.
        """
        if not rows:
            return False
        self.open_block()
        classes = self.classes("picture")
        for cells in rows:
            self.emit([(char, classes, None) for char, _ in cells], src)
            self.layout.rows[-1].picture = list(cells)
        return True

    def code(self, lines: list[str], language: str, srcs: list[int]) -> None:
        """A code block: indented, never wrapped, coloured as *language* (a
        Pygments name, "" for none), each line at its own source offset."""
        self.open_block()
        lines = [line.expandtabs(TAB_SIZE) for line in lines]
        spans = highlight.lex_text(language, lines) if language else [[] for _ in lines]
        base = self.classes("code", "block")
        room = self.room()
        indent = [(" ", base, None)] * CODE_INDENT
        for number, line in enumerate(lines):
            cells: list[Cell] = []
            for position, char in enumerate(line):
                classes = base
                for start, end, token_classes in spans[number] if number < len(spans) else ():
                    if start <= position < end:
                        classes = base + ("token",) + token_classes
                        break
                cells.extend(_cells(char, classes))
            row = indent + cells
            row.extend([(" ", base, None)] * max(0, room - len(row)))
            self.emit(row, srcs[number] if number < len(srcs) else self.last_src)

    def table(self, rows: list[tuple[int, bool, list[list[Cell]]]], aligns: list[str]) -> None:
        """*rows* -- each ``(src, is_head, cells)`` -- drawn in box characters
        at the widths that fit, the widest column shrunk first."""
        columns = max((len(cells) for _, _, cells in rows), default=0)
        if columns == 0:
            return
        self.open_block()
        aligns = list(aligns) + ["left"] * (columns - len(aligns))
        widths = [1] * columns
        for _, _, cells in rows:
            for column, cell in enumerate(cells):
                widths[column] = max(widths[column], len(cell))
        # Each column is a blank either side and a line after: shrink the
        # widest until the table fits.
        fit = self.room() - 1 - 3 * columns
        while sum(widths) > max(fit, columns) and max(widths) > 1:
            widest = widths.index(max(widths))
            widths[widest] -= 1
        box = self.glyphs.box
        across, down = box[0], box[1]
        frame = self.classes("table")

        def line(left: str, middle: str, right: str) -> list[Cell]:
            text = left + middle.join(across * (width + 2) for width in widths) + right
            return _cells(text, frame)

        self.emit(line(box[2], box[8], box[3]), rows[0][0])
        for number, (src, is_head, cells) in enumerate(rows):
            cells = cells + [[] for _ in range(columns - len(cells))]
            wrapped = [_wrap(cell, widths[column]) for column, cell in enumerate(cells)]
            height = max(len(pieces) for pieces in wrapped)
            for y in range(height):
                out = _cells(down, frame)
                for column, pieces in enumerate(wrapped):
                    piece = pieces[y] if y < len(pieces) else []
                    spare = widths[column] - len(piece)
                    fill = (" ", frame + (("th",) if is_head else ()), None)
                    left = {"right": spare, "center": spare // 2}.get(aligns[column], 0)
                    out.append(fill)
                    out.extend([fill] * left + piece + [fill] * (spare - left))
                    out.append(fill)
                    out.extend(_cells(down, frame))
                self.emit(out, src)
            if is_head and (number + 1 < len(rows) and not rows[number + 1][1]):
                self.emit(line(box[6], box[10], box[7]), rows[number + 1][0])
        self.emit(line(box[4], box[9], box[5]), rows[-1][0])


def line_starts(data: bytes) -> list[int]:
    """The byte offset of every line of *data*."""
    starts = [0]
    find = data.find
    at = find(b"\n")
    while at >= 0:
        starts.append(at + 1)
        at = find(b"\n", at + 1)
    return starts


def decode(data: bytes, codec: str = "utf-8") -> str:
    """*data* as text, as the viewer reads it: an undecodable byte in UTF-8
    replaced, a one-byte code page's every byte a character."""
    return data.decode(codec, errors="replace")
