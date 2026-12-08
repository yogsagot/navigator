"""The cron plugin's commands: opening the window (run from outside any widget), and the window's own."""

from __future__ import annotations

from navkit.commands import Command


class ShowCron(Command):
    """Utilities > Cron jobs and timers: the window."""

    title = "Cron jobs and timers"


class CronEdit(Command):
    """F4: the crontab the job is in, in the editor (the user's own written back when saved)."""

    title = "Edit crontab"


class CronNew(Command):
    """Ins: a new job in the user's crontab."""

    title = "New cron job"


class CronLog(Command):
    """F3: a timer's service's journal, followed in the viewer."""

    title = "Timer's journal"


class CronRunNow(Command):
    """F5: a timer's service started now; a cron job's command put on the command line."""

    title = "Run now"
