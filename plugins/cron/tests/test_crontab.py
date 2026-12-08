"""Crontab lines read, and when each runs next."""

from __future__ import annotations

import datetime

from navigator_plugin_cron import crontab

NOW = datetime.datetime(2026, 12, 8, 10, 7)  # a Tuesday


def test_user_and_system_formats():
    user = crontab.parse("MAILTO=a@b\n# c\n*/5 * * * *  /bin/do  this  now\n@daily  backup.sh\nbad line\n", "crontab",
                         system=False, owner="ann")
    assert [(j.schedule, j.command, j.line, j.user) for j in user] == [
        ("*/5 * * * *", "/bin/do  this  now", 3, "ann"), ("@daily", "backup.sh", 4, "ann")]
    system = crontab.parse("17 * * * * root cd / && run-parts /etc/cron.hourly\n", "/etc/crontab", system=True)
    assert [(j.user, j.command) for j in system] == [("root", "cd / && run-parts /etc/cron.hourly")]


def test_next_run():
    def when(schedule):
        found = crontab.next_run(schedule, NOW)
        return found.strftime("%Y-%m-%d %H:%M %a") if found else None

    assert when("*/15 * * * *") == "2026-12-08 10:15 Tue"
    assert when("0 3 * * mon") == "2026-12-14 03:00 Mon"
    assert when("0 0 * * 7") == "2026-12-13 00:00 Sun"  # Sunday as 7
    assert when("30 6 1 jan *") == "2027-01-01 06:30 Fri"
    assert when("0 12 13 * fri") == "2026-12-11 12:00 Fri"  # day of month OR day of week
    assert when("@hourly") == "2026-12-08 11:00 Tue"
    assert when("0 0 31 2 *") is None and when("@reboot") is None and when("99 * * * *") is None
