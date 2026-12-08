"""ANSI terminal handling: raw mode, screen setup and input decoding.

:class:`Terminal` owns the tty -- putting it into raw mode on the way in and
restoring it on the way out -- while :class:`InputParser` turns the resulting
byte stream into :mod:`navkit.events` objects.

The parser is fed incrementally and keeps whatever it cannot yet decode, so a
sequence split across two reads is decoded correctly once the rest arrives.
"""

from __future__ import annotations

import base64
import binascii
import codecs
import fcntl
import os
import re
import select
import struct
import sys
import termios
import time
import tty
import unicodedata
from dataclasses import replace
from typing import IO

from navkit import graphemes, keyboard
from navkit.capabilities import TerminalInfo, is_utf8
from navkit.events import (
    Event,
    FocusEvent,
    KeyEvent,
    KeyReleaseEvent,
    ModifiersEvent,
    MouseClickEvent,
    PasteEvent,
    TerminalReplyEvent,
)

ALT_SCREEN_ON = "\x1b[?1049h"
ALT_SCREEN_OFF = "\x1b[?1049l"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
#: Cursor shapes, as DECSCUSR (``CSI Ps SP q``) spells them.  ``default`` is
#: the terminal's own configured shape, and is what navkit asks for unless a
#: widget says otherwise -- a caret that ignored the user's setting for no
#: reason would be the rudest thing in the library.
CURSOR_SHAPES = {
    "default": 0,
    "blink-block": 1,
    "block": 2,
    "blink-underline": 3,
    "underline": 4,
    "blink-bar": 5,
    "bar": 6,
}
CURSOR_SHAPE_RESET = "\x1b[0 q"
#: The cursor's colour back to the terminal's own (OSC 112).
CURSOR_COLOR_RESET = "\x1b]112\x1b\\"
AUTOWRAP_OFF = "\x1b[?7l"
AUTOWRAP_ON = "\x1b[?7h"
#: Save and restore the window title, icon name included (xterm's window ops).
TITLE_PUSH = "\x1b[22;0t"
TITLE_POP = "\x1b[23;0t"
def place_cursor(x: int, y: int, shape: str = "default") -> str:
    """Put the terminal's own cursor at *x*, *y* and show it.

    Zero-based, like everything else in navkit; the escape is one-based.  The
    shape is emitted first, because a terminal that does not know DECSCUSR
    ignores it and one that does should have applied it before the cursor
    appears.
    """
    out = ""
    code = CURSOR_SHAPES.get(shape, 0)
    if code:
        out += f"\x1b[{code} q"
    return out + f"\x1b[{y + 1};{x + 1}H" + SHOW_CURSOR


def cursor_color(rgb: tuple[int, int, int] | None) -> str:
    """OSC 12 painting the terminal's cursor *rgb*, or OSC 112 for its own colour.

    A colour rather than a shape because DECSCUSR has no thickness: a thin
    bar is found by its colour.  The sequence takes a colour, never a palette
    index, so the caller resolves one first (:meth:`TerminalInfo.rgb`).
    """
    if rgb is None:
        return CURSOR_COLOR_RESET
    r, g, b = rgb
    return f"\x1b]12;rgb:{r:02x}/{g:02x}/{b:02x}\x1b\\"


# 1000: report button presses, 1002: also report drags, 1003: also report plain
# motion, 1006: report them in the unambiguous SGR format.
# Plain motion is what makes ``:hovered`` possible; the application keeps it
# to itself, so no widget sees the extra traffic.
# ``CSI > 1 s`` is xterm's XTSHIFTESCAPE: Shift+click is reported to the
# application instead of starting the terminal's own selection (xterm,
# Ghostty under its default ``mouse-shift-capture``); ``CSI > 0 s`` gives it
# back.  A terminal without it ignores it -- VTE's (xfce4-terminal, GNOME
# Terminal) and kitty's always keep Shift+click for themselves.
MOUSE_ON = "\x1b[?1000h\x1b[?1002h\x1b[?1003h\x1b[?1006h\x1b[>1s"
MOUSE_OFF = "\x1b[>0s\x1b[?1006l\x1b[?1003l\x1b[?1002l\x1b[?1000l"
PASTE_ON = "\x1b[?2004h"
PASTE_OFF = "\x1b[?2004l"
# The kitty keyboard protocol, pushed onto the terminal's own stack of flags
# and popped again: 1 disambiguates, 2 reports releases and repeats, 4 the
# shifted key, 8 every key -- a bare modifier included -- as an escape, 16 the
# text a key produces.  2 and 8 are the point: they are the only way a terminal
# says a modifier is *held*.  A terminal that does not know the sequence
# ignores it, so it is pushed without asking first.
KEYBOARD_ON = "\x1b[>31u"
KEYBOARD_OFF = "\x1b[<u"
# xterm's modifyOtherKeys at level 1, and back to the terminal's default: a
# key with no legacy encoding of its own (Ctrl+Enter, Ctrl+Shift+letter,
# Ctrl+digit) arrives as ``CSI 27 ; mod ; code ~`` -- or, with xterm's
# formatOtherKeys or tmux's ``extended-keys-format csi-u``, as ``CSI code ;
# mod u`` -- instead of as the plain key it would otherwise be folded into.
# The kitty push above is what most terminals answer; this is for those
# that never will, tmux first: it ignores the push, and sends extended keys
# (``extended-keys on``) only to a program that asks this way.  Neither form
# reports a release.  A terminal that speaks both lets the kitty flags win.
MODIFY_KEYS_ON = "\x1b[>4;1m"
MODIFY_KEYS_OFF = "\x1b[>4m"
# Focus reporting: ``CSI I`` and ``CSI O`` as the terminal's window gains and
# loses the focus.  The held modifiers need it -- a release that happens in
# another window never arrives, and losing the focus is the cue to forget what
# was held -- and so does a notification, which is only worth sending to a
# desktop where nobody is looking at this terminal.  Its own flag
# (``TerminalInfo.focus_reports``), so a legacy keyboard still gets it.
FOCUS_ON = "\x1b[?1004h"
FOCUS_OFF = "\x1b[?1004l"
# Application keypad mode (DECKPAM) and back (DECKPNM).  The only way a
# terminal without the kitty protocol tells the keypad's ``+`` from the other
# one: it sends ``SS3 k`` instead of the character.  A kitty-protocol terminal
# reports the keypad by its own codes and ignores this.
KEYPAD_ON = "\x1b="
KEYPAD_OFF = "\x1b>"
CLEAR_SCREEN = "\x1b[H\x1b[2J"
# ECMA-48's Bi-Directional Support Mode: reset is explicit (cells stay where
# they are written), set is implicit (the terminal reorders a line as it sees
# fit), which is VTE's default and tears apart a screen of windows.  Navigator
# lays right-to-left text out itself (navkit.bidi), so it asks for explicit
# while it owns the screen.  VTE keeps the mode per line, from when the line
# is made, so it goes out before the screen is cleared.  A terminal without
# bidi ignores it.
BIDI_EXPLICIT = "\x1b[8l"
BIDI_IMPLICIT = "\x1b[8h"
# Terminals that reorder a line whatever BDSM says, each with its own switch
# (probed, Oct 2026): Konsole's profile key through OSC 50, mlterm's
# Complex Text Layout through OSC 5379.  Neither can be asked what it was, so
# leaving turns it back on -- both defaults.
BIDI_SWITCHES = {
    "konsole": ("\x1b]50;BidiRenderingEnabled=false\x07", "\x1b]50;BidiRenderingEnabled=true\x07"),
    "mlterm": ("\x1b]5379;use_ctl=false\x07", "\x1b]5379;use_ctl=true\x07"),
}
# OSC 4 rewrites one of the sixteen colour registers, OSC 104 with no argument
# puts all of them back.  This is the terminal's answer to what a DOS palette
# did to the VGA DAC, and the only way to reach a terminal that names nothing
# but the sixteen: pinning a colour cannot help when the terminal has no way to
# be told what the colour is.
PALETTE_RESET = "\x1b]104\x1b\\"

