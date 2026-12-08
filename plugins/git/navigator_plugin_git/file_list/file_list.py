"""Changed files: a status letter and a path, as git and the panels mark them.

The Log's details list a commit's files (:class:`~navigator_plugin_git.repo.CommitFile`);
the Commit window lists the work tree's changes (:class:`~navigator_plugin_git.repo.Change`)
under group headings -- *Staged*, *Changes*, *Conflicts*, *Untracked* -- as
PyCharm's Commit window does.  A heading is a :class:`Heading` row; the
cursor may rest on it, and what acts on files acts on its group then.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from navkit.i18n import tr
from navkit.style import Style

from navigator.lib.system.gitstatus import CLASSES
from navigator.widgets.shell.process_list import ColumnList

#: The status letter's column.
STATUS_WIDTH = 3


@dataclass(frozen=True)
class Heading:
    """A group's title row in the Commit window: *group* and how many files it has."""

    group: str
    count: int


def group_title(group: str) -> str:
    """The heading for a group of changes (``staged``, ``changes``, ``conflict``, ``untracked``),
    translated."""
    return {"staged": tr("Staged"), "changes": tr("Changes"), "conflict": tr("Conflicts"),
            "untracked": tr("Untracked")}.get(group, group)


class FileList(ColumnList):
    """Files, a status letter each, and in the Commit window their groups' headings."""

    WIDTHS = (STATUS_WIDTH, None)
    SORTS = ("status", "path")

    parts = ColumnList.parts + ("status", "group")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.sort = "-"

    def titles(self) -> tuple[str, ...]:
        """The column titles: the status letter's, and the file's."""
        return ("", tr("File"))

    def cells(self, row: Any) -> list[tuple[str, bool]]:
        if isinstance(row, Heading):
            return [("", False), (f"{group_title(row.group)} ({row.count})", False)]
        path = f"{row.old_path} → {row.path}" if getattr(row, "old_path", "") else row.path
        return [(row.status, False), (path, False)]

    def row_text(self, index: int, item: Any) -> str:
        return group_title(item.group) if isinstance(item, Heading) else item.path

    def row_style(self, index: int, item: Any) -> Style:
        if isinstance(item, Heading):
            return self.part_style("group", selected=self.row_selected(index))
        return super().row_style(index, item)

    def render_row(self, surface: Any, y: int, index: int, item: Any) -> None:
        super().render_row(surface, y, index, item)
        if isinstance(item, Heading):
            return
        # The letter in the panels' git colours.
        x, width = self.columns()[0]
        letter = "U" if item.status == "U" else item.status
        kind = CLASSES.get({"C": "R", "T": "M"}.get(letter, letter), "modified")
        surface.draw_text(x + 1, y, letter, self.part_style("status", classes=(kind,),
                                                            selected=self.row_selected(index)), 1)

    @property
    def current_file(self) -> Any:
        """The file under the cursor, or None on a heading or an empty list."""
        item = self.selected
        return None if item is None or isinstance(item, Heading) else item


__all__ = ["FileList", "Heading", "group_title"]
