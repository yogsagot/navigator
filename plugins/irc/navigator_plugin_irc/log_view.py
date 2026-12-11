"""A tab's lines on screen: time, nick, then the text, wrapped to the width with its colours.

:class:`MessageLog` is a ``ListViewer`` whose items are display rows: each
:class:`~navigator_plugin_irc.session.Line` the tab holds is laid out by
:func:`layout` into one or more :class:`Row` -- the first with the time and
the nick, the rest indented under the text -- whenever the lines or the width
change.  A row keeps *roles* (``time``, ``nick3``, ``text``...) and mIRC's
formatting, not styles: the stylesheet's parts are looked up when it is
painted, so a theme change needs no new layout.

It takes no focus (the input line has it) and has no cursor to show: it stays
at the bottom while it is there, and stays where it was scrolled to when it is
not -- a line arriving then is counted in :attr:`MessageLog.unseen`.
"""

from __future__ import annotations

import zlib
from dataclasses import dataclass
from typing import Any

from navkit.bidi import display_width
from navkit.i18n import tr, tr_n
from navkit.screen import Surface
from navkit.style import Style
from navml.widgets.dialog.list_viewer import ListViewer

from navigator_plugin_irc.formatting import Span, spans
from navigator_plugin_irc.session import Line

__all__ = ["MessageLog", "NICK_COLOURS", "Piece", "Row", "layout", "nick_role"]

#: How many colours nicks are spread over: the ``nick0``..``nick7`` parts.
NICK_COLOURS = 8
#: mIRC's sixteen colours as the terminal's sixteen: white, black, blue, green, light red, red (brown)...
_ANSI = (15, 0, 4, 2, 9, 1, 5, 3, 11, 10, 6, 14, 12, 13, 8, 7)
#: The kinds shown as events -- a ``*`` in the nick column, the line in the event colour.
EVENTS = ("join", "part", "quit", "kick", "nick", "topic", "mode", "info", "ctcp")


@dataclass(frozen=True)
class Piece:
    """Some text of a row: *role* names the part it is painted in, *span* mIRC's formatting when it has any."""

    text: str
    role: str
    span: Span | None = None


@dataclass(frozen=True)
class Row:
    pieces: tuple[Piece, ...]
    #: Which of the tab's lines it shows, and whether it is that line's first row.
    line: int = 0
    first: bool = True
    highlight: bool = False


def nick_role(nick: str) -> str:
    """The part a nick is painted in: the same nick always the same of :data:`NICK_COLOURS`."""
    return f"nick{zlib.crc32(nick.lower().encode('utf-8')) % NICK_COLOURS}"


def _head(line: Line, timestamp: str) -> list[Piece]:
    """The time and the nick column of *line*'s first row."""
    pieces: list[Piece] = []
    if timestamp:
        pieces.append(Piece(line.time.astimezone().strftime(timestamp) + " ", "time"))
    if line.kind == "message":
        pieces.append(Piece(f"<{line.nick}> ", "own" if line.own else nick_role(line.nick)))
    elif line.kind == "action":
        pieces.append(Piece("* ", "action"))
        pieces.append(Piece(line.nick + " ", "own" if line.own else nick_role(line.nick)))
    elif line.kind == "notice":
        pieces.append(Piece(f"-{line.nick}- " if line.nick else "-- ", "notice"))
    elif line.kind == "error":
        pieces.append(Piece("!! ", "error"))
    else:
        pieces.append(Piece("* ", "event"))
    return pieces


def _body_role(line: Line) -> str:
    if line.kind == "error":
        return "error"
    if line.kind in EVENTS:
        return "event"
    if line.kind == "notice":
        return "notice"
    return "action" if line.kind == "action" else "text"


def _cut(text: str, room: int) -> int:
    """How many characters of *text* fit in *room* cells, at least one."""
    used = 0
    for index, char in enumerate(text):
        used += display_width(char)
        if used > room:
            return max(1, index)
    return len(text)