PASTE_START = b"\x1b[200~"
PASTE_END = b"\x1b[201~"
# The head of a terminal's answer to an OSC 52 clipboard query.  Only this
# OSC is decoded: ``ESC ]`` alone is also Alt+], and waiting for a terminator
# after every Alt+] would swallow what is typed next.
_CLIPBOARD_REPLY = b"\x1b]52;"
# An answer larger than this is not waited for any further: its bytes are
# dropped rather than held while the terminal keeps sending.
_CLIPBOARD_REPLY_MAX = 16 * 1024 * 1024
# The head of a kitty graphics protocol reply, ``ESC _ G ... ESC \``, and how
# long one may be: an ``OK`` or an error message, never more.
_GRAPHICS_REPLY = b"\x1b_G"
_GRAPHICS_REPLY_MAX = 4096
# A cursor position report, ``CSI row ; column R``: the answer to ``CSI 6 n``.
_CURSOR_REPORT = re.compile(rb"\x1b\[\d+;(\d+)R")
# How long Terminal.start waits for it, in seconds.
CLUSTER_ANSWER_TIMEOUT = 0.5
# Which protocol a terminal speaks, asked once (Terminal.query_graphics): a
# one-pixel kitty query with an id of its own, the cell size in pixels, and
# Primary Device Attributes last -- which every terminal answers, so its reply
# says the others have had their chance.  Attribute 4 in it is sixel.
GRAPHICS_QUERY_ID = 31
GRAPHICS_QUERY = (
    f"\x1b_Gi={GRAPHICS_QUERY_ID},s=1,v=1,a=q,t=d,f=24;AAAA\x1b\\"
    "\x1b[16t"
    "\x1b[c"
)


def clipboard_osc(text: str, *, primary: bool = False) -> str:
    """OSC 52: set the clipboard (``c``) or the primary selection (``p``)."""
    data = base64.b64encode(text.encode("utf-8")).decode("ascii")
    return f"\x1b]52;{'p' if primary else 'c'};{data}\x07"


#: The longest title and body a notification carries, in characters: enough
#: for a sentence naming a file, short of what a terminal might refuse.
NOTIFY_MAX = 256


def _notify_text(text: str, *, separators: str = "") -> str:
    """*text* safe inside an OSC: no control character, none of *separators*,
    on one line, and no longer than :data:`NOTIFY_MAX`."""
    clean = "".join(" " if ch < " " or "\x7f" <= ch <= "\x9f" or ch in separators else ch for ch in text)
    clean = " ".join(clean.split())
    return clean if len(clean) <= NOTIFY_MAX else clean[: NOTIFY_MAX - 1] + "\u2026"


def notify_osc(kind: str, title: str, body: str, *, multiplexer: str = "") -> str:
    """A desktop notification as the terminal is asked for it, or ``""``.

    *kind* ``"osc9"`` is iTerm2's ``OSC 9 ; text``, which carries one string,
    so the title leads it; ``"osc777"`` is urxvt's ``OSC 777 ; notify ;
    title ; body``, whose title may not hold a ``;``.  Inside tmux the
    sequence is wrapped in tmux's ``DCS`` passthrough, which reaches the
    terminal with ``allow-passthrough on`` and is dropped otherwise; inside
    screen, in screen's.
    """
    title = _notify_text(title, separators=";")
    body = _notify_text(body)
    if kind == "osc9":
        text = f"{title}: {body}" if title and body else title or body
        if text[:1].isdigit():
            # ``OSC 9 ; 4 ; ...`` and its siblings are ConEmu's and Windows
            # Terminal's commands (progress, tab colour), not a message.
            text = "\u200b" + text
        sequence = f"\x1b]9;{text}\x07"
    elif kind == "osc777":
        sequence = f"\x1b]777;notify;{title};{body}\x07"
    else:
        return ""
    if multiplexer == "tmux":
        return "\x1bPtmux;" + sequence.replace("\x1b", "\x1b\x1b") + "\x1b\\"
    if multiplexer == "screen":
        return f"\x1bP{sequence}\x1b\\"
    return sequence


def clipboard_query(*, primary: bool = False) -> str:
    """OSC 52 with ``?``: the terminal answers with the text, or not at all."""
    return f"\x1b]52;{'p' if primary else 'c'};?\x07"


def is_a_tty(*streams: IO[str]) -> bool:
    """True when every one of *streams* is a terminal.

    A free function rather than only a :class:`Terminal` property because the
    answer is wanted *before* a terminal exists: an application that states its
    own capabilities has to call :meth:`TerminalInfo.detect` first, and that
    needs to know.
    """
    try:
        return all(os.isatty(stream.fileno()) for stream in streams)
    except (OSError, ValueError):
        return False


def palette_sgr(palette: tuple[tuple[int, int, int], ...]) -> str:
    """The OSC 4 sequences setting the terminal's colour registers to *palette*."""
    return "".join(
        f"\x1b]4;{index};rgb:{r:02x}/{g:02x}/{b:02x}\x1b\\"
        for index, (r, g, b) in enumerate(palette)
    )


#: ``CSI <n> ~`` keys.
_TILDE_KEYS = {
    1: "home",
    2: "insert",
    3: "delete",
    4: "end",
    5: "pageup",
    6: "pagedown",
    7: "home",
    8: "end",
    11: "f1",
    12: "f2",
    13: "f3",
    14: "f4",
    15: "f5",
    17: "f6",
    18: "f7",
    19: "f8",
    20: "f9",
    21: "f10",
    23: "f11",
    24: "f12",
    29: "menu",
}

#: ``CSI <letter>`` and ``SS3 <letter>`` keys.
_LETTER_KEYS = {
    "A": "up",
    "B": "down",
    "C": "right",
    "D": "left",
    "E": "center",
    "F": "end",
    "H": "home",
    "P": "f1",
    "Q": "f2",
    "R": "f3",
    "S": "f4",
}

#: ``CSI <code> u`` keys that are not text.  The keypad is folded into the
#: keys it duplicates, as a legacy terminal does before it reaches us.
_KITTY_KEYS = {
    9: "tab",
    13: "enter",
    27: "escape",
    127: "backspace",
    57363: "menu",
    57414: "enter",
    57417: "left",
    57418: "right",
    57419: "up",
    57420: "down",
    57421: "pageup",
    57422: "pagedown",
    57423: "home",
    57424: "end",
    57425: "insert",
    57426: "delete",
    57427: "center",
}

#: The keypad's four operators, which are *not* folded: DOS Navigator's Gray
#: ``+``, ``-`` and ``*`` are keys of their own, and a program binding one must
#: be able to tell it from the ``+`` above the letters.  Each keeps its
#: ``char``, so wherever nothing binds it the key still types.
_KEYPAD_OPERATORS = {
    57410: ("kp_divide", "/"),
    57411: ("kp_multiply", "*"),
    57412: ("kp_minus", "-"),
    57413: ("kp_plus", "+"),
}

#: What the keypad sends in application keypad mode (DECKPAM, ``ESC =``) on a
#: terminal without the kitty protocol: ``SS3`` and a letter.  The operators
#: are named as above; everything else is folded into the key it duplicates,
#: as the kitty path folds it.
_SS3_KEYPAD = {
    "j": ("kp_multiply", "*"),
    "k": ("kp_plus", "+"),
    "m": ("kp_minus", "-"),
    "o": ("kp_divide", "/"),
    "l": (",", ","),
    "n": (".", "."),
    "X": ("=", "="),
    "M": ("enter", "\n"),
    **{chr(ord("p") + digit): (str(digit), str(digit)) for digit in range(10)},
}

#: What the keypad's text keys type.
_KITTY_KEYPAD = {
    **{57399 + digit: str(digit) for digit in range(10)},
    57409: ".",
    57410: "/",
    57411: "*",
    57412: "-",
    57413: "+",
    57415: "=",
    57416: ",",
}

