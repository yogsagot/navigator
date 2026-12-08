"""What the terminal on the other end can actually do.

:class:`TerminalInfo` is a set of flags and the decisions that follow from
them.  It exists so that those decisions are made **once, at the edge**, rather
than being spread through the code that draws: a widget asks for the colour it
wants, a stylesheet records the colour the original asked for, and only the
last step before bytes reach the tty asks whether this terminal can express it.

That order matters for the themes in particular.  Eight of DOS Navigator's
eleven palettes reprogram the sixteen VGA colour registers, so the only honest
transcription of one is the exact ``#rrggbb`` it asked for -- ``BW.PAL`` is a
greyscale ramp whose *blue* register holds a grey, and writing ``blue`` in the
sheet would come back a real blue on any terminal.  Baking a sixteen-colour
approximation into the ``.nss`` at generation time would throw the original
away for good, and on a terminal that can show it, for nothing.  Keeping the
palette exact and quantising here gives the same result on a sixteen-colour
terminal and the right one everywhere else.

An *index* is the other half of the same question.  A sheet that says ``blue``
is not asking for whatever blue the terminal's own theme paints: it is the
transcription of a palette that left the VGA colour registers alone, and those
registers held values.  :attr:`TerminalInfo.palette` is where a caller says so.
Set it and an index resolves to the colour the adapter really held, before the
quantiser runs -- which costs nothing on a sixteen-colour terminal, where the
result quantises straight back to the index it came from, and is what makes a
theme look the same everywhere rather than only on terminals whose own palette
happens to resemble a VGA one.  Left unset -- the default, because the kit
knows nothing about DOS -- an index is passed through as it always was.

Detection is deliberately conservative.  A terminal that does not say it
supports more is assumed to do sixteen colours, because being downgraded on a
capable terminal is a disappointment and being upgraded on an incapable one is
a screenful of unreadable escape sequences.  ``NAVKIT_COLORS`` overrides the
guess when the guess is wrong.
"""

from __future__ import annotations

import os
import shutil
from dataclasses import dataclass, replace
from functools import lru_cache
from typing import Mapping

from navkit import graphemes
from navkit.glyphs import (
    GLYPHS_ASCII,
    GLYPHS_NERD,
    GLYPHS_UNICODE,
    tier_named,
)
from navkit.style import Color, Style

#: Colour depths, as the number of distinct colours the terminal can name.
#: Compared with ``>=`` throughout, so the exact values only have to be ordered.
MONOCHROME = 2
ANSI = 8
ANSI_BRIGHT = 16
EXTENDED = 256
TRUECOLOR = 1 << 24

#: The glyph tiers are re-exported here so that a caller reading one kind of
#: capability off this module can read the other from it too.  They are
#: defined in :mod:`navkit.glyphs`, with the character sets they govern.
__all__ = ["GLYPHS_ASCII", "GLYPHS_UNICODE", "GLYPHS_NERD", "TerminalInfo"]

#: Terminals that **bundle** a Nerd Font symbol fallback, so the icons render
#: whatever font the user configured.  That is a fact about the emulator
#: rather than a guess about the font, which is what makes it safe to act on;
#: every other terminal has to say so itself.
_NERD_TERM_PROGRAMS = ("wezterm", "ghostty")
_NERD_TERM_FRAGMENTS = ("kitty", "ghostty")
_NERD_MARKERS = ("KITTY_WINDOW_ID", "WEZTERM_PANE", "GHOSTTY_RESOURCES_DIR")

#: What ``NAVKIT_COLORS`` accepts, beyond a plain number.
_DEPTH_NAMES = {
    "mono": MONOCHROME,
    "monochrome": MONOCHROME,
    "none": MONOCHROME,
    "8": ANSI,
    "ansi": ANSI,
    "16": ANSI_BRIGHT,
    "256": EXTENDED,
    "truecolor": TRUECOLOR,
    "24bit": TRUECOLOR,
    "full": TRUECOLOR,
}

#: The sixteen ANSI colours as most terminals render them, in **navkit's**
#: index order -- which is ANSI's, where 1 is red and 4 is blue, and not the
#: DOS order the palettes are written in.  Only a reference for quantising: a
#: terminal's own theme decides what it really paints, which is exactly why an
#: index is left alone whenever the terminal can name it.
_ANSI_RGB = (
    (0, 0, 0), (170, 0, 0), (0, 170, 0), (170, 85, 0),
    (0, 0, 170), (170, 0, 170), (0, 170, 170), (170, 170, 170),
    (85, 85, 85), (255, 85, 85), (85, 255, 85), (255, 255, 85),
    (85, 85, 255), (255, 85, 255), (85, 255, 255), (255, 255, 255),
)

#: The same sixteen under the name that says what they *are*: the IBM VGA
#: adapter's default DAC.  A DOS palette that reprograms no register is asking
#: for exactly these.  ``tools/palconv.py`` carries them too, as the six-bit
#: values a ``.PAL`` stores and in DOS's index order; here they are widened
#: (``42 -> 170``, ``21 -> 85``, ``63 -> 255``) and in ANSI's.  One table
#: serves both jobs -- the reference the quantiser measures against, and the
#: meaning an index has when a caller pins one.
VGA_PALETTE = _ANSI_RGB

