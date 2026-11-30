"""Which characters a terminal puts in one cell, and how wide that cell is.

Terminals disagree, and Indic scripts are where it shows.  A spacing vowel
sign (Devanagari's ा and ि, Bengali's া, category Mc) follows its consonant,
and a consonant joined to the next by a virama (क्ष) is drawn as one
conjunct.  Measured with a cursor position report, ``काक्षा`` takes:

- five columns in VTE (xfce4-terminal, GNOME Terminal) and xterm, which
  measure one code point at a time: the vowel sign has a cell of its own and
  only the virama (Mn) is zero width -- :data:`CODEPOINTS`, what navkit
  always did;
- three in kitty 0.32, which folds every mark, the spacing ones too, into the
  cell before it -- :data:`MARKS`;
- four in ghostty, which splits text into Unicode grapheme clusters (UAX #29
  with the Indic conjunct rule, GB9c) and makes a cluster two cells wide once
  anything after its first code point has a width of its own: ``का`` is one
  wide cell and ``क्षा`` another -- :data:`GRAPHEMES`.

When navkit's measure is not the terminal's, everything to the right of the
text on that row is drawn where the terminal's cursor got to, not where navkit
put it: frames end ragged, and a diff that rewrites one cell of a cluster
splits it into blanks.  So the terminal is asked once, at the start
(:meth:`navkit.terminal.Terminal.start`), and :func:`use` makes its answer
the measure: :func:`navkit.bidi.layout` groups code points into cells by
:func:`joins`, and :func:`navkit.screen.char_width` measures a cell by it.
``NAVKIT_CLUSTERS`` names one outright.
"""

from __future__ import annotations

import unicodedata

CODEPOINTS = "codepoints"
MARKS = "marks"
GRAPHEMES = "graphemes"
MODES = (CODEPOINTS, MARKS, GRAPHEMES)

#: What the terminal is believed to do: set through :func:`use`.
MODE = CODEPOINTS

#: The text measured, and how many columns each model makes it.
PROBE = "काक्षा"  # काक्षा
PROBE_WIDTHS = {5: CODEPOINTS, 3: MARKS, 4: GRAPHEMES}

_ZWJ = "‍"
_VS16 = "️"
_REGIONAL_A = "\U0001f1e6"
_REGIONAL_Z = "\U0001f1ff"

#: Spacing marks that are letters by category (Thai's and Lao's sara am).
_SPACING_LETTERS = frozenset("ำຳ")

#: The viramas that join two consonants into one cluster (InCB=Linker).
_LINKERS = frozenset("्্્୍్്")

#: The consonants they join (InCB=Consonant), as ranges.
_CONSONANTS = (
    (0x0915, 0x0939), (0x0958, 0x095F), (0x0978, 0x097F),
    (0x0995, 0x09A8), (0x09AA, 0x09B0), (0x09B2, 0x09B2), (0x09B6, 0x09B9),
    (0x09DC, 0x09DD), (0x09DF, 0x09DF), (0x09F0, 0x09F1),
    (0x0A95, 0x0AA8), (0x0AAA, 0x0AB0), (0x0AB2, 0x0AB3), (0x0AB5, 0x0AB9), (0x0AF9, 0x0AF9),
    (0x0B15, 0x0B28), (0x0B2A, 0x0B30), (0x0B32, 0x0B33), (0x0B35, 0x0B39),
    (0x0B5C, 0x0B5D), (0x0B5F, 0x0B5F), (0x0B71, 0x0B71),
    (0x0C15, 0x0C28), (0x0C2A, 0x0C39), (0x0C58, 0x0C5A),
    (0x0D15, 0x0D3A),
)


def use(mode: str) -> None:
    """Measure text as *mode* (one of :data:`MODES`) from now on."""
    global MODE
    if mode not in MODES or mode == MODE:
        return
    MODE = mode
    from navkit import bidi  # bidi imports this module

    bidi.layout.cache_clear()
    bidi._ordered_cells.cache_clear()


def mode_of_width(columns: int) -> str | None:
    """The mode a terminal is in that moved its cursor *columns* for
    :data:`PROBE`, or None when it is none of the three."""
    return PROBE_WIDTHS.get(columns)


def is_mark(char: str) -> bool:
    """Whether *char* draws on the cell before it rather than one of its own,
    in the current mode."""
    category = unicodedata.category(char)
    if category in ("Mn", "Me"):
        return True
    return category == "Mc" and MODE != CODEPOINTS


def _consonant(char: str) -> bool:
    code = ord(char)
    if not 0x0915 <= code <= 0x0D3A:
        return False
    return any(low <= code <= high for low, high in _CONSONANTS)


def _conjunct_open(cluster: str) -> bool:
    """Whether *cluster* ends in a consonant and a virama, with nothing but
    marks between them: the next consonant joins it (GB9c)."""
    linked = False
    for char in reversed(cluster):
        if char in _LINKERS:
            linked = True
        elif char == _ZWJ or unicodedata.category(char) == "Mn":
            continue
        else:
            return linked and _consonant(char)
    return False


def _pictographic(char: str) -> bool:
    code = ord(char)
    return 0x1F000 <= code <= 0x1FAFF or 0x2600 <= code <= 0x27BF


def joins(cluster: str, char: str) -> bool:
    """Whether *char* goes into the cell *cluster* already holds."""
    if not cluster:
        return False
    if (
        _REGIONAL_A <= char <= _REGIONAL_Z
        and len(cluster) == 1
        and _REGIONAL_A <= cluster <= _REGIONAL_Z
    ):
        return True
    if is_mark(char):
        return True
    if MODE != GRAPHEMES:
        return False
    if char == _ZWJ or char in _SPACING_LETTERS or "\U0001f3fb" <= char <= "\U0001f3ff":
        return True
    if cluster[-1] == _ZWJ and _pictographic(char) and _pictographic(cluster[0]):
        return True
    return _consonant(char) and _conjunct_open(cluster)


def cluster_width(cluster: str, width_of) -> int:
    """How many cells *cluster*, more than one code point, takes; *width_of*
    measures one code point (:func:`navkit.screen.char_width`)."""
    base = width_of(cluster[0])
    if MODE == GRAPHEMES and (
        _VS16 in cluster or any(width_of(char) for char in cluster[1:])
    ):
        return 2
    return base