#: The modifier keys themselves, and the modifier each one is -- ``None`` for
#: Super, Hyper, Meta and the level shifts, which navkit does not name.
_KITTY_MODIFIER_KEYS = {
    57441: "shift",
    57442: "ctrl",
    57443: "alt",
    57447: "shift",
    57448: "ctrl",
    57449: "alt",
    **{code: None for code in (57444, 57445, 57446, 57450, 57451, 57452, 57453, 57454)},
}

#: How many parameter bytes an SS3 key may carry before the parser stops
#: waiting for its final byte -- ``1;5`` is the longest any terminal sends.
_SS3_PARAMS_MAX = 4

#: A kitty event type: 1 press, 2 repeat, 3 release.
_RELEASE = 3

_CTRL_SYMBOLS = {0x1C: "\\", 0x1D: "]", 0x1E: "^", 0x1F: "_"}

_MOUSE_BUTTONS = {0: "left", 1: "middle", 2: "right"}
_WHEEL_BUTTONS = {0: "wheel_up", 1: "wheel_down", 2: "wheel_left", 3: "wheel_right"}


def _utf8_length(lead: int) -> int:
    """Return the length of the UTF-8 sequence starting with byte *lead*."""
    if lead < 0x80:
        return 1
    if lead >= 0xF0:
        return 4
    if lead >= 0xE0:
        return 3
    if lead >= 0xC0:
        return 2
    return 1  # stray continuation byte; consume it so we make progress


def _modifiers(param: int) -> tuple[bool, bool, bool]:
    """Decode an xterm modifier parameter into ``(ctrl, alt, shift)``.

    Only the three bits every terminal sends are read; :func:`_super` reads
    the kitty protocol's Super, and its Hyper, Meta, Caps Lock and Num Lock
    bits are ignored.
    """
    bits = max(0, param - 1)
    return bool(bits & 4), bool(bits & 2), bool(bits & 1)


def _super(param: int) -> bool:
    """Whether an xterm modifier parameter has the kitty protocol's Super bit.

    Read only from a key the terminal sent in the kitty form: legacy xterm
    spends the same bit on Meta, which navkit does not name.
    """
    return bool(max(0, param - 1) & 8)


def _held(param: int) -> frozenset[str]:
    """An xterm modifier parameter as the set :class:`ModifiersEvent` carries."""
    ctrl, alt, shift = _modifiers(param)
    return frozenset(
        name for name, on in (("ctrl", ctrl), ("alt", alt), ("shift", shift)) if on
    )


def _numbers(field: bytes) -> list[int]:
    """A ``:``-separated CSI parameter, an empty or non-numeric part as 0."""
    return [int(part) if part.isdigit() else 0 for part in field.split(b":")]