#: The 6x6x6 colour cube's per-channel levels, and the 24 greys after it.
_CUBE_LEVELS = (0, 95, 135, 175, 215, 255)


def depth_named(name: str, default: int | None = None) -> int | None:
    """The colour depth *name* stands for -- a name in ``_DEPTH_NAMES`` or a
    plain number -- or *default* if it names nothing.

    Ignoring an unreadable name rather than raising matches
    :func:`navkit.glyphs.tier_named`, and for the same reason: it arrives from
    an environment variable or a command line.
    """
    name = name.strip().lower()
    if name in _DEPTH_NAMES:
        return _DEPTH_NAMES[name]
    if name.isdigit():
        return int(name)
    return default


def _xterm_256() -> tuple[tuple[int, int, int], ...]:
    """The 256-colour palette: 16 system colours, a 6x6x6 cube, then greys."""
    colors = list(_ANSI_RGB)
    for r in _CUBE_LEVELS:
        for g in _CUBE_LEVELS:
            for b in _CUBE_LEVELS:
                colors.append((r, g, b))
    colors.extend((level, level, level) for level in range(8, 239, 10))
    return tuple(colors)


_XTERM_256 = _xterm_256()


def _distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> int:
    """Squared "redmean" distance -- cheap, and much closer to the eye than RGB.

    Plain Euclidean distance in RGB puts a saturated blue and a mid grey nearer
    each other than either is to what they look like, which shows up as the
    wrong sixteen-colour approximation for exactly the dark blues these
    palettes are full of.
    """
    mean = (a[0] + b[0]) // 2
    dr, dg, db = a[0] - b[0], a[1] - b[1], a[2] - b[2]
    return (
        ((512 + mean) * dr * dr >> 8)
        + 4 * dg * dg
        + ((767 - mean) * db * db >> 8)
    )


@lru_cache(maxsize=4096)
def _nearest(rgb: tuple[int, int, int], count: int) -> int:
    """The index of the closest of the first *count* palette entries to *rgb*.

    Indices 0-15 are skipped when quantising into the 256-colour palette: what
    a terminal paints for those is its own theme's business, so picking one
    would make the result depend on something we cannot see.  The cube and the
    grey ramp are fixed, and are what the extended palette is for.
    """
    start = 16 if count > ANSI_BRIGHT else 0
    candidates = range(start, count)
    return min(candidates, key=lambda index: _distance(rgb, _XTERM_256[index]))


def rgb_of(color: Color) -> tuple[int, int, int]:
    """*color* as an ``(r, g, b)`` triple, resolving a palette index."""
    if isinstance(color, tuple):
        return color
    if 0 <= color < len(_XTERM_256):
        return _XTERM_256[color]
    return (0, 0, 0)


def _nerd_font(env: Mapping[str, str]) -> bool:
    """Whether Nerd Font glyphs can be expected to arrive as shapes.

    Two kinds of evidence, and neither is a guess about which font the user
    picked.  ``NERD_FONT`` is the de-facto variable a user already sets to say
    so; the rest name terminals that ship the symbol fallback themselves.

    A multiplexer hides all of it -- inside tmux or screen ``TERM`` becomes
    ``screen-256color`` and the marker variables are not forwarded -- so a
    session there reports Unicode and ``NAVKIT_GLYPHS=nerd`` is the answer.
    """
    if env.get("NERD_FONT", "").strip().lower() in ("1", "true", "yes"):
        return True
    if env.get("TERM_PROGRAM", "").strip().lower() in _NERD_TERM_PROGRAMS:
        return True
    term = env.get("TERM", "")
    if any(fragment in term for fragment in _NERD_TERM_FRAGMENTS):
        return True
    return any(env.get(marker) for marker in _NERD_MARKERS)


#: How right-to-left text reaches the terminal, per :attr:`TerminalInfo.bidi`.
BIDI_APP = "app"
BIDI_WORDS = "words"
BIDI_TIERS = (BIDI_APP, BIDI_WORDS)


def _bidi(env: Mapping[str, str]) -> str:
    """What the terminal does to right-to-left text that it must be paid back for.

    kitty shapes each run of cells -- a word, near enough -- in the direction
    of its script, which reverses a Hebrew or Arabic word that arrives in
    visual order; everything else known either reorders nothing (ghostty,
    xterm) or can be told not to (VTE's ``CSI 8 l``).
    """
    if env.get("TERM") == "xterm-kitty" or env.get("KITTY_WINDOW_ID"):
        return BIDI_WORDS
    return BIDI_APP


def _clusters(env: Mapping[str, str]) -> str:
    """The guess at :attr:`TerminalInfo.clusters` until the terminal is
    measured: what the first frame is laid out by, so it is best right."""
    term = env.get("TERM", "")
    if term == "xterm-ghostty" or env.get("TERM_PROGRAM") == "ghostty":
        return graphemes.GRAPHEMES
    if term == "xterm-kitty" or env.get("KITTY_WINDOW_ID"):
        return graphemes.MARKS
    return graphemes.CODEPOINTS


