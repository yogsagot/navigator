"""The catalogue's grid: a row a plugin of the index under column titles, as Process list's and Services' lists
are (``ColumnList``), each row coloured by what it is to this Navigator -- installed, with an update, not installed,
or with no release for it."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navkit.style import Style

from navigator.widgets.shell.process_list.process_list import ColumnList

#: Each column's width, a blank on either side of its text included.
STATUS_WIDTH = 13
ID_WIDTH = 12
NAME_WIDTH = 24
CATEGORY_WIDTH = 20
VERSION_WIDTH = 10
INSTALLED_WIDTH = 11

#: How wide the grid must be for the *Category* and *Description* columns: narrower, *Name* takes what is left, and
#: the category and the description are read under the grid.
WIDE = 100

#: What a plugin of the index is here, as a class on its row's ``row`` part.
INSTALLED, UPDATE, AVAILABLE, UNAVAILABLE = "installed", "update", "available", "unavailable"

#: The order *Status* sorts in: what you have first, then what you could install, then what you cannot.
STATUS_ORDER = {UPDATE: 0, INSTALLED: 1, AVAILABLE: 2, UNAVAILABLE: 3}


def newest(entry: Any) -> str:
    """*entry*'s newest release this Navigator, Python and machine can install, or ""."""
    usable = entry.usable()
    return usable[0].version if usable else ""


class CatalogueList(ColumnList):
    """The index's entries (:attr:`items`), with :attr:`have` -- the installed versions by id -- saying which
    are installed."""

    @property
    def SORTS(self) -> tuple[str, ...]:  # noqa: N802 -- ColumnList's name for it: a column's sort, by position
        if self.wide:
            return ("status", "id", "name", "category", "newest", "installed", "description")
        return ("status", "id", "name", "newest", "installed")

    @property
    def wide(self) -> bool:
        """Whether there is room for the *Category* and *Description* columns."""
        return self.inner_width >= WIDE

    @property
    def WIDTHS(self) -> tuple[int | None, ...]:  # noqa: N802 -- ColumnList's name for it
        if self.wide:
            return (STATUS_WIDTH, ID_WIDTH, NAME_WIDTH, CATEGORY_WIDTH, VERSION_WIDTH, INSTALLED_WIDTH, None)
        return (STATUS_WIDTH, ID_WIDTH, None, VERSION_WIDTH, INSTALLED_WIDTH)

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.have: dict[str, str] = {}

    def status(self, entry: Any) -> str:
        """What *entry* is here: :data:`INSTALLED`, :data:`UPDATE` (a newer usable release than the one
        installed), :data:`AVAILABLE` or :data:`UNAVAILABLE` (no release for this Navigator, Python or machine)."""
        from navigator.lib.plugins.index import newer_key

        latest = newest(entry)
        installed = self.have.get(entry.id)
        if installed is not None:
            return UPDATE if latest and newer_key(latest) > newer_key(installed) else INSTALLED
        return AVAILABLE if latest else UNAVAILABLE

    def status_text(self, entry: Any) -> str:
        """:meth:`status` as the *Status* column says it; nothing for one not installed."""
        return {INSTALLED: tr("Installed"), UPDATE: tr("Update"), AVAILABLE: "",
                UNAVAILABLE: tr("Unavailable")}[self.status(entry)]

    def titles(self) -> tuple[str, ...]:
        if self.wide:
            return (tr("Status"), tr("Plugin"), tr("Name"), tr("Category"), tr("Latest"), tr("Installed"),
                    tr("Description"))
        return (tr("Status"), tr("Plugin"), tr("Name"), tr("Latest"), tr("Installed"))

    def cells(self, entry: Any) -> list[tuple[str, bool]]:
        from navigator.lib.plugins.manifest import category_caption

        first = [(self.status_text(entry), False), (entry.id, False), (entry.name, False)]
        versions = [(newest(entry) or "-", True), (self.have.get(entry.id, ""), True)]
        if self.wide:
            return [*first, (category_caption(entry.category), False), *versions,
                    (" ".join(entry.description.split()), False)]
        return [*first, *versions]

    def row_text(self, index: int, item: Any) -> str:
        return f"{item.id} {item.name}"

    def row_tooltip(self, index: int, item: Any) -> str:
        return item.description

    def row_style(self, index: int, item: Any) -> Style:
        return self.part_style("row", classes=(self.status(item),), selected=self.row_selected(index))