class InputParser:
    """Incremental decoder turning terminal input bytes into events."""

    def __init__(self) -> None:
        self._buf = bytearray()
        self._paste: bytearray | None = None
        self._incomplete = False
        #: The modifiers held down, as far as the kitty keyboard protocol has
        #: said.  Never touched by legacy input: a legacy Ctrl+F5 is followed
        #: by no release, so believing it would leave Ctrl held for good.
        self.modifiers: frozenset[str] = frozenset()
        #: Whether 0x08 is Ctrl+H rather than Backspace.  A legacy terminal
        #: sends one byte for Backspace and 0x08 for Ctrl+H, and which byte
        #: Backspace is depends on the terminal: 0x7F almost everywhere now
        #: (VTE, xterm, konsole), 0x08 on some.  Unknown, 0x08 stays
        #: Backspace, as it always was; the application sets this from
        #: :attr:`Terminal.erase` once the tty has said.
        self.ctrl_h = False
        #: Whether an unfinished ``ESC _ G`` is waited for as a kitty graphics
        #: reply rather than taken as Alt+_ and a G: only while the
        #: application waits for the answer to :meth:`Terminal.query_graphics`,
        #: every other graphics command being sent with replies turned off.
        #: A whole one is a reply whenever it arrives.
        self.answers_graphics = False
        #: Whether the terminal has shown that it reports releases -- a bare
        #: modifier key or an event type, which only the kitty protocol with
        #: its flags 2 and 8 sends.  Until then a ``CSI u`` key may be xterm's
        #: or tmux's extended form, which shares its spelling and reports no
        #: release: believing its modifiers held would leave them held for
        #: good, and its press would promise a release that never comes.
        self.reports_releases = False
        self._charset = "utf-8"
        self._decoder: codecs.IncrementalDecoder | None = None

    @property
    def charset(self) -> str:
        """What typed text and pastes arrive in (:attr:`TerminalInfo.charset`).
        Not UTF-8, each byte past ASCII goes through the charset's own
        decoder, which holds a multi-byte character's first bytes (EUC-JP,
        GBK) until the rest arrives, as UTF-8's wait does."""
        return self._charset

    @charset.setter
    def charset(self, name: str) -> None:
        self._charset = name
        self._decoder = None if is_utf8(name) else codecs.getincrementaldecoder(name)("replace")

    def _decode(self, data: bytes) -> str:
        """*data*, whole, in the charset: a paste."""
        return data.decode("utf-8" if self._decoder is None else self._charset, "replace")

    @property
    def pending_escape(self) -> bool:
        """True if the buffer holds an escape sequence that may still grow.

        A lone ``ESC`` byte is indistinguishable from the start of a longer
        sequence, so the caller resolves the ambiguity with a short timeout and
        then calls :meth:`flush`.
        """
        if self._buf.startswith(_CLIPBOARD_REPLY):
            # A clipboard answer still arriving: a slow terminal, or a big
            # clipboard, is not a lone ESC and must not be flushed as one.
            return False
        if self.answers_graphics and self._buf.startswith(_GRAPHICS_REPLY):
            return False
        return self._incomplete and bool(self._buf) and self._buf[0] == 0x1B

    def feed(self, data: bytes) -> list[Event]:
        """Decode *data*, returning every event it completes."""
        self._buf += data
        return self._parse()

    def flush(self) -> list[Event]:
        """Resolve a pending lone ``ESC`` into an escape key press."""
        if not self.pending_escape:
            return []
        self._incomplete = False
        if len(self._buf) >= 2 and self._buf[1] == 0x5D:
            # The start of a clipboard answer that never came: Alt+], and
            # whatever followed it typed as it was.
            del self._buf[:2]
            return [KeyEvent("]", "]", alt=True), *self._parse()]
        if len(self._buf) >= 2 and self._buf[1] == 0x5F:
            # Alt+_, typed while a graphics reply was awaited.
            del self._buf[:2]
            return [KeyEvent("_", "_", alt=True, base=keyboard.latin("_")), *self._parse()]
        del self._buf[:1]
        return [KeyEvent("escape"), *self._parse()]

    def _parse(self) -> list[Event]:
        events: list[Event] = []
        self._incomplete = False
        while self._buf:
            if self._paste is not None:
                if not self._parse_paste(events):
                    break
                continue
            byte = self._buf[0]
            if byte == 0x1B:
                consumed, event = self._parse_escape()
                if consumed == 0:
                    self._incomplete = True
                    break
                del self._buf[:consumed]
                if isinstance(event, list):
                    events.extend(event)
                elif event is not None:
                    events.append(event)
                continue
            if byte < 0x20 or byte == 0x7F:
                del self._buf[:1]
                events.append(_control_key(byte, ctrl_h=self.ctrl_h))
                continue
            if self._decoder is not None:
                # A legacy charset: the byte to its decoder, which answers
                # nothing while a multi-byte character is unfinished.
                del self._buf[:1]
                for char in self._decoder.decode(bytes((byte,))):
                    events.append(KeyEvent(char.lower(), char, shift=char.isupper()))
                continue
            length = _utf8_length(byte)
            if len(self._buf) < length:
                self._incomplete = True
                break
            raw = bytes(self._buf[:length])
            del self._buf[:length]
            char = raw.decode("utf-8", "replace")
            events.append(KeyEvent(char.lower(), char, shift=char.isupper()))
        return events

    def _parse_paste(self, events: list[Event]) -> bool:
        """Consume pasted text; return False if more input is needed."""
        assert self._paste is not None
        index = bytes(self._buf).find(PASTE_END)
        if index < 0:
            # Keep back enough bytes that a split end marker still matches.
            take = len(self._buf) - (len(PASTE_END) - 1)
            if take > 0:
                self._paste += self._buf[:take]
                del self._buf[:take]
            return False
        self._paste += self._buf[:index]
        del self._buf[: index + len(PASTE_END)]
        events.append(PasteEvent(self._decode(bytes(self._paste))))
        self._paste = None
        return True

    def _parse_escape(self) -> tuple[int, Event | list[Event] | None]:
        """Decode the escape sequence at the head of the buffer.

        Returns the number of bytes consumed -- zero when the sequence is not
        yet complete -- and the event it produced, if any.
        """
        buf = self._buf
        if len(buf) < 2:
            return 0, None
        second = buf[1]

        if second == 0x1B:
            # ESC ESC is one Escape key, not two.  Some terminals send the
            # pair for a single press, and mc's habit of double-tapping Esc
            # lands both inside the timeout: two keys would close a drop-down
            # and then the dialog under it.  Only an ESC that starts a
            # sequence of its own (ESC ESC [ A) is reported apart from it.
            if len(buf) > 2 and buf[2] in (0x5B, 0x4F):
                return 1, KeyEvent("escape")
            return 2, KeyEvent("escape")

        if second == 0x5B:  # CSI
            final = -1
            for index in range(2, len(buf)):
                if 0x40 <= buf[index] <= 0x7E:
                    final = index
                    break
            if final < 0:
                return 0, None
            body = bytes(buf[2:final])
            terminator = chr(buf[final])
            if body.startswith(b"<"):
                return final + 1, _mouse_event(body[1:], terminator)
            if terminator == "~" and body == b"200":
                self._paste = bytearray()
                return final + 1, None
            reply = _reply(body, terminator)
            if reply is not None:
                return final + 1, reply
            return final + 1, self._csi(body, terminator)

        if second == 0x5F:  # APC: a graphics reply, or Alt+_
            # A whole reply is taken whenever it comes, a late one included,
            # rather than typed; one still arriving is waited for only while
            # an answer is expected, since ESC _ alone is also Alt+_.
            head = bytes(buf[: len(_GRAPHICS_REPLY)])
            if self.answers_graphics and _GRAPHICS_REPLY.startswith(head) and len(head) < len(_GRAPHICS_REPLY):
                return 0, None
            if head == _GRAPHICS_REPLY:
                end = bytes(buf[:_GRAPHICS_REPLY_MAX]).find(b"\x1b\\")
                if end >= 0:
                    text = bytes(buf[len(_GRAPHICS_REPLY) : end]).decode("utf-8", "replace")
                    return end + 2, TerminalReplyEvent("graphics", text=text)
                if self.answers_graphics and len(buf) <= _GRAPHICS_REPLY_MAX:
                    return 0, None

        if second == 0x5D:  # OSC -- only a clipboard reply is one
            head = bytes(buf[: len(_CLIPBOARD_REPLY)])
            if _CLIPBOARD_REPLY.startswith(head) and len(head) < len(_CLIPBOARD_REPLY):
                return 0, None
            if head == _CLIPBOARD_REPLY:
                return self._clipboard_reply()

        if second == 0x4F:  # SS3, e.g. ESC O P for F1
            # Some terminals put a modifier between the two, the way CSI
            # does: ESC O 5 R is Ctrl+F3, and ESC O 1;5 R has been seen too.
            # Read up to the final byte and decode it as CSI would.
            final, limit = 2, min(len(buf), 2 + _SS3_PARAMS_MAX)
            while final < limit and buf[final] in b"0123456789;":
                final += 1
            if final >= len(buf):
                return 0, None
            keypad = _SS3_KEYPAD.get(chr(buf[final]))
            if keypad is not None:
                params = bytes(buf[2:final]).split(b";")
                mods = _numbers(params[-1])[0] or 1 if final > 2 else 1
                ctrl, alt, shift = _modifiers(mods)
                name, char = keypad
                return final + 1, KeyEvent(name, char, ctrl=ctrl, alt=alt, shift=shift)
            name = _LETTER_KEYS.get(chr(buf[final]))
            params = bytes(buf[2:final]).split(b";")
            if not name or final == 2:
                return final + 1, KeyEvent(name) if name else None
            ctrl, alt, shift = _modifiers(_numbers(params[-1])[0] or 1)
            return final + 1, KeyEvent(name, ctrl=ctrl, alt=alt, shift=shift)

        # Anything else is Alt plus whatever follows.
        if second < 0x20 or second == 0x7F:
            return 2, _control_key(second, alt=True, ctrl_h=self.ctrl_h)
        if self._decoder is not None:
            # A legacy charset: Alt with one byte's character (a
            # multi-byte one under Alt is not a key anybody types).
            length = 1
            char = self._decode(bytes(buf[1:2]))
        else:
            length = _utf8_length(second)
            if len(buf) < 1 + length:
                return 0, None
            char = bytes(buf[1 : 1 + length]).decode("utf-8", "replace")
        key = char.lower()
        return 1 + length, KeyEvent(
            key, char, alt=True, shift=char.isupper(), base=keyboard.latin(key)
        )


    def _clipboard_reply(self) -> tuple[int, Event | None]:
        """``ESC ] 52 ; <selection> ; <base64> BEL`` -- the clipboard, as a paste.

        The text a terminal hands back for :func:`clipboard_query` arrives as a
        :class:`~navkit.events.PasteEvent`, so a paste asked for and a paste
        the terminal made on its own go the one way.  An empty answer -- the
        terminal declined, or the clipboard is empty -- is no event at all.
        """
        buf = bytes(self._buf)
        bel, st = buf.find(b"\x07"), buf.find(b"\x1b\\")
        ends = [(i, 1) for i in (bel,) if i >= 0] + [(i, 2) for i in (st,) if i >= 0]
        if not ends:
            if len(buf) > _CLIPBOARD_REPLY_MAX:
                return len(buf), None
            return 0, None
        end, size = min(ends)
        _, _, data = buf[len(_CLIPBOARD_REPLY) : end].partition(b";")
        try:
            text = base64.b64decode(data, validate=False).decode("utf-8", "replace")
        except (ValueError, binascii.Error):
            text = ""
        return end + size, PasteEvent(text, origin="answer") if text else None

    def _csi(self, body: bytes, terminator: str) -> list[Event]:
        """Decode a non-mouse ``CSI`` sequence, legacy or kitty.

        The kitty keyboard protocol is recognised by what legacy input never
        sends -- a ``u`` terminator, or an event type after a ``:`` -- and only
        that form may move :attr:`modifiers` -- and only once the terminal
        has shown it reports releases (:attr:`reports_releases`), since
        xterm's and tmux's extended keys share the ``u`` spelling and report
        none.  A kitty press carries the whole held set, so each one also
        corrects a release that went missing.  xterm's other extended form,
        ``CSI 27 ; mod ; code ~``, is decoded as the same key.
        """
        fields = body.split(b";")
        if terminator in "IO" and body == b"":
            # Focus in, focus out.  Whatever was held when the focus left is
            # released somewhere this application will never hear about.
            if terminator == "O":
                return [*self._hold(frozenset()), FocusEvent(False)]
            return [FocusEvent(True)]
        key = _numbers(fields[0])
        mods = _numbers(fields[1]) if len(fields) > 1 else [1]
        param = mods[0] or 1
        kind = mods[1] if len(mods) > 1 else 1
        if len(mods) > 1:
            self.reports_releases = True
        if terminator == "~" and key[0] == 27 and len(fields) == 3:
            # modifyOtherKeys: a key, never a release or a held modifier.
            event = _kitty_key(_numbers(fields[2])[0], 0, param, "")
            return [event] if event is not None else []
        kitty = (terminator == "u" or len(mods) > 1) and self.reports_releases
        if terminator == "u":
            text = "".join(chr(c) for c in _numbers(fields[2]) if c) if len(fields) > 2 else ""
            code = key[0]
            if code in _KITTY_MODIFIER_KEYS:
                self.reports_releases = True
                return self._modifier_key(_KITTY_MODIFIER_KEYS[code], param, kind)
            event = _kitty_key(code, key[1] if len(key) > 1 else 0, param, text)
            base = key[2] if len(key) > 2 else 0
        else:
            base = 0
            event = _csi_key(body, terminator)
        if not kitty:
            if isinstance(event, KeyEvent):
                if terminator == "u" and _super(param):
                    # The ``u`` form spends that bit on Super whoever sent it.
                    event = replace(event, super_=True)
                event = _with_base(event, base)
            return [event] if event is not None else []
        out = self._hold(_held(param))
        if isinstance(event, KeyEvent):
            if _super(param):
                event = replace(event, super_=True)
            event = _with_base(event, base)
            if kind == _RELEASE:
                out.append(
                    KeyReleaseEvent(
                        event.key, event.char, ctrl=event.ctrl, alt=event.alt, shift=event.shift,
                        super_=event.super_,
                    )
                )
            else:
                out.append(replace(event, releases=True))
        return out

    def _modifier_key(self, name: str | None, param: int, kind: int) -> list[Event]:
        """A bare modifier pressed or released: the held set, and only that.

        The report's own modifier field is taken as the rest of the state, and
        the key's own modifier is then forced to what the event says, because
        the protocol leaves open whether a modifier counts itself.
        """
        held = set(_held(param))
        if name is not None:
            if kind == _RELEASE:
                held.discard(name)
            else:
                held.add(name)
        return self._hold(frozenset(held))

    def _hold(self, held: frozenset[str]) -> list[Event]:
        """Make *held* the held set, and say so if that changed it."""
        if held == self.modifiers:
            return []
        self.modifiers = held
        return [ModifiersEvent(held)]