def _reorders(env: Mapping[str, str]) -> str:
    """The terminal whose own bidi has to be switched off its own way, or ``""``.

    Probed (Oct 2026): Konsole and mlterm reorder each line as a paragraph
    and ignore ``CSI 8 l``, but each takes a setting by escape -- Konsole's
    profile key through ``OSC 50``, mlterm's ``use_ctl`` through ``OSC 5379``.
    Their variables survive a multiplexer, which is what wraps the sequence.
    """
    if env.get("KONSOLE_VERSION"):
        return "konsole"
    if env.get("MLTERM") or env.get("TERM", "").startswith("mlterm"):
        return "mlterm"
    return ""


#: How a desktop notification goes out, per :attr:`TerminalInfo.notifications`.
NOTIFY_OSC9 = "osc9"
NOTIFY_OSC777 = "osc777"
NOTIFY_SEND = "notify-send"
NOTIFY_NONE = "none"
NOTIFICATIONS = (NOTIFY_OSC9, NOTIFY_OSC777, NOTIFY_SEND, NOTIFY_NONE)

#: ``TERM_PROGRAM`` values of terminals that show OSC 9 as a notification.
_OSC9_TERM_PROGRAMS = ("ghostty", "wezterm", "iterm.app")
#: Variables that only those terminals (and kitty, ConEmu, Windows Terminal) set.
_OSC9_MARKERS = ("KITTY_WINDOW_ID", "GHOSTTY_RESOURCES_DIR", "WEZTERM_PANE", "ITERM_SESSION_ID",
                 "WT_SESSION", "ConEmuPID")
#: ``TERM`` prefixes of terminals that show OSC 777's ``notify``.
_OSC777_TERMS = ("foot", "rxvt-unicode")


def _notifications(env: Mapping[str, str]) -> str:
    """How a notification reaches the desktop from here, as best the environment says.

    A terminal known to show one is asked first, since its sequence follows
    the session over ssh: OSC 9 for kitty, Ghostty, WezTerm, iTerm2, Windows
    Terminal and ConEmu; OSC 777 for foot and urxvt.  Anything else -- VTE's
    terminals among them, which show neither unless patched -- falls back to
    ``notify-send`` when this machine has a desktop of its own and the session
    is not a remote one; otherwise there is no way, and ``"none"``.
    """
    if env.get("TERM_PROGRAM", "").strip().lower() in _OSC9_TERM_PROGRAMS:
        return NOTIFY_OSC9
    if env.get("TERM") == "xterm-kitty" or any(env.get(marker) for marker in _OSC9_MARKERS):
        return NOTIFY_OSC9
    if env.get("TERM", "").startswith(_OSC777_TERMS):
        return NOTIFY_OSC777
    remote = env.get("SSH_CONNECTION") or env.get("SSH_TTY")
    desktop = env.get("DISPLAY") or env.get("WAYLAND_DISPLAY")
    if desktop and not remote and shutil.which("notify-send", path=env.get("PATH")):
        return NOTIFY_SEND
    return NOTIFY_NONE


def _multiplexer(env: Mapping[str, str]) -> str:
    """``"tmux"`` or ``"screen"`` when one stands between Navigator and the terminal."""
    if env.get("TMUX"):
        return "tmux"
    if env.get("STY"):
        return "screen"
    return ""


def _utf8(env: Mapping[str, str]) -> bool:
    """Whether the locale says this terminal is reading UTF-8.

    Most specific first, as POSIX orders them: ``LC_ALL`` overrides
    ``LC_CTYPE``, which overrides ``LANG``.
    """
    for name in ("LC_ALL", "LC_CTYPE", "LANG"):
        value = env.get(name, "")
        if value:
            return "utf-8" in value.lower() or "utf8" in value.lower()
    return False


#: Codecs a terminal's charset can never be: they keep a state between bytes
#: (a shift into another set), so a frame cut anywhere would draw garbage.
_STATEFUL = ("iso2022", "utf_7", "hz", "utf_16", "utf_32")


def charset_named(name: str) -> str | None:
    """*name* -- a locale's codeset, ``KOI8-R``, ``CP866``, ``utf8`` -- as the
    Python codec it is, or None for one that does not exist or that a
    terminal cannot be (:data:`_STATEFUL`)."""
    import codecs

    try:
        codec = codecs.lookup(name.strip()).name
    except (LookupError, ValueError):
        return None
    normal = codec.replace("-", "_")
    if any(normal.startswith(stateful) for stateful in _STATEFUL):
        return None
    return codec


