"""The list in the cron window: a row per job or timer, under column titles, as Services' list is."""

from __future__ import annotations

import os
import time
from typing import Any

from navkit.i18n import tr
from navkit.style import Style

from navigator.widgets.shell.process_list import ColumnList


def when_text(stamp: float | None) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp)) if stamp else ""


class CronList(ColumnList):
    """When it runs next, on what schedule, as whom, from where, and what."""

    WIDTHS = (16, 14, 10, 18, None)
    SORTS = ("next", "schedule", "user", "source", "command")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.sort = "next"

    def titles(self) -> tuple[str, ...]:
        return (tr("Next", context="cron"), tr("Schedule"), tr("User"), tr("From"), tr("Command"))

    def cells(self, row: Any) -> list[tuple[str, bool]]:
        if row.is_timer:
            schedule, source, command = tr("timer"), row.source, f"→ {row.command}" if row.command else ""
            if row.user_unit:
                source += " " + tr("(yours)")
        else:
            schedule = row.schedule
            source = "crontab" if row.kind == "crontab" else os.path.basename(row.source)
            command = row.command
        nxt = when_text(row.next) or ("@reboot" if row.schedule.lower() == "@reboot" else "")
        return [(nxt, False), (schedule, False), (row.user, False), (source, False), (command, False)]

    def row_text(self, index: int, item: Any) -> str:
        return item.command or item.source

    def row_tooltip(self, index: int, item: Any) -> str:
        lines = [item.command or item.source]
        if item.last:
            lines.append(tr("Last run: {when}").format(when=when_text(item.last)))
        if item.kind == "cron":
            lines.append(f"{item.source}:{item.line}")
        return "\n".join(lines)

    def row_style(self, index: int, item: Any) -> Style:
        classes = ("idle",) if item.next is None else ()
        return self.part_style("row", classes=classes, selected=self.row_selected(index))