def _with_base(event: KeyEvent, base: int) -> KeyEvent:
    """*event* with the Latin key it was pressed on, when that is a shortcut.

    kitty's base layout key (*base*, flag 4) where it sent one, else the
    position table.  Only under Ctrl, Alt or Super: a bare Hebrew letter is
    text, and must not reach a binding on the Latin key in its place.
    """
    if not (event.ctrl or event.alt or event.super_) or len(event.key) != 1:
        return event
    latin = chr(base).lower() if 0x20 < base < 0x7F else keyboard.latin(event.key)
    if latin is None or latin == event.key:
        return event
    return replace(event, base=latin)


def _kitty_key(code: int, shifted: int, param: int, text: str) -> KeyEvent | None:
    """A kitty ``CSI u`` key, as the legacy decoder would have reported it.

    The same key must reach a key table under the same name whichever way the
    terminal sent it, so this mirrors :func:`_control_key` and the text path
    of :meth:`InputParser._parse` rather than inventing a spelling: a capital
    is the lower-case key with ``shift`` and its ``char``, Ctrl+letter has no
    ``char``, Ctrl+Space is ``space``.  xterm's and tmux's extended keys come
    here too, and may send a shifted letter's capital where kitty sends the
    key: Ctrl+Shift+A is still ``a`` with both modifiers.
    """
    ctrl, alt, shift = _modifiers(param)
    name = _KITTY_KEYS.get(code)
    if name is not None:
        if name == "tab":
            return KeyEvent("tab", "\t", ctrl=ctrl, alt=alt, shift=shift)
        if name == "enter":
            return KeyEvent("enter", "\n", ctrl=ctrl, alt=alt, shift=shift)
        return KeyEvent(name, ctrl=ctrl, alt=alt, shift=shift)
    if code in _KEYPAD_OPERATORS:
        name, char = _KEYPAD_OPERATORS[code]
        return KeyEvent(name, char, ctrl=ctrl, alt=alt, shift=shift)
    if code in _KITTY_KEYPAD:
        code = ord(_KITTY_KEYPAD[code])
    if code < 0x20 or 0xE000 <= code <= 0xF8FF:
        return None  # F13 and beyond, the locks, media keys: nothing to name
    if code == 0x20 and ctrl:
        return KeyEvent("space", " ", ctrl=True, alt=alt, shift=shift)
    if ctrl:
        if 0x41 <= code <= 0x5A:
            return KeyEvent(chr(code).lower(), ctrl=True, alt=alt, shift=True)
        return KeyEvent(chr(code), ctrl=True, alt=alt, shift=shift)
    char = text or (chr(shifted) if shift and shifted else chr(code))
    return KeyEvent(char.lower(), char, alt=alt, shift=char.isupper())


def _reply(body: bytes, terminator: str) -> Event | None:
    """A terminal's answer that arrives as a ``CSI`` sequence, or None.

    Primary Device Attributes (``CSI ? 62 ; 4 ; ... c``) and the cell size
    (``CSI 6 ; height ; width t``): no key is ever sent either way.
    """
    if terminator == "c" and body.startswith(b"?"):
        return TerminalReplyEvent("da1", tuple(int(p) for p in body[1:].split(b";") if p.isdigit()))
    if terminator == "t" and body.startswith(b"6;"):
        numbers = [int(p) for p in body.split(b";") if p.isdigit()]
        if len(numbers) == 3:
            return TerminalReplyEvent("cell", tuple(numbers[1:]))
    return None


def _csi_key(body: bytes, terminator: str) -> Event | None:
    """Decode a legacy key ``CSI`` sequence (a kitty event type is tolerated)."""
    params = [_numbers(p)[0] for p in body.split(b";")] or [0]
    modifier = params[1] if len(params) > 1 else 1
    ctrl, alt, shift = _modifiers(modifier)

    if terminator == "~":
        name = _TILDE_KEYS.get(params[0])
        return KeyEvent(name, ctrl=ctrl, alt=alt, shift=shift) if name else None
    if terminator == "Z":  # shift+tab
        return KeyEvent("tab", "\t", shift=True)
    name = _LETTER_KEYS.get(terminator)
    if name is None:
        return None
    return KeyEvent(name, ctrl=ctrl, alt=alt, shift=shift)


def _mouse_event(body: bytes, terminator: str) -> Event | None:
    """Decode an SGR (1006) mouse report."""
    try:
        code, column, row = (int(p) for p in body.split(b";"))
    except ValueError:
        return None
    ctrl, alt, shift = bool(code & 16), bool(code & 8), bool(code & 4)
    if code & 64:
        button = _WHEEL_BUTTONS.get(code & 3, "none")
        action = "press"
    elif code & 32:
        button = _MOUSE_BUTTONS.get(code & 3, "none")
        action = "move"
    else:
        button = _MOUSE_BUTTONS.get(code & 3, "none")
        action = "release" if terminator == "m" else "press"
    return MouseClickEvent(
        x=column - 1,
        y=row - 1,
        button=button,
        action=action,
        ctrl=ctrl,
        alt=alt,
        shift=shift,
    )


def _control_key(byte: int, *, alt: bool = False, ctrl_h: bool = False) -> KeyEvent:
    """Decode a C0 control byte into a key press.

    0x08 is Backspace unless *ctrl_h* says the terminal's Backspace is 0x7F,
    in which case 0x08 can only be Ctrl+H -- see :attr:`InputParser.ctrl_h`.
    """
    match byte:
        case 0x09:
            return KeyEvent("tab", "\t", alt=alt)
        case 0x0D:
            return KeyEvent("enter", "\n", alt=alt)
        case 0x0A:
            # Enter is CR in raw mode (ICRNL is off), so LF can only be
            # Ctrl+J -- the same reasoning as Ctrl+H below.  A pasted line
            # break arrives inside bracketed paste, not as a key.
            return KeyEvent("j", ctrl=True, alt=alt)
        case 0x7F:
            return KeyEvent("backspace", alt=alt)
        case 0x08 if not ctrl_h:
            return KeyEvent("backspace", alt=alt)
        case 0x1B:
            return KeyEvent("escape", alt=alt)
        case 0x00:
            return KeyEvent("space", " ", ctrl=True, alt=alt)
    if 0x01 <= byte <= 0x1A:
        return KeyEvent(chr(ord("a") + byte - 1), ctrl=True, alt=alt)
    if byte in _CTRL_SYMBOLS:
        return KeyEvent(_CTRL_SYMBOLS[byte], ctrl=True, alt=alt)
    return KeyEvent(f"\\x{byte:02x}", ctrl=True, alt=alt)