def _charset(env: Mapping[str, str]) -> str:
    """The charset the locale says this terminal reads: the codeset after the
    ``.`` of the most specific of ``LC_ALL``, ``LC_CTYPE``, ``LANG`` (its
    ``@modifier`` aside).  A locale naming none -- ``C``, ``POSIX``,
    ``ru_RU`` -- says nothing, and UTF-8 is assumed as it always was: a
    ``LANG=C`` ssh session on a UTF-8 terminal is far commoner than a
    terminal that is neither.

    An ``LC_CTYPE`` of ``C.UTF-8`` beside an ``LANG`` naming another codeset
    is passed over: it is what Python itself puts there (PEP 538) when the
    locale ``LANG`` names is not installed -- the terminal is still what the
    user said."""
    coerced = env.get("LC_CTYPE", "").lower().replace("-", "") in ("c.utf8", "utf8")
    for name in ("LC_ALL", "LC_CTYPE", "LANG"):
        value = env.get(name, "")
        if name == "LC_CTYPE" and coerced and "." in env.get("LANG", ""):
            continue
        if value:
            _, dot, codeset = value.partition(".")
            if not dot:
                return "utf-8"
            codeset = codeset.partition("@")[0]
            named = charset_named(codeset)
            if named is not None:
                return named
            # A stateful one (ISO-2022-JP) is a real charset this cannot
            # speak: plain ASCII is what both sides read alike.  A name no
            # codec knows says nothing.
            return "ascii" if _known(codeset) else "utf-8"
    return "utf-8"


def _known(name: str) -> bool:
    import codecs

    try:
        codecs.lookup(name)
    except (LookupError, ValueError):
        return False
    return True


def _draws_boxes(charset: str) -> bool:
    """Whether *charset* has the single and double frames the Unicode tier
    draws -- KOI8-R/U, CP866, CP437, CP850 have; CP1251, ISO-8859-5, Latin-1
    and EUC-JP (single lines only) have not.  A tee it lacks (KOI8-U's ``╢``,
    CP850's mixed ones) falls back to ``+`` alone, as any missing character
    does, which is no reason to give up the lines."""
    from navkit.glyphs import DOUBLE_BOX, SINGLE_BOX

    try:
        (SINGLE_BOX + DOUBLE_BOX).encode(charset)
    except (UnicodeEncodeError, LookupError):
        return False
    return True


def is_utf8(charset: str) -> bool:
    return charset.replace("_", "-").lower() in ("utf-8", "utf8")


#: The ways of drawing a picture :attr:`TerminalInfo.graphics` names.
GRAPHICS = ("kitty", "sixel")


