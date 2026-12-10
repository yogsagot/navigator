"""The Process list's and the System monitor's tickers: each a ``Timer`` child following its
``[plugin_processes]`` interval, so a new value is taken at once rather than the next time the window opens, and
0 stops it.  Were Navigator's ``tests/test_window_timers.py``'s."""

from __future__ import annotations

from navigator_plugin_processes.settings import settings


def test_the_monitor_s_ticker_follows_its_setting():
    from navigator_plugin_processes.monitor_window import MonitorWindow

    settings().monitor_refresh = 3
    window = MonitorWindow()
    assert window.ticker.interval == 3000
    settings().monitor_refresh = 0
    assert window.ticker.interval == 0


def test_the_process_list_s_ticker_follows_its_setting():
    from navigator_plugin_processes.process_window import ProcessWindow

    settings().refresh = 2
    window = ProcessWindow()
    assert window.ticker.interval == 2000
    settings().refresh = 5
    assert window.ticker.interval == 5000
