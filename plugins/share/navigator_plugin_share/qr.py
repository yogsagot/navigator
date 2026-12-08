"""A QR code drawn in the terminal: two rows of modules a line, with ``▀``, ``▄``, ``█`` and spaces, a
quiet zone of two modules round it.  segno makes the code; without it there is none (the URL alone)."""

from __future__ import annotations

QUIET = 2


def available() -> bool:
    try:
        import segno  # noqa: F401
    except ImportError:
        return False
    return True


def rows(text: str) -> list[str] | None:
    """*text* as a QR code's lines, light modules drawn: the widget's colours must be dark on light. None
    without segno."""
    try:
        import segno
    except ImportError:
        return None
    matrix = [list(row) for row in segno.make(text, error="m", micro=False).matrix]
    size = len(matrix)
    blank = [0] * (size + 2 * QUIET)
    padded = [blank] * QUIET + [[0] * QUIET + row + [0] * QUIET for row in matrix] + [blank] * QUIET
    if len(padded) % 2:
        padded.append(blank)
    lines = []
    for top, bottom in zip(padded[::2], padded[1::2]):
        # A dark module is the background (a space); a light one is drawn in the foreground.
        line = []
        for upper, lower in zip(top, bottom):
            light_up, light_down = not upper, not lower
            line.append("█" if light_up and light_down else "▀" if light_up else "▄" if light_down else " ")
        lines.append("".join(line))
    return lines
