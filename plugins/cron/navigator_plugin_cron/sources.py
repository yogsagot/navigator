"""Everything that runs on a schedule, as rows of one list: the user's
crontab (``crontab -l``), ``/etc/crontab`` and ``/etc/cron.d``, and systemd's
timers, the system's and the user's own.  Read on a thread; a source that is
not there (no cron installed, no systemd) is simply empty."""

from __future__ import annotations

import datetime
import getpass
import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from navigator_plugin_cron import crontab

#: Where the system's crontabs are; the tests put their own.
ETC = Path("/etc")
TIMEOUT = 15


@dataclass(frozen=True)
class Row:
    """One scheduled thing."""

    kind: str               # "crontab" (the user's), "cron" (a system file's), "timer"
    schedule: str
    next: float | None      # when it runs next, or None (not known, @reboot, inactive)
    last: float | None      # when it last ran (timers only)
    user: str
    source: str             # the crontab file, "crontab" for the user's own, or the timer unit
    line: int = 0
    command: str = ""       # what runs: the command, or the service a timer starts
    user_unit: bool = False

    @property
    def is_timer(self) -> bool:
        return self.kind == "timer"


def _run(argv: list[str]) -> subprocess.CompletedProcess[str] | None:
    if shutil.which(argv[0]) is None:
        return None
    try:
        return subprocess.run(argv, capture_output=True, text=True, timeout=TIMEOUT, stdin=subprocess.DEVNULL,
                              env=dict(os.environ, LC_ALL="C"))
    except (OSError, subprocess.TimeoutExpired):
        return None


def user_crontab() -> str:
    """The user's crontab, "" for none."""
    done = _run(["crontab", "-l"])
    return done.stdout if done is not None and done.returncode == 0 else ""


def _when(job: crontab.Job, now: datetime.datetime) -> float | None:
    found = crontab.next_run(job.schedule, now)
    return found.timestamp() if found else None


def cron_rows(now: datetime.datetime) -> list[Row]:
    rows: list[Row] = []
    me = getpass.getuser()
    for job in crontab.parse(user_crontab(), "crontab", system=False, owner=me):
        rows.append(Row("crontab", job.schedule, _when(job, now), None, me, "crontab", job.line, job.command))
    system_files = [ETC / "crontab"]
    try:
        system_files += sorted(path for path in (ETC / "cron.d").iterdir()
                               if path.is_file() and not path.name.startswith(".") and "~" not in path.name)
    except OSError:
        pass
    for path in system_files:
        try:
            text = path.read_text("utf-8", "replace")
        except OSError:
            continue
        for job in crontab.parse(text, str(path), system=True):
            rows.append(Row("cron", job.schedule, _when(job, now), None, job.user, str(path), job.line, job.command))
    return rows


def _usec(value: object) -> float | None:
    try:
        number = int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None
    return number / 1e6 if number > 0 else None


def timer_rows(*, user: bool) -> list[Row]:
    argv = ["systemctl", *(["--user"] if user else []), "list-timers", "--all", "--output=json", "--no-pager"]
    done = _run(argv)
    if done is None or done.returncode != 0:
        return []
    try:
        timers = json.loads(done.stdout or "[]")
    except ValueError:
        return []
    who = getpass.getuser() if user else "root"
    rows = []
    for timer in timers if isinstance(timers, list) else ():
        unit = str(timer.get("unit") or "")
        if not unit:
            continue
        rows.append(Row("timer", "", _usec(timer.get("next")), _usec(timer.get("last")), who, unit, 0,
                        str(timer.get("activates") or ""), user))
    return rows


#: What the time is, for the next runs: a function, so a test can say (the window's order follows it).
clock = datetime.datetime.now


def gather(now: datetime.datetime | None = None) -> list[Row]:
    """Every scheduled thing, sooner first (what never runs again last)."""
    now = now or clock()
    rows = [*cron_rows(now), *timer_rows(user=False), *timer_rows(user=True)]
    return sorted(rows, key=lambda row: (row.next is None, row.next or 0.0, row.source, row.line))
