"""How far a burst of wheel notches may move a short view.

A terminal may report one turn of the wheel as several events: ghostty's
``mouse-scroll-multiplier`` repeats it, a touchpad sends a stream.  At three
rows an event, a dropped list of six rows went past rows its reader never saw.
So the events of one burst -- those within :data:`BURST` seconds of its first,
which keeps a wheel spun on and on moving -- move a view by at most what it
shows, less one row kept in sight.
"""

from __future__ import annotations

import time

#: How long after its first event a burst lasts, in seconds.
BURST = 0.08


class WheelLimit:
    """The movement left to a burst of wheel events over one view."""

    __slots__ = ("_start", "_moved", "_sign")

    def __init__(self) -> None:
        self._start = float("-inf")
        self._moved = 0
        self._sign = 0

    def step(self, wanted: int, shown: int) -> int:
        """How much of *wanted* (signed) this event may move a view that shows
        *shown* rows: the burst's total kept to ``shown - 1``, at least one."""
        now = time.monotonic()
        sign = (wanted > 0) - (wanted < 0)
        if now - self._start > BURST or sign != self._sign:
            self._start, self._moved, self._sign = now, 0, sign
        room = max(1, shown - 1) - self._moved
        if room <= 0:
            return 0
        rows = min(abs(wanted), room)
        self._moved += rows
        return rows * sign


def limit_of(widget: object) -> WheelLimit:
    """*widget*'s own :class:`WheelLimit`, made the first time it is asked for."""
    limit = getattr(widget, "_wheel_limit", None)
    if limit is None:
        limit = WheelLimit()
        widget._wheel_limit = limit  # type: ignore[attr-defined]
    return limit
