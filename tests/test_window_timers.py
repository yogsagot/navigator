"""The windows that refresh on a clock do it with a ``Timer`` child.

The game's clock is a ``Timer`` at ``tetris.TICK``.  (The Process list's and the
System monitor's tickers, which follow their settings, are the processes
plugin's tests now.)
"""

from __future__ import annotations

from navigator.lib.utilities import tetris


def test_the_game_s_clock_is_a_timer_at_tick():
    from navigator.widgets.game.game_window import GameWindow

    assert GameWindow().clock.interval == round(tetris.TICK * 1000)