#: What a named key is sent back out as -- the inverse of ``_TILDE_KEYS`` and
#: ``_LETTER_KEYS``, in the form a terminal in its normal (rather than
#: application) cursor mode emits.  ``enter`` is a carriage return because that
#: is what a tty in raw mode actually delivers, whatever the parser named it.
_KEY_SEQUENCES = {
    "up": "\x1b[A",
    "down": "\x1b[B",
    "right": "\x1b[C",
    "left": "\x1b[D",
    "home": "\x1b[H",
    "end": "\x1b[F",
    "insert": "\x1b[2~",
    "delete": "\x1b[3~",
    "pageup": "\x1b[5~",
    "pagedown": "\x1b[6~",
    "f1": "\x1bOP",
    "f2": "\x1bOQ",
    "f3": "\x1bOR",
    "f4": "\x1bOS",
    "f5": "\x1b[15~",
    "f6": "\x1b[17~",
    "f7": "\x1b[18~",
    "f8": "\x1b[19~",
    "f9": "\x1b[20~",
    "f10": "\x1b[21~",
    "f11": "\x1b[23~",
    "f12": "\x1b[24~",
    "tab": "\t",
    "enter": "\r",
    "backspace": "\x7f",
    "escape": "\x1b",
    "space": " ",
}

_SYMBOL_CTRL = {symbol: byte for byte, symbol in _CTRL_SYMBOLS.items()}


#: The keys DECCKM (application cursor mode) moves from ``CSI`` to ``SS3``.
_CURSOR_KEYS = frozenset({"up", "down", "right", "left", "home", "end"})


def _with_modifiers(sequence: str, modifier: int) -> str:
    """*sequence* carrying xterm's modifier parameter, ``1 + shift + 2*alt + 4*ctrl``.

    ``CSI A`` becomes ``CSI 1 ; m A``, ``CSI 15 ~`` becomes ``CSI 15 ; m ~``,
    and ``SS3 P`` -- F1 to F4 -- becomes ``CSI 1 ; m P``, which is what xterm
    sends and what every curses terminfo entry for it expects.
    """
    if sequence.startswith("\x1bO"):
        return f"\x1b[1;{modifier}{sequence[2:]}"
    if sequence.endswith("~"):
        return f"{sequence[:-1]};{modifier}~"
    return f"\x1b[1;{modifier}{sequence[-1]}"


def encode_key(event: KeyEvent, *, application_cursor: bool = False, charset: str = "utf-8") -> bytes:
    """Turn a key press back into the bytes a terminal would have sent.

    The inverse of :class:`InputParser`, and needed for the same reason
    :mod:`navkit.console` exists: a child program on a pty this application
    owns has to be typed at, and what it expects is bytes, not events.

    *application_cursor* is the child's DECCKM, which a full-screen program
    turns on with its keypad (``smkx``): the arrows, Home and End then send
    ``SS3`` rather than ``CSI``, and a curses program recognises only the
    spelling its terminfo entry names -- so an arrow sent the other way does
    nothing at all in ``htop`` or ``mc``.

    *charset* is what the child reads typed text in: the terminal's
    (:attr:`TerminalInfo.charset`), since it inherited the same locale.

    A special key held with Shift, Alt or Ctrl carries xterm's modifier
    parameter rather than losing the modifier.  Alt on anything else is the
    ESC prefix, which is how the parser recognises it coming the other way.
    A key with no encoding -- a bare modifier, or one of the parser's
    ``\\xNN`` placeholders -- produces nothing rather than guessing.
    """
    key = event.key
    if key == "tab" and event.shift and not (event.ctrl or event.alt):
        return b"\x1b[Z"
    special = _KEY_SEQUENCES.get(key, "")
    if special.startswith("\x1b") and len(special) > 1:
        modifier = 1 + event.shift + 2 * event.alt + 4 * event.ctrl
        if modifier > 1:
            return _with_modifiers(special, modifier).encode()
        if application_cursor and key in _CURSOR_KEYS:
            return ("\x1bO" + special[-1]).encode()
        return special.encode()
    if event.ctrl:
        if len(key) == 1 and "a" <= key <= "z":
            text = chr(ord(key) - ord("a") + 1)
        elif key == "space":
            text = "\x00"
        elif key in _SYMBOL_CTRL:
            text = chr(_SYMBOL_CTRL[key])
        else:
            text = special
    elif special:
        text = special
    elif event.char:
        text = event.char
    elif len(key) == 1:
        text = key
    else:
        text = ""
    if not text:
        return b""
    text = ("\x1b" + text) if event.alt else text
    # In the child's charset -- the terminal's -- a character it has not as ``?``.
    return text.encode("utf-8" if is_utf8(charset) else charset, "replace")


#: The button number a mouse report carries, before modifiers and motion --
#: :data:`_MOUSE_BUTTONS` the other way round, and with the wheels folded in.
_MOUSE_CODES = {
    "left": 0, "middle": 1, "right": 2,
    "wheel_up": 64, "wheel_down": 65, "wheel_left": 66, "wheel_right": 67,
}


def encode_mouse(
    event: MouseClickEvent, *, tracking: int, sgr: bool = False
) -> bytes:
    """Turn a mouse action back into the report a program on a pty asked for.

    The mouse half of :func:`encode_key`.  *tracking* is the mode the program
    turned on -- 9 reports presses only, 1000 presses and releases, 1002 a
    held button's moves as well, 1003 every move -- and an action the mode
    does not report encodes to nothing.  *sgr* is mode 1006: ``CSI < b;x;y M``
    for a press and ``m`` for a release, which carries any column; without it
    the legacy ``CSI M`` form, which cannot name a column past 222.
    Coordinates are *event*'s, zero-based, in whatever the program's screen
    is -- the caller shifts them.
    """
    if tracking not in (9, 1000, 1002, 1003):
        return b""
    button = _MOUSE_CODES.get(event.button)
    action = event.action
    if action == "move":
        if tracking == 1003 or (tracking == 1002 and button is not None):
            code = (3 if button is None else button) + 32
        else:
            return b""
    elif button is None:
        return b""
    elif action == "release":
        if tracking == 9 or button >= 64:
            return b""
        code = button if sgr else 3
    else:
        code = button
    if tracking != 9:
        code += 4 * event.shift + 8 * event.alt + 16 * event.ctrl
    x, y = event.x + 1, event.y + 1
    if sgr:
        final = "m" if action == "release" else "M"
        return f"\x1b[<{code};{x};{y}{final}".encode()
    if x > 223 or y > 223:
        return b""
    return b"\x1b[M" + bytes((32 + code, 32 + x, 32 + y))



def bidi_switch(info: TerminalInfo) -> tuple[str, str]:
    """What turns the terminal's own bidi off while Navigator owns the screen, and back on.

    ``CSI 8 l`` for VTE (and whatever else honours ECMA-48), plus the
    terminal's own switch from :data:`BIDI_SWITCHES`.  Inside screen each is
    wrapped in ``DCS`` to reach the terminal; inside tmux nothing gets
    through, wrapped or not (probed with ``allow-passthrough on``), so the
    sequences go out as they are and tmux drops them.
    """
    off, on = BIDI_EXPLICIT, BIDI_IMPLICIT
    own = BIDI_SWITCHES.get(info.reorders)
    if own is not None:
        off, on = off + own[0], on + own[1]
    if info.multiplexer == "screen":
        off, on = (_screen_passthrough(seq) for seq in (off, on))
    return off, on


