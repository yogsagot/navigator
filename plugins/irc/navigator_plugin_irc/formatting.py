"""mIRC's formatting codes: what a message's bytes say about bold, colour and the rest.

``\\x02`` bold, ``\\x1d`` italic, ``\\x1f`` underline, ``\\x1e`` strikethrough,
``\\x11`` monospace, ``\\x16`` reverse, ``\\x0f`` all off; ``\\x03`` colour
(``\\x03fg`` or ``\\x03fg,bg``, one or two digits each, alone: colours off) and
``\\x04`` the same in hex (``\\x04RRGGBB[,RRGGBB]``), as
https://modern.ircdocs.horse/formatting describes them.

:func:`spans` turns a text into :class:`Span` runs -- a colour is kept as
mIRC's number (0-98; 99 is "default") or a ``#rrggbb`` string, the window
deciding how the terminal shows it -- with each URL found in the text marked
as a link.  :func:`strip` leaves the plain text, for logs and highlights.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, replace

__all__ = ["BOLD", "COLOUR", "COLOURS", "HEX", "ITALIC", "MONOSPACE", "RESET", "REVERSE", "STRIKE", "Span",
           "UNDERLINE", "colour_hex", "links", "spans", "strip", "typed"]

BOLD, ITALIC, UNDERLINE, STRIKE, MONOSPACE, REVERSE, RESET = "\x02", "\x1d", "\x1f", "\x1e", "\x11", "\x16", "\x0f"
COLOUR, HEX = "\x03", "\x04"
_TOGGLES = {BOLD: "bold", ITALIC: "italic", UNDERLINE: "underline", STRIKE: "strike", MONOSPACE: "monospace",
            REVERSE: "reverse"}
_CODES = set(_TOGGLES) | {RESET, COLOUR, HEX}

#: mIRC's 99 colours as ``rrggbb``: 0-15 the classic sixteen, 16-98 the extended table.
COLOURS: tuple[str, ...] = (
    "ffffff", "000000", "00007f", "009300", "ff0000", "7f0000", "9c009c", "fc7f00",
    "ffff00", "00fc00", "009393", "00ffff", "0000fc", "ff00ff", "7f7f7f", "d2d2d2",
    "470000", "472100", "474700", "324700", "004700", "00472c", "004747", "002747", "000047", "2e0047", "470047",
    "47002a",
    "740000", "743a00", "747400", "517400", "007400", "007449", "007474", "004074", "000074", "4b0074", "740074",
    "740045",
    "b50000", "b56300", "b5b500", "7db500", "00b500", "00b571", "00b5b5", "0063b5", "0000b5", "7500b5", "b500b5",
    "b5006b",
    "ff0000", "ff8c00", "ffff00", "b2ff00", "00ff00", "00ffa0", "00ffff", "008cff", "0000ff", "a500ff", "ff00ff",
    "ff0098",
    "ff5959", "ffb459", "ffff71", "cfff60", "6fff6f", "65ffc9", "6dffff", "59b4ff", "5959ff", "c459ff", "ff66ff",
    "ff59bc",
    "ff9c9c", "ffd39c", "ffff9c", "e2ff9c", "9cff9c", "9cffdb", "9cffff", "9cd3ff", "9c9cff", "dc9cff", "ff9cff",
    "ff94d3",
    "000000", "131313", "282828", "363636", "4d4d4d", "656565", "818181", "9f9f9f", "bcbcbc", "e2e2e2", "ffffff",
)
#: A colour number that means "the default", in either place.
DEFAULT = 99

#: A URL in a message: a scheme the desktop opens, or ``www.``; what closes a sentence is left out below.
_URL = re.compile(r"""(?:(?:https?|ftps?|irc|ircs)://|www\.)[^\s<>"'\x00-\x1f]+""", re.IGNORECASE)
_URL_TAIL = ".,;:!?'\""
_PAIRS = {")": "(", "]": "[", "}": "{", ">": "<"}

Colour = int | str | None


@dataclass(frozen=True)
class Span:
    """A run of text in one look.  *fg*/*bg*: a mIRC colour number, ``"#rrggbb"``, or None for the default."""

    text: str
    bold: bool = False
    italic: bool = False
    underline: bool = False
    strike: bool = False
    monospace: bool = False
    reverse: bool = False
    fg: Colour = None
    bg: Colour = None
    #: The URL this run opens, when it is one.
    link: str = ""

    def look(self) -> tuple:
        """Everything but the text: two spans with the same look can be one."""
        return (self.bold, self.italic, self.underline, self.strike, self.monospace, self.reverse, self.fg,
                self.bg, self.link)


def colour_hex(colour: Colour) -> str | None:
    """*colour* as ``#rrggbb``, or None for the default."""
    if colour is None:
        return None
    if isinstance(colour, str):
        return colour
    return "#" + COLOURS[colour] if 0 <= colour < len(COLOURS) else None


def _digits(text: str, at: int) -> tuple[int | None, int]:
    """One or two digits at *at*: their number and where they end."""
    end = at
    while end < len(text) and end - at < 2 and text[end].isdigit():
        end += 1
    return (int(text[at:end]), end) if end > at else (None, at)


def _hexes(text: str, at: int) -> tuple[str | None, int]:
    word = text[at:at + 6]
    if len(word) == 6 and all(char in "0123456789abcdefABCDEF" for char in word):
        return "#" + word.lower(), at + 6
    return None, at


def _number(value: int | None) -> Colour:
    return None if value is None or value == DEFAULT or value >= len(COLOURS) else value


def _styled(text: str) -> list[Span]:
    """*text*'s runs by its codes alone, links not yet found."""
    out: list[Span] = []
    look = Span("")
    chunk: list[str] = []

    def flush() -> None:
        if chunk:
            out.append(replace(look, text="".join(chunk)))
            chunk.clear()

    index = 0
    while index < len(text):
        char = text[index]
        if char not in _CODES:
            chunk.append(char)
            index += 1
            continue
        flush()
        index += 1
        if char in _TOGGLES:
            name = _TOGGLES[char]
            look = replace(look, **{name: not getattr(look, name)})
        elif char == RESET:
            look = Span("")
        elif char == COLOUR:
            fg, index = _digits(text, index)
            if fg is None:
                look = replace(look, fg=None, bg=None)
                continue
            bg, after = None, index
            if index + 1 < len(text) and text[index] == "," and text[index + 1].isdigit():
                bg, after = _digits(text, index + 1)
            index = after
            look = replace(look, fg=_number(fg), bg=_number(bg) if bg is not None else look.bg)
        else:  # HEX
            fg, index = _hexes(text, index)
            if fg is None:
                look = replace(look, fg=None, bg=None)
                continue
            bg, after = None, index
            if index < len(text) and text[index] == ",":
                bg, after = _hexes(text, index + 1)
            index = after if bg is not None else index
            look = replace(look, fg=fg, bg=bg if bg is not None else look.bg)
    flush()
    return out


def _url_end(url: str) -> str:
    """*url* without what ends the sentence round it: a full stop, a comma, an unpaired bracket."""
    while url:
        last = url[-1]
        if last in _URL_TAIL:
            url = url[:-1]
        elif last in _PAIRS and url.count(_PAIRS[last]) < url.count(last):
            url = url[:-1]
        else:
            break
    return url


def links(text: str) -> list[tuple[int, int, str]]:
    """Each URL in plain *text*: ``(start, end, target)``, ``www.`` given ``https://``."""
    found = []
    for match in _URL.finditer(text):
        url = _url_end(match.group(0))
        if len(url) < 5:
            continue
        target = "https://" + url if url.lower().startswith("www.") else url
        found.append((match.start(), match.start() + len(url), target))
    return found


def spans(text: str) -> list[Span]:
    """*text* as runs of one look each, URLs marked as links, neighbours of one look joined."""
    runs = _styled(text)
    plain = "".join(run.text for run in runs)
    marks = links(plain)
    if marks:
        cut: list[Span] = []
        at = 0
        for run in runs:
            start, end = at, at + len(run.text)
            edges = sorted({start, end} | {edge for s, e, _ in marks for edge in (s, e) if start < edge < end})
            for left, right in zip(edges, edges[1:]):
                target = next((url for s, e, url in marks if s <= left and right <= e), "")
                cut.append(replace(run, text=plain[left:right], link=target))
            at = end
        runs = cut
    joined: list[Span] = []
    for run in runs:
        if joined and joined[-1].look() == run.look():
            joined[-1] = replace(joined[-1], text=joined[-1].text + run.text)
        elif run.text:
            joined.append(run)
    return joined


def strip(text: str) -> str:
    """*text* without its formatting codes: what is logged, searched and highlighted on."""
    return "".join(run.text for run in _styled(text))


def typed(text: str) -> str:
    """*text* as typed, its ``%B``-style marks (``%B`` bold, ``%C`` colour, ``%I`` italic, ``%U`` underline,
    ``%R`` reverse, ``%O`` off, ``%%`` a percent sign) turned into mIRC's codes -- what the input line sends,
    since a terminal's Ctrl+B or Ctrl+K are Navigator's own keys."""
    marks = {"B": BOLD, "C": COLOUR, "I": ITALIC, "U": UNDERLINE, "R": REVERSE, "O": RESET, "%": "%"}
    out, index = [], 0
    while index < len(text):
        char = text[index]
        if char == "%" and index + 1 < len(text) and text[index + 1] in marks:
            out.append(marks[text[index + 1]])
            index += 2
        else:
            out.append(char)
            index += 1
    return "".join(out)