def layout(lines: tuple[Line, ...] | list[Line], width: int, *, timestamp: str = "%H:%M",
           colours: bool = True) -> list[Row]:
    """*lines* as rows *width* cells wide: wrapped at a space where there is one -- a word that does not fit
    starts the next row, one longer than a row is cut -- continuation rows indented under the text (a third of
    the width at most)."""
    rows: list[Row] = []
    width = max(width, 10)
    for number, line in enumerate(lines):
        head = _head(line, timestamp)
        indent = min(sum(display_width(piece.text) for piece in head), width // 3)
        role = _body_role(line)
        formatted = colours and line.kind in ("message", "action", "notice")
        body = spans(line.text) if formatted else [Span(_plain(line.text))]
        current: list[Piece] = list(head)
        room = width - sum(display_width(piece.text) for piece in head)
        has_text = False
        first = True

        def wrap() -> None:
            nonlocal current, room, has_text, first
            rows.append(Row(tuple(current), number, first, line.highlight))
            first, has_text = False, False
            current, room = [Piece(" " * indent, "text")], width - indent

        for span in body:
            text = span.text
            while text:
                if room <= 0:
                    wrap()
                    text = text.lstrip(" ")
                    if not text:
                        break
                take, rest = _cut(text, room), None
                if take < len(text):
                    space = text.rfind(" ", 0, take + 1)
                    if space >= 0:
                        take, rest = space, text[space + 1:]  # the row ends before the space, which goes
                    else:
                        word = text.split(" ", 1)[0]
                        if has_text and display_width(word) <= width - indent:
                            wrap()  # the word starts the next row
                            continue
                piece = text[:take]
                if piece:
                    current.append(Piece(piece, role, span if formatted else None))
                    room -= display_width(piece)
                    has_text = True
                text = text[take:] if rest is None else rest
                if text:
                    room = 0
        rows.append(Row(tuple(current), number, first, line.highlight))
    return rows


def _plain(text: str) -> str:
    from navigator_plugin_irc.formatting import strip

    return strip(text)


def _colour(value: Any) -> Any:
    """A mIRC colour as navkit's: the first sixteen the terminal's own, the rest and hex as RGB."""
    if value is None:
        return None
    if isinstance(value, int):
        if value < 16:
            return _ANSI[value]
        from navigator_plugin_irc.formatting import COLOURS

        hexes = COLOURS[value]
        return (int(hexes[0:2], 16), int(hexes[2:4], 16), int(hexes[4:6], 16))
    return (int(value[1:3], 16), int(value[3:5], 16), int(value[5:7], 16))


class MessageLog(ListViewer):
    """One tab's lines; see the module."""

    #: The input line keeps the keyboard; the lines scroll with PgUp and PgDn from it.
    accepts_focus = False

    parts = ListViewer.parts + ("time", "text", "own", "action", "notice", "event", "error", "highlight", "link",
                                "more") + tuple(f"nick{index}" for index in range(NICK_COLOURS))

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.page_keys = False
        #: The lines shown, as the tab holds them.
        self.lines: tuple[Line, ...] = ()
        self.timestamp = "%H:%M"
        self.colours = True
        #: Whether the bottom is shown: new lines scroll into view while it is.
        self.following = True
        #: Lines arrived while scrolled up.
        self.unseen = 0
        self._laid_width = -1

    # -- what it shows ----------------------------------------------------------------------------

    def show(self, lines: tuple[Line, ...], *, follow: bool | None = None) -> None:
        """*lines* shown, laid out again; *follow* (else as it was) whether the bottom is kept in view."""
        added = len(lines) - len(self.lines) if lines[:len(self.lines)] == self.lines else 0
        self.lines = lines
        if follow is not None:
            self.following = follow
            self.unseen = 0
        elif not self.following and added > 0:
            self.unseen += added
        self._relayout()

    def _relayout(self) -> None:
        width = self.inner_width
        self._laid_width = width
        self.items = layout(self.lines, width, timestamp=self.timestamp, colours=self.colours)
        if self.following:
            self.scroll = max(0, len(self.items) - self.rows)

    def _follow_cursor(self) -> None:
        """The list's own following, here: laid out again when the width changed, the bottom kept in view."""
        width, rows = self.inner_width, self.rows
        if width != self._laid_width:
            self._relayout()
        elif self.following:
            self.scroll = max(0, len(self.items) - rows)

    def scroll_by(self, delta: int) -> None:
        """*delta* rows up (negative) or down; at the bottom again, it follows."""
        bottom = max(0, len(self.items) - self.rows)
        self.scroll = min(max(0, self.scroll + delta), bottom)
        self.following = self.scroll >= bottom
        if self.following:
            self.unseen = 0

    def to_bottom(self) -> None:
        self.scroll_by(len(self.items))

    async def on_mouse_click(self, event: Any) -> bool:
        if event.button in ("wheel_up", "wheel_down"):
            self.scroll_by(-3 if event.button == "wheel_up" else 3)
            return True
        return await super().on_mouse_click(event)

    # -- painting ---------------------------------------------------------------------------------

    def row_selected(self, index: int) -> bool:
        return False

    def _style(self, piece: Piece, highlight: bool) -> Style:
        role = piece.role
        if highlight and role in ("text", "action"):
            role = "highlight"
        look = self.part_style(role)
        span = piece.span
        if span is not None:
            changes: dict[str, Any] = {}
            if span.bold:
                changes["bold"] = True
            if span.italic:
                changes["italic"] = True
            if span.underline:
                changes["underline"] = True
            if span.strike:
                changes["strike"] = True
            if span.reverse:
                changes["reverse"] = not look.reverse
            if span.fg is not None:
                changes["fg"] = _colour(span.fg)
            if span.bg is not None:
                changes["bg"] = _colour(span.bg)
            if span.link:
                link = self.part_style("link")
                changes.setdefault("fg", link.fg)
                changes["underline"] = True
                changes["link"] = span.link
            if changes:
                look = look.derive(**changes)
        return look

    def render_row(self, surface: Surface, y: int, index: int, item: Any) -> None:
        runs = [(piece.text, self._style(piece, item.highlight)) for piece in item.pieces]
        surface.draw_runs(self.inset, y, runs, self.inner_width)

    def render(self, surface: Surface) -> None:
        super().render(surface)
        if not self.following and self.height:
            text = " " + (tr_n("{n} more below", "{n} more below", self.unseen) if self.unseen
                          else tr("more below")) + " "
            surface.draw_text(max(0, self.inner_width - display_width(text)), self.height - 1, text,
                              self.part_style("more"))
