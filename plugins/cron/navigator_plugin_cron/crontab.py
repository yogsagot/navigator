"""Crontab files read into jobs, and when each runs next.

Three formats, as cron reads them: a user's crontab (``crontab -l``: five
time fields, then the command), and ``/etc/crontab`` and ``/etc/cron.d/*``
(a user's name between the time fields and the command).  ``@reboot``,
``@yearly``, ``@monthly``, ``@weekly``, ``@daily``/``@midnight`` and
``@hourly`` stand for their schedules; environment lines (``MAILTO=...``) and
comments are not jobs.

:func:`next_run` is cron's arithmetic: names and numbers, ``*``, ranges,
lists and steps, Sunday as 0 or 7, and -- as cron has it -- a day of the month
and a day of the week both restricted meaning *either*.
"""

from __future__ import annotations

import datetime
import re
from dataclasses import dataclass

MACROS = {"@yearly": "0 0 1 1 *", "@annually": "0 0 1 1 *", "@monthly": "0 0 1 * *", "@weekly": "0 0 * * 0",
          "@daily": "0 0 * * *", "@midnight": "0 0 * * *", "@hourly": "0 * * * *"}
_MONTHS = {name: number for number, name in enumerate(
    ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
_DAYS = {name: number for number, name in enumerate(("sun", "mon", "tue", "wed", "thu", "fri", "sat"))}
_ENV = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*\s*=")
#: How far ahead a next run is looked for before giving up (a 30 February).
HORIZON_DAYS = 366 * 5


@dataclass(frozen=True)
class Job:
    """One line of a crontab: its schedule, user (a system file's), command, and where it is."""

    schedule: str
    command: str
    source: str
    line: int
    user: str = ""


def parse(text: str, source: str, *, system: bool, owner: str = "") -> list[Job]:
    """The jobs in a crontab's *text*; *system* for ``/etc/crontab``'s format (a user field)."""
    jobs = []
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#") or _ENV.match(line):
            continue
        fields = line.split()
        if fields[0].startswith("@"):
            schedule, rest = fields[0], fields[1:]
        else:
            if len(fields) < 6:
                continue
            schedule, rest = " ".join(fields[:5]), fields[5:]
        user = owner
        if system:
            if not rest:
                continue
            user, rest = rest[0], rest[1:]
        if not rest:
            continue
        # The command as written: everything after the schedule (and user).
        command = raw.strip()
        for word in [*schedule.split(), *( [user] if system else [])]:
            command = command[command.index(word) + len(word):].lstrip()
        jobs.append(Job(schedule, command, source, number, user))
    return jobs


def _values(field: str, low: int, high: int, names: dict[str, int]) -> set[int]:
    found: set[int] = set()
    for part in field.lower().split(","):
        step = 1
        if "/" in part:
            part, _, step_text = part.partition("/")
            step = int(step_text)
            if step < 1:
                raise ValueError(field)
        if part == "*":
            first, last = low, high
        elif "-" in part:
            a, _, b = part.partition("-")
            first, last = int(names.get(a, a)), int(names.get(b, b))
        else:
            first = int(names.get(part, part))
            last = high if step > 1 else first
        if not low <= first <= high or not low <= last <= high or first > last:
            raise ValueError(field)
        found.update(range(first, last + 1, step))
    return found


@dataclass(frozen=True)
class Schedule:
    minutes: set[int]
    hours: set[int]
    days: set[int]
    months: set[int]
    weekdays: set[int]
    any_day: bool
    any_weekday: bool


def compile_schedule(schedule: str) -> Schedule | None:
    """*schedule*'s five fields; None for ``@reboot``.  ``ValueError`` for one cron would not take."""
    schedule = MACROS.get(schedule.lower(), schedule)
    if schedule.lower() == "@reboot":
        return None
    fields = schedule.split()
    if len(fields) != 5:
        raise ValueError(schedule)
    weekdays = {0 if day == 7 else day for day in _values(fields[4], 0, 7, _DAYS)}
    return Schedule(_values(fields[0], 0, 59, {}), _values(fields[1], 0, 23, {}), _values(fields[2], 1, 31, {}),
                    _values(fields[3], 1, 12, _MONTHS), weekdays, fields[2] == "*", fields[4] == "*")


def next_run(schedule: str, now: datetime.datetime) -> datetime.datetime | None:
    """The first minute after *now* that *schedule* runs at; None for ``@reboot`` or a time that never comes."""
    try:
        compiled = compile_schedule(schedule)
    except ValueError:
        return None
    if compiled is None:
        return None
    moment = now.replace(second=0, microsecond=0) + datetime.timedelta(minutes=1)
    end = now + datetime.timedelta(days=HORIZON_DAYS)
    while moment <= end:
        if moment.month not in compiled.months:
            moment = (moment.replace(day=1, hour=0, minute=0) + datetime.timedelta(days=32)).replace(day=1)
            continue
        day_ok = moment.day in compiled.days
        weekday_ok = (moment.isoweekday() % 7) in compiled.weekdays
        if compiled.any_day and compiled.any_weekday:
            matches = True
        elif compiled.any_day:
            matches = weekday_ok
        elif compiled.any_weekday:
            matches = day_ok
        else:
            matches = day_ok or weekday_ok
        if not matches:
            moment = moment.replace(hour=0, minute=0) + datetime.timedelta(days=1)
            continue
        if moment.hour not in compiled.hours:
            moment = moment.replace(minute=0) + datetime.timedelta(hours=1)
            continue
        if moment.minute not in compiled.minutes:
            moment += datetime.timedelta(minutes=1)
            continue
        return moment
    return None