@dataclass(frozen=True)
class TerminalInfo:
    """What this terminal supports, and what to do about it.

    Every field is a plain flag so that a caller may state one outright rather
    than discovering it -- ``TerminalInfo(colors=ANSI_BRIGHT)`` in a test, or
    :meth:`detect` in an application.
    """

    #: How many distinct colours the terminal can name.  One of the constants
    #: above; compared with ``>=``, never for equality.
    colors: int = ANSI_BRIGHT
    #: Whether ``\x1b[?1049h`` will be honoured.  False leaves the scrollback
    #: alone, which is what a pipe or a ``dumb`` terminal wants.
    alt_screen: bool = True
    #: Whether to ask for mouse reports at all.
    mouse: bool = True
    #: Whether to ask for bracketed paste, so a paste arrives as one event.
    bracketed_paste: bool = True
    #: Whether ``OSC 0`` sets something a user can see.
    title: bool = True
    #: What a palette index *means* -- sixteen ``(r, g, b)`` triples, or
    #: ``None`` to leave that to the terminal's own theme.  See :meth:`adapt`.
    #: A tuple rather than a list because this dataclass has to stay hashable.
    palette: tuple[tuple[int, int, int], ...] | None = None
    #: Which characters will arrive as shapes: one of the ``GLYPHS_*`` tiers,
    #: compared with ``>=``.  Unicode is the assumption when nobody has said
    #: otherwise, box drawing being safe on any terminal of the last thirty
    #: years that reads UTF-8.
    glyphs: int = GLYPHS_UNICODE
    #: The character set the terminal reads and sends, as a Python codec:
    #: ``utf-8`` almost everywhere, or the locale's legacy codeset -- KOI8-R,
    #: CP866, ISO-8859-2, EUC-JP -- on a terminal set up for one (a departure,
    #: asked for: :class:`navkit.terminal.Terminal` encodes every frame in it,
    #: a character it has not falling back cell by cell, and the input and the
    #: console decode through it).  ``NAVKIT_CHARSET`` overrides the locale.
    charset: str = "utf-8"
    #: Whether to push the kitty keyboard protocol, the only way a terminal
    #: reports a bare modifier and a release -- what lets a key bar follow a
    #: held Alt.  Pushed without a query, since a terminal that does not know
    #: it ignores it; ``NAVKIT_KEYBOARD=legacy`` is the way out if one does not.
    kitty_keyboard: bool = True
    #: Whether to ask for xterm's modifyOtherKeys (level 1) as well, for the
    #: terminals that never take the kitty push -- tmux with ``extended-keys
    #: on`` above all, which sends Ctrl+Enter or Ctrl+Shift+letter only to a
    #: program that asks this way.  Goes with :attr:`kitty_keyboard`:
    #: ``NAVKIT_KEYBOARD=legacy`` turns both off.
    modify_other_keys: bool = True
    #: Whether to put the keypad in application mode (DECKPAM), so a legacy
    #: terminal reports its ``+`` and ``-`` as keys of their own.  Off only
    #: where nothing interactive is on the other end.
    keypad: bool = True
    #: Whether a cell's :attr:`~navkit.style.Style.link` is written as an
    #: OSC 8 hyperlink.  A terminal that does not know OSC 8 swallows it as
    #: an unknown OSC, which is nearly all of them -- the Linux console is
    #: the exception, and prints the tail of it as text.
    hyperlinks: bool = True
    #: Whether a copy is written to the terminal's clipboard as OSC 52.  Off
    #: only where the sequence would be printed rather than swallowed; a
    #: terminal that knows it but refuses it -- VTE, most of all -- costs a
    #: few bytes, which is why :mod:`navkit.clipboard` offers the copy to the
    #: desktop's own tools as well.
    clipboard: bool = True
    #: Whether the cursor's colour is set with OSC 12 (and given back with
    #: OSC 112).  Off where it would be printed rather than swallowed -- the
    #: Linux console again -- and on a plain terminal.
    cursor_color: bool = True
    #: Whether the font draws braille (U+2800), which a spinner turns through
    #: at the Unicode tier.  Off on the Linux console, whose fonts have none
    #: and which is otherwise UTF-8 like any terminal.
    braille: bool = True
    #: How right-to-left text is written out.  Navigator lays it out itself
    #: (:mod:`navkit.bidi`) and asks the terminal to reorder nothing (VTE's
    #: ``CSI 8 l``, ignored elsewhere): ``"app"``.  ``"words"`` is kitty,
    #: which reverses each right-to-left word as it shapes it whatever it is
    #: told, so the cells of such a word are sent reversed for it to put
    #: back (:func:`navkit.screen.for_words`).
    bidi: str = BIDI_APP
    #: A terminal that reorders whatever it is sent and ignores ``CSI 8 l``,
    #: but can be told otherwise its own way: ``"konsole"``, ``"mlterm"``, or
    #: ``""`` (:func:`navkit.terminal.bidi_switch`).
    reorders: str = ""
    #: ``"tmux"`` or ``"screen"`` when Navigator runs inside one.  screen
    #: passes a sequence on to the terminal wrapped in ``DCS``; tmux, even with
    #: ``allow-passthrough on``, delivers none of the bidi switches (probed),
    #: so inside it a terminal's own bidi has to be turned off by hand.
    multiplexer: str = ""
    #: How a picture is drawn: ``"kitty"`` (the kitty graphics protocol),
    #: ``"sixel"``, or ``""`` for not at all.  Nothing in the environment says
    #: so, so it is ``""`` until the terminal has been asked
    #: (:attr:`probe_graphics`) or ``NAVKIT_GRAPHICS`` has said.
    graphics: str = ""
    #: Whether the application should ask the terminal which of the two it
    #: speaks (:meth:`navkit.terminal.Terminal.query_graphics`): an interactive
    #: terminal, no multiplexer in between, and ``NAVKIT_GRAPHICS`` unset.
    probe_graphics: bool = False
    #: Which code points the terminal draws in one cell, and how wide it
    #: makes it: one of :data:`navkit.graphemes.MODES`.  Guessed from the
    #: environment, then measured once the terminal is running
    #: (:attr:`probe_clusters`) unless ``NAVKIT_CLUSTERS`` said.
    clusters: str = "codepoints"
    #: Whether :meth:`navkit.terminal.Terminal.start` measures it.
    probe_clusters: bool = False
    #: One cell's ``(width, height)`` in pixels, or ``None`` while unknown --
    #: what a picture is scaled by to fill whole cells.
    cell_px: tuple[int, int] | None = None
    #: Whether to ask for focus reports (``CSI ? 1004 h``): the terminal then
    #: sends ``CSI I`` and ``CSI O`` as its window gains and loses the focus,
    #: which is how the application knows nobody is looking
    #: (:attr:`navkit.application.Application.terminal_focused`).  A terminal
    #: that does not know it ignores it; the Linux console has no windows.
    focus_reports: bool = True
    #: How a desktop notification is sent (:mod:`navkit.notify`): one of
    #: :data:`NOTIFICATIONS` -- ``"osc9"`` or ``"osc777"`` through the
    #: terminal, which reaches the desktop over ssh too, ``"notify-send"`` on
    #: this machine's own desktop, or ``"none"``.
    notifications: str = "none"

    @property
    def truecolor(self) -> bool:
        """Whether the terminal takes 24-bit colour."""
        return self.colors >= TRUECOLOR

    @property
    def monochrome(self) -> bool:
        """Whether the terminal has fewer than the eight ANSI colours."""
        return self.colors < ANSI

    def rgb(self, color: Color | None) -> tuple[int, int, int] | None:
        """*color* as the ``(r, g, b)`` this terminal shows it as, or ``None``.

        For a sequence that takes a colour and no palette index -- OSC 12, the
        cursor's.  An index below 16 is the pinned palette's when there is one;
        without, only the terminal's theme knows it, and the answer is
        ``None``, as it is for no colour and on a monochrome terminal.
        """
        if color is None or self.monochrome:
            return None
        if self.palette and isinstance(color, int) and 0 <= color < len(self.palette):
            return self.palette[color]
        return _known_rgb(color)

    @property
    def nerd_font(self) -> bool:
        """Whether the font is assumed to draw Nerd Font icons."""
        return self.glyphs >= GLYPHS_NERD

    @property
    def unicode(self) -> bool:
        """Whether the font is assumed to draw Unicode's box and block characters, not just ASCII.
        """
        return self.glyphs >= GLYPHS_UNICODE

    @classmethod
    def detect(
        cls,
        env: Mapping[str, str] | None = None,
        *,
        is_tty: bool = True,
        palette: tuple[tuple[int, int, int], ...] | None = None,
        glyphs: int | None = None,
        colors: int | None = None,
    ) -> TerminalInfo:
        """Read the environment for what this terminal admits to.

        The rules, most specific first:

        - ``NAVKIT_COLORS`` wins outright, being the escape hatch for when the
          rest of this guesses wrong.  It takes a depth name or a number.
        - ``NO_COLOR`` set to anything means no colour, per no-color.org.
        - ``COLORTERM`` is the only reliable statement of truecolor support.
        - ``TERM`` carrying ``256color`` means the extended palette; ``dumb``
          or nothing at all means a terminal that cannot be assumed to do
          anything, and the interactive features are switched off with it.
        - Anything else gets sixteen colours, which has been safe since about
          1990 and is the conservative half of a guess that has to be made.

        *palette* is the caller's own answer to what an index means -- an
        application that transcribes a fixed palette states it here rather than
        discovering it, since no environment variable could say.
        ``NAVKIT_PALETTE`` overrides it either way: ``dos`` or ``vga`` pins the
        VGA registers, ``terminal`` (or ``none``, ``off``) hands the question
        back to the terminal's own theme.

        *colors* is the caller's own answer to the depth: it replaces the
        guess from ``COLORTERM``/``TERM`` and outranks ``NO_COLOR`` (which
        defers to user configuration, as no-color.org asks), though not a
        plain terminal, which stays monochrome; ``NAVKIT_COLORS`` still
        overrides it.

        *glyphs* is the same arrangement for the character repertoire, and
        ``NAVKIT_GLYPHS`` (``ascii``, ``unicode``, ``nerd``) overrides it.  Left
        to itself the guess runs: a plain terminal gets ASCII, one of the
        emulators in :func:`_nerd_font` gets the Nerd tier, a UTF-8 locale gets
        Unicode, a legacy charset Unicode if it draws boxes (KOI8-R, CP866) and
        ASCII if not, and anything else gets ASCII -- conservative in the same
        direction as the colour guess, since a missing glyph is a replacement
        box on every line of the frame.

        ``NAVKIT_CHARSET`` names the terminal's character set, else the
        locale's codeset does (:attr:`charset`); a legacy one decides the
        glyph tier by what it can draw.

        ``NAVKIT_KEYBOARD`` (``kitty``, or ``legacy``) says whether to push the
        kitty keyboard protocol, which is otherwise pushed on any interactive
        terminal.

        ``NAVKIT_BIDI`` (``app`` or ``words``) says how right-to-left text is
        written out (:attr:`bidi`), which is otherwise ``words`` in kitty and
        ``app`` everywhere else.

        ``NAVKIT_HYPERLINKS`` (``on`` or ``off``) says whether to write OSC 8
        hyperlinks, which are otherwise written on any interactive terminal
        but the Linux console.  ``NAVKIT_CLIPBOARD`` does the same for OSC 52.

        ``NAVKIT_FOCUS`` (``on`` or ``off``) says whether to ask for focus
        reports, which are otherwise asked of any interactive terminal but the
        Linux console.  ``NAVKIT_NOTIFY`` (``osc9``, ``osc777``,
        ``notify-send`` or ``none``) says how a desktop notification is sent,
        which is otherwise guessed by :func:`_notifications`.

        ``NAVKIT_GRAPHICS`` (``kitty``, ``sixel`` or ``none``) says how a
        picture is drawn, which is otherwise asked of the terminal once it is
        running -- but not inside tmux or screen, which pass neither protocol
        on unless told to, nor on the Linux console.

        ``NAVKIT_CLUSTERS`` (``codepoints``, ``marks`` or ``graphemes``) says
        how the terminal groups a letter and its vowel signs into cells
        (:mod:`navkit.graphemes`), which is otherwise measured at the start.
        """
        env = os.environ if env is None else env
        plain = not is_tty or env.get("TERM", "") in ("", "dumb")

        stated, colors = colors, ANSI_BRIGHT
        if plain:
            colors = MONOCHROME
        elif env.get("COLORTERM", "").lower() in ("truecolor", "24bit"):
            colors = TRUECOLOR
        elif "256color" in env.get("TERM", ""):
            colors = EXTENDED

        if env.get("NO_COLOR"):
            colors = MONOCHROME
        if stated is not None and not plain:
            colors = stated
        colors = depth_named(env.get("NAVKIT_COLORS", ""), colors)

        charset = charset_named(env.get("NAVKIT_CHARSET", "")) if env.get("NAVKIT_CHARSET") else None
        if charset is None:
            charset = _charset(env)
        legacy = not is_utf8(charset)

        if glyphs is None:
            if plain:
                glyphs = GLYPHS_ASCII
            elif legacy:
                # A legacy charset: frames as lines where it has them (KOI8-R,
                # CP866), else ASCII; never the Nerd tier, whose icons it has not.
                glyphs = GLYPHS_UNICODE if _draws_boxes(charset) else GLYPHS_ASCII
            elif _nerd_font(env):
                glyphs = GLYPHS_NERD
            elif _utf8(env):
                glyphs = GLYPHS_UNICODE
            else:
                glyphs = GLYPHS_ASCII
        glyphs = tier_named(env.get("NAVKIT_GLYPHS", ""), glyphs)

        keyboard = env.get("NAVKIT_KEYBOARD", "").strip().lower()
        kitty_keyboard = not plain
        if keyboard in ("legacy", "none", "off"):
            kitty_keyboard = False
        elif keyboard == "kitty":
            kitty_keyboard = True

        hyperlinks = not plain and env.get("TERM", "") != "linux"
        choice = env.get("NAVKIT_HYPERLINKS", "").strip().lower()
        if choice in ("on", "yes", "1"):
            hyperlinks = True
        elif choice in ("off", "no", "0", "none"):
            hyperlinks = False

        clipboard = not plain and env.get("TERM", "") != "linux"
        choice = env.get("NAVKIT_CLIPBOARD", "").strip().lower()
        if choice in ("on", "yes", "1"):
            clipboard = True
        elif choice in ("off", "no", "0", "none"):
            clipboard = False

        cursor_color = not plain and env.get("TERM", "") != "linux"
        choice = env.get("NAVKIT_CURSOR_COLOR", "").strip().lower()
        if choice in ("on", "yes", "1"):
            cursor_color = True
        elif choice in ("off", "no", "0", "none"):
            cursor_color = False

        braille = env.get("TERM", "") != "linux"

        focus_reports = not plain and env.get("TERM", "") != "linux"
        choice = env.get("NAVKIT_FOCUS", "").strip().lower()
        if choice in ("on", "yes", "1"):
            focus_reports = True
        elif choice in ("off", "no", "0", "none"):
            focus_reports = False

        notifications = env.get("NAVKIT_NOTIFY", "").strip().lower()
        if notifications in ("off", "no", "0"):
            notifications = NOTIFY_NONE
        if notifications not in NOTIFICATIONS:
            notifications = NOTIFY_NONE if plain else _notifications(env)

        bidi = env.get("NAVKIT_BIDI", "").strip().lower()
        if bidi not in BIDI_TIERS:
            bidi = _bidi(env)

        choice = env.get("NAVKIT_PALETTE", "").strip().lower()
        if choice in ("dos", "vga"):
            palette = VGA_PALETTE
        elif choice in ("terminal", "none", "off"):
            palette = None

        graphics, probe = "", False
        choice = env.get("NAVKIT_GRAPHICS", "").strip().lower()
        if choice in GRAPHICS:
            graphics = choice
        elif choice not in ("none", "off", "no", "0"):
            probe = not plain and env.get("TERM", "") != "linux" and not _multiplexer(env)

        clusters = env.get("NAVKIT_CLUSTERS", "").strip().lower()
        probe_clusters = False
        if clusters not in graphemes.MODES:
            clusters = _clusters(env)
            probe_clusters = not plain and env.get("TERM", "") != "linux"

        return cls(
            graphics=graphics,
            probe_graphics=probe,
            clusters=clusters,
            probe_clusters=probe_clusters,
            colors=colors,
            palette=palette,
            glyphs=glyphs,
            charset=charset,
            braille=braille and not legacy,
            bidi=bidi,
            reorders=_reorders(env),
            multiplexer=_multiplexer(env),
            alt_screen=not plain,
            mouse=not plain,
            bracketed_paste=not plain,
            title=not plain,
            kitty_keyboard=kitty_keyboard,
            modify_other_keys=kitty_keyboard,
            keypad=not plain,
            hyperlinks=hyperlinks,
            clipboard=clipboard,
            cursor_color=cursor_color,
            focus_reports=focus_reports,
            notifications=notifications,
        )

    def adapt(self, color: Color | None, *, pinned: bool = True) -> Color | None:
        """*color* as the nearest thing this terminal can actually name.

        *pinned* False skips the palette for this colour: an index then means
        what the terminal's own theme says, whatever :attr:`palette` holds --
        which is what a child program's output asks for.

        With no :attr:`palette` set, an index the terminal can name is returned
        untouched, so a sheet that says ``blue`` keeps whatever blue the user's
        own theme paints.  Only a colour it cannot name -- a truecolor triple
        on a sixteen-colour tty, a 256-palette index on an eight-colour one --
        is quantised, and then against a fixed reference.

        With a palette set, an index is first resolved to the colour that
        palette holds for it and then treated like any other triple.  On a
        sixteen-colour terminal that is a round trip: :func:`_nearest` searches
        the very table :data:`VGA_PALETTE` came from and hands back the index
        it started with.  So pinning only ever changes what a terminal that can
        do better is asked for, which is what makes it safe to do by default.
        """
        if color is None:
            return color
        if self.monochrome:
            return None
        if (
            pinned
            and self.palette
            and isinstance(color, int)
            and 0 <= color < len(self.palette)
        ):
            color = self.palette[color]
        if self.colors >= TRUECOLOR:
            return color
        if isinstance(color, int) and color < min(self.colors, ANSI_BRIGHT):
            return color
        rgb = rgb_of(color)
        if self.colors >= EXTENDED:
            return _nearest(rgb, EXTENDED)
        nearest = _nearest(rgb, ANSI_BRIGHT)
        # An eight-colour terminal has no bright half; fold onto the base hue
        # rather than dropping to the nearest of eight, which would send a
        # bright yellow to brown by way of a much longer detour.
        return nearest if self.colors >= ANSI_BRIGHT else nearest % ANSI

    def adapt_style(self, style: Style) -> Style:
        """*style* with both its colours put through :meth:`adapt`, and its
        link dropped if this terminal is not to be sent one.

        A ``dim`` style is dimmed here, by colour, wherever that colour is
        known -- see :func:`_dim`.
        """
        pinned = not style.terminal_palette
        fg, bg = self.adapt(style.fg, pinned=pinned), self.adapt(style.bg, pinned=pinned)
        dim = style.dim
        if dim and self.colors >= TRUECOLOR:
            fg, bg, dim = _dim(fg, bg)
        link = style.link if self.hyperlinks else None
        if fg == style.fg and bg == style.bg and dim == style.dim and link == style.link:
            return style
        return replace(style, fg=fg, bg=bg, dim=dim, link=link)

    def sgr(self, style: Style) -> str:
        """The escape sequence selecting *style* on this terminal."""
        return _sgr(self, style)