def _screen_passthrough(sequences: str) -> str:
    """Each escape sequence in *sequences* wrapped for GNU screen to pass on."""
    return "".join(f"\x1bP\x1b{part}\x1b\\" for part in sequences.split("\x1b") if part)


#: A lone surrogate: what ``surrogateescape`` keeps of a byte that is not UTF-8.
_SURROGATE = re.compile("[\ud800-\udfff]")


def _cell_fallback(error: UnicodeError) -> tuple[str, int]:
    """The ``navkit-cell`` error handler: a character the terminal's charset
    has not, written as what stands for it in ASCII
    (:func:`navkit.glyphs.ascii_twin`) -- as many cells as the character
    takes, so no column after it moves; a zero-width one as nothing."""
    if not isinstance(error, UnicodeEncodeError):
        raise error
    from navkit.glyphs import ascii_twin
    from navkit.screen import char_width

    out = []
    for char in error.object[error.start:error.end]:
        width = char_width(char)
        if width == 1:
            out.append(ascii_twin(char))
        elif width > 1:
            out.append("?" * width)
    return "".join(out), error.end


codecs.register_error("navkit-cell", _cell_fallback)


def encode_for(text: str, charset: str) -> bytes:
    """*text* as a terminal reading *charset* is sent it: UTF-8 as it is,
    any other charset with each character it has not falling back cell by
    cell (``navkit-cell``)."""
    if is_utf8(charset):
        return text.encode("utf-8")
    return text.encode(charset, "navkit-cell")


class Terminal:
    """The tty the application draws on.

    :meth:`start` switches to the alternate screen in raw mode; :meth:`stop`
    puts everything back.  Both are idempotent, so an application that dies
    mid-frame still leaves a usable terminal behind.
    """

    def __init__(
        self,
        *,
        input_stream: IO[str] | None = None,
        output_stream: IO[str] | None = None,
        mouse: bool = True,
        palette: tuple[tuple[int, int, int], ...] | None = None,
        reprogram_palette: bool = False,
        info: TerminalInfo | None = None,
    ):
        self._in = input_stream or sys.stdin
        self._out = output_stream or sys.stdout
        #: What this terminal supports.  Detected from the environment unless
        #: stated outright, and detected here rather than on first use so that
        #: it is one fixed answer for the life of the terminal -- a frame that
        #: quantised colours differently from the one before it would show up
        #: as the diff repainting cells nothing had changed.
        self.info = info or TerminalInfo.detect(is_tty=self.is_tty, palette=palette)
        #: Asked for only if wanted *and* supported: a caller says whether it
        #: wants mouse input at all, `info` says whether asking is any use.
        self.mouse = mouse and self.info.mouse
        #: Whether to rewrite the terminal's own sixteen colour registers, so
        #: that even a terminal naming nothing else paints the pinned palette.
        #: Off by default: it changes colours outside this application's cells
        #: for as long as it runs, and a process killed outright leaves them
        #: changed until something resets them.
        self.reprogram_palette = (
            reprogram_palette and self.info.palette is not None and self.info.alt_screen
        )
        self._saved_attrs: list | None = None
        #: The byte the tty's line discipline erases with -- ``stty erase``,
        #: termios ``VERASE`` -- read by :meth:`start` before raw mode, or None
        #: before then or without a tty.  It is what the terminal sends for
        #: Backspace, because a terminal and its tty are set up to agree on
        #: it, and it is the only place that answer is written down.
        self.erase: int | None = None
        self._started = False
        #: Between :meth:`suspend` and :meth:`resume`: raw, but the screen
        #: and its modes given back.
        self.suspended = False
        self._pending: list[str] = []
        #: Bytes typed while :meth:`start` waited for the terminal's answer,
        #: handed out by the next :meth:`read`.
        self._held_input = b""
        #: The title last sent, and whether the one before Navigator's own
        #: was pushed onto the terminal's title stack to be popped at the end.
        self._title: str | None = None
        self._title_pushed = False
        #: Whether a cursor colour (OSC 12) has been sent and not yet taken
        #: back.  Set by the application that sends it; giving the screen
        #: back (:meth:`suspend`, :meth:`stop`) resets the colour and clears it.
        self.cursor_colored = False

    @property
    def input_fd(self) -> int:
        """The input's file descriptor."""
        return self._in.fileno()

    @property
    def is_tty(self) -> bool:
        """Whether both input and output are a terminal."""
        return is_a_tty(self._in, self._out)

    @property
    def size(self) -> tuple[int, int]:
        """Current ``(columns, lines)``, falling back to 80x24."""
        try:
            size = os.get_terminal_size(self._out.fileno())
        except (OSError, ValueError):
            return 80, 24
        return max(1, size.columns), max(1, size.lines)

    def start(self) -> None:
        """Put a tty in raw mode and enter the application's modes (alternate screen, mouse, paste,
        keyboard protocol), once; on a UTF-8 tty also measure how the terminal lays out grapheme
        clusters."""
        if self._started:
            return
        self._started = True
        if self.is_tty:
            self._saved_attrs = termios.tcgetattr(self.input_fd)
            erase = self._saved_attrs[6][termios.VERASE]
            self.erase = erase[0] if isinstance(erase, bytes) else erase
            tty.setraw(self.input_fd)
        self._enter_modes()
        graphemes.use(self.info.clusters)
        if self.is_tty and self.info.probe_clusters and is_utf8(self.info.charset):
            self._measure_clusters()

    def _measure_clusters(self) -> None:
        """Ask the terminal how wide :data:`navkit.graphemes.PROBE` is, and
        lay text out its way from now on (:mod:`navkit.graphemes`).

        Written in the corner of the blank alternate screen, measured with a
        cursor position report (``CSI 6 n``) and wiped at once; the first
        frame paints over the corner anyway.  Asked before the event loop
        reads anything, and waited for here, because every width a widget
        measures depends on it.  Whatever is typed meanwhile is kept for
        :meth:`read`.  A terminal that does not answer within
        :data:`CLUSTER_ANSWER_TIMEOUT` keeps the guess.
        """
        self.write(f"\x1b[H{graphemes.PROBE}\x1b[6n\x1b[H\x1b[2K")
        self.flush()
        fd = self.input_fd
        deadline = time.monotonic() + CLUSTER_ANSWER_TIMEOUT
        data = b""
        while True:
            found = _CURSOR_REPORT.search(data)
            if found is not None:
                break
            left = deadline - time.monotonic()
            if left <= 0:
                self._held_input += data
                return
            ready, _, _ = select.select([fd], [], [], left)
            if not ready:
                continue
            try:
                chunk = os.read(fd, 4096)
            except (BlockingIOError, InterruptedError):
                continue
            if not chunk:
                break
            data += chunk
        if found is None:
            self._held_input += data
            return
        self._held_input += data[: found.start()] + data[found.end() :]
        mode = graphemes.mode_of_width(int(found.group(1)) - 1)
        if mode is not None and mode != self.info.clusters:
            self.info = replace(self.info, clusters=mode)
            graphemes.use(mode)

    @property
    def held_input(self) -> bool:
        """Whether input arrived before the loop was reading it (:meth:`read`)."""
        return bool(self._held_input)

    def stop(self) -> None:
        """Undo :meth:`start`: leave the modes, restore the title and the saved tty attributes."""
        if not self._started:
            return
        self._started = False
        if not self.suspended:
            self._leave_modes()
        self.suspended = False
        if self._title_pushed:
            # The title the shell had set comes back, where the terminal
            # keeps a stack of them; the others ignore a CSI t they lack.
            self.write(TITLE_POP)
            self.flush()
            self._title_pushed = False
            self._title = None
        if self._saved_attrs is not None:
            termios.tcsetattr(self.input_fd, termios.TCSADRAIN, self._saved_attrs)
            self._saved_attrs = None

    def suspend(self) -> None:
        """Give the screen back -- the normal screen, the modes off -- but stay raw.

        For an application that relays another program on the real terminal,
        as Midnight Commander does its subshell: every byte typed still comes
        here unchanged, to be passed on or kept, and the tty's line discipline
        must neither echo nor cook it.  :meth:`resume` takes the screen again.
        """
        if not self._started or self.suspended:
            return
        self.suspended = True
        self._leave_modes()

    def resume(self) -> None:
        """Take the screen back after :meth:`suspend`, blank: repaint all of it."""
        if not self._started or not self.suspended:
            return
        self.suspended = False
        self._enter_modes()

    def _enter_modes(self) -> None:
        if self.info.alt_screen:
            self.write(ALT_SCREEN_ON)
        if self.info.mouse:  # an interactive terminal, the one test there is
            self.write(bidi_switch(self.info)[0])
        self.write(AUTOWRAP_OFF + HIDE_CURSOR + CLEAR_SCREEN)
        if self.mouse:
            self.write(MOUSE_ON)
        if self.info.bracketed_paste:
            self.write(PASTE_ON)
        if self.info.modify_other_keys:
            self.write(MODIFY_KEYS_ON)
        if self.info.kitty_keyboard:
            self.write(KEYBOARD_ON)
        if self.info.focus_reports:
            self.write(FOCUS_ON)
        if self.info.keypad:
            self.write(KEYPAD_ON)
        if self.reprogram_palette:
            self.write(palette_sgr(self.info.palette))
        self.flush()

    def _leave_modes(self) -> None:
        # Everything start() turned on, turned off in the reverse order.  Each
        # is guarded by the same flag, so a feature that was never asked for is
        # never cancelled either -- sending the reset regardless would be
        # harmless on a real terminal and noise in a pipe.
        if self.reprogram_palette:
            self.write(PALETTE_RESET)
        if self.info.keypad:
            self.write(KEYPAD_OFF)
        if self.info.focus_reports:
            self.write(FOCUS_OFF)
        if self.info.kitty_keyboard:
            self.write(KEYBOARD_OFF)
        if self.info.modify_other_keys:
            self.write(MODIFY_KEYS_OFF)
        if self.info.bracketed_paste:
            self.write(PASTE_OFF)
        if self.mouse:
            self.write(MOUSE_OFF)
        # The shape reset is unconditional, like the SGR reset beside it: a
        # widget may have changed it at any point in the run, and the flag
        # that would say so belongs to a frame rather than to the terminal.
        self.write(AUTOWRAP_ON + CURSOR_SHAPE_RESET + SHOW_CURSOR + "\x1b[0m")
        # The colour only if one was sent: OSC 112 would also undo a colour
        # the user's shell set before the run, which was never ours to touch.
        if self.cursor_colored:
            self.write(CURSOR_COLOR_RESET)
            self.cursor_colored = False
        if self.info.alt_screen:
            self.write(ALT_SCREEN_OFF)
        if self.info.mouse:
            self.write(bidi_switch(self.info)[1])
        self.flush()

    def set_clipboard(self, text: str, *, primary: bool = False) -> None:
        """Put *text* on the terminal's clipboard, or its primary selection."""
        if self.info.clipboard:
            self.write(clipboard_osc(text, primary=primary))
            self.flush()

    def notify(self, title: str, body: str, *, kind: str | None = None) -> bool:
        """Ask the terminal to put up a desktop notification, by *kind*
        (``"osc9"`` or ``"osc777"``), else as :attr:`TerminalInfo.notifications`
        says.  Whether anything was sent: nothing while the screen is handed
        over, nor when neither names a sequence."""
        kind = kind or self.info.notifications
        sequence = notify_osc(kind, title, body, multiplexer=self.info.multiplexer)
        if not sequence or self.suspended or not self._started:
            return False
        self.write(sequence)
        self.flush()
        return True

    def query_graphics(self) -> None:
        """Ask which way of drawing a picture this terminal knows
        (:data:`GRAPHICS_QUERY`); the answers arrive as input, as
        :class:`~navkit.events.TerminalReplyEvent`."""
        self.write(GRAPHICS_QUERY)
        self.flush()

    @property
    def cell_px(self) -> tuple[int, int] | None:
        """One cell's ``(width, height)`` in pixels, as the tty's window size
        says -- ``TIOCGWINSZ``'s pixel fields, which a terminal may leave 0 --
        or None."""
        try:
            packed = fcntl.ioctl(self._out.fileno(), termios.TIOCGWINSZ, b"\0" * 8)
        except (OSError, ValueError, AttributeError):
            return None
        rows, columns, width, height = struct.unpack("HHHH", packed)
        if not (rows and columns and width and height):
            return None
        return width // columns, height // rows

    def query_clipboard(self, *, primary: bool = False) -> None:
        """Ask for the clipboard; the answer arrives as a paste, if at all."""
        if self.info.clipboard:
            self.write(clipboard_query(primary=primary))
            self.flush()

    def set_title(self, title: str) -> None:
        """Name the terminal's window or tab *title*, from the next :meth:`flush`.

        The first one of a run pushes whatever the title was (xterm's
        ``CSI 22;0 t``, which VTE, kitty, Ghostty, foot and WezTerm keep too),
        so :meth:`stop` can give it back.  The title cannot be read instead:
        ``CSI 21 t`` is refused by nearly every terminal, being a way for
        anything printed to type into the shell.
        """
        if not self.info.title or title == self._title:
            return
        if not self._title_pushed:
            self.write(TITLE_PUSH)
            self._title_pushed = True
        self._title = title
        # A control in a directory's name -- BEL, ESC -- would end the OSC
        # early and have the rest of the name read as the terminal's
        # commands: dropped, as everything else invisible would be.
        safe = "".join(char for char in title if unicodedata.category(char) != "Cc")
        self.write(f"\x1b]0;{safe}\x07")

    def bell(self) -> None:
        """Queue the terminal's bell, BEL, for the next :meth:`flush`."""
        self.write("\x07")

    def read(self, size: int = 65536) -> bytes:
        """Read available input.  Returns ``b""`` at end of input."""
        if self._held_input:
            data, self._held_input = self._held_input, b""
            return data
        try:
            return os.read(self.input_fd, size)
        except (BlockingIOError, InterruptedError):
            return b""

    def write(self, text: str) -> None:
        """Queue *text* for output; nothing reaches the tty until :meth:`flush`."""
        if text:
            self._pending.append(text)

    def write_bytes(self, data: bytes) -> None:
        """Write *data* as it is, now: a relayed program's own output.

        Bytes rather than text, because what a program prints need not be
        valid UTF-8 and is not this terminal's to re-encode.
        """
        self.flush()
        buffer = getattr(self._out, "buffer", None)
        try:
            if buffer is not None:
                buffer.write(data)
                buffer.flush()
            else:
                self._out.write(data.decode("utf-8", "replace"))
                self._out.flush()
        except (BrokenPipeError, ValueError):
            pass

    def flush(self) -> None:
        """Write what is queued, in the terminal's charset
        (:attr:`TerminalInfo.charset`, :func:`encode_for`).  A lone surrogate -- a byte of a file name
        that is not UTF-8, kept by ``surrogateescape`` -- goes out as U+FFFD,
        one cell as it was measured: written as it is, ``sys.stdout`` under a
        UTF-8 locale raises ``UnicodeEncodeError`` (a ``ValueError``) and the
        whole frame was lost while the screen buffer took it as painted, so
        later frames repainted only what changed over a stale screen; under
        C.UTF-8 the raw byte went to the terminal instead."""
        if not self._pending:
            return
        data, self._pending = "".join(self._pending), []
        data = _SURROGATE.sub("�", data)
        buffer = getattr(self._out, "buffer", None)
        try:
            if buffer is not None:
                self._out.flush()  # anything queued in the text layer goes first
                buffer.write(encode_for(data, self.info.charset))
                buffer.flush()
            else:
                self._out.write(data)
                self._out.flush()
        except (BrokenPipeError, ValueError):
            pass

    def __enter__(self) -> Terminal:
        self.start()
        return self

    def __exit__(self, *_exc) -> None:
        self.stop()