#: How far a dimmed foreground is mixed toward its background.  Lighter than
#: Ghostty's ``faint-opacity`` default of 0.5, because the background dims too.
DIM_FOREGROUND = 0.35
#: What a dimmed background is scaled by.  SGR 2 never touches a background.
DIM_BACKGROUND = 0.75


def _known_rgb(color: Color | None) -> tuple[int, int, int] | None:
    """*color*'s exact value, or ``None`` if only the terminal knows it.

    An index below 16 is the terminal's theme's business -- :meth:`adapt` has
    already resolved one when a palette is pinned -- and the cube and the grey
    ramp above it are fixed.
    """
    if isinstance(color, tuple):
        return color
    if isinstance(color, int) and color >= ANSI_BRIGHT:
        return rgb_of(color)
    return None


def _dim(
    fg: Color | None, bg: Color | None,
) -> tuple[Color | None, Color | None, bool]:
    """Faint as colours: *fg*, *bg*, and whether SGR 2 is still needed.

    **SGR 2 is not a colour, and terminals disagree about it.** VTE -- and so
    xfce4-terminal, GNOME Terminal and every other terminal built on it --
    dims only a foreground named by *index*, and draws a direct-RGB one at
    full strength.  Ghostty and JediTerm dim both.  A pinned palette on a
    truecolor terminal sends nothing but direct RGB, so on VTE a faint frame
    came out exactly as bright as the frame before it.  And none of them dims
    a background at all.

    So wherever the colour is known it is dimmed here: the background scaled
    toward black, the foreground mixed toward that dimmed background (or
    toward black when the background is the terminal's default).  SGR 2 is
    kept only for a foreground whose value only the terminal knows -- its
    default, or an unpinned index -- which is the one case every terminal
    does dim.  Only a truecolor terminal comes here: below it a computed
    colour would be quantised to something coarser than the dimming itself.
    """
    bg_rgb = _known_rgb(bg)
    if bg_rgb is not None:
        bg = bg_rgb = tuple(round(c * DIM_BACKGROUND) for c in bg_rgb)
    fg_rgb = _known_rgb(fg)
    if fg_rgb is None:
        return fg, bg, True
    toward = bg_rgb if bg_rgb is not None else (0, 0, 0)
    fg = tuple(
        round(c + (t - c) * DIM_FOREGROUND) for c, t in zip(fg_rgb, toward)
    )
    return fg, bg, False


@lru_cache(maxsize=2048)
def _sgr(info: TerminalInfo, style: Style) -> str:
    """Memoised because a frame asks for very few distinct styles, repeatedly."""
    return info.adapt_style(style).sgr()


#: Everything on, for a caller that has no terminal to ask -- rendering to a
#: string, a test, a buffer someone else will decide what to do with.
FULL = TerminalInfo(colors=TRUECOLOR, glyphs=GLYPHS_NERD)
