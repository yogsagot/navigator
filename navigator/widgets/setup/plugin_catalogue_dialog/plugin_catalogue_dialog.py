"""The handlers behind ``plugin_catalogue_dialog.nml``: the index's entries in a grid, filtered as *Find* is
typed and sorted by a column's title, and the button saying what it will do to the one under the cursor."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr, tr_n
from navkit.reactive import effect

from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.widgets.setup.plugin_catalogue_dialog.catalogue_list import (
    AVAILABLE, INSTALLED, STATUS_ORDER, UNAVAILABLE, UPDATE, newest)


class PluginCatalogueDialog(Dialog):
    """*index* (``navigator.lib.plugins.index.Index``, fetched by the caller)
    and *have*, the installed plugins' versions by id."""

    def __init__(self, index: Any = None, have: dict[str, str] | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.index = index
        self.have = dict(have or {})
        self.entries.have = self.have
        self.entries.filter_line = self.find.entry
        self.entries.sort = "id"
        self.shown: list[Any] = []
        self._words: str | None = None
        self._category: str | None = None
        from navigator.lib.plugins.manifest import category_caption

        #: *Category*'s choices, caption to id: *All* first, then those the index's plugins name.
        self.categories = {tr("All"): ""}
        self.categories.update((category_caption(each), each)
                               for each in (index.categories() if index is not None else []))
        self.category.choices = list(self.categories)
        self.category.value = tr("All")
        self._filter("")
        notes = list(getattr(index, "notes", []))
        self.note.text = escape_caption(notes[0]) if notes else ""

    def mounted(self) -> None:
        super().mounted()
        effect(self, PluginCatalogueDialog._follow)

    def _follow(self) -> None:
        """A word typed in *Find*, a category chosen, or the cursor moved (an effect)."""
        words = self.find.value
        category = self.categories.get(self.category.value, "")
        _ = self.entries.cursor
        if words != self._words or category != self._category:
            self._filter(words)
        self._describe()

    # -- what is listed -----------------------------------------------------------------------------

    def _key(self, entry: Any) -> Any:
        from navigator.lib.plugins.index import newer_key

        by = self.entries.sort
        if by == "status":
            return STATUS_ORDER[self.entries.status(entry)], entry.id
        if by == "name":
            return entry.name.casefold(), entry.id
        if by == "newest":
            return newer_key(newest(entry) or "0"), entry.id
        if by == "installed":
            return newer_key(self.have.get(entry.id, "0")), entry.id
        if by == "description":
            return entry.description.casefold(), entry.id
        if by == "category":
            from navigator.lib.plugins.manifest import CATEGORIES

            order = list(CATEGORIES)
            return (order.index(entry.category) if entry.category in order else len(order)), entry.id
        return entry.id

    def _filter(self, words: str) -> None:
        self._words = words
        self._category = self.categories.get(self.category.value, "")
        found = self.index.search(words, self._category) if self.index is not None else []
        self.shown = sorted(found, key=self._key, reverse=self.entries.descending)
        self.entries.items = list(self.shown)
        self.entries.cursor = 0
        installed = sum(1 for entry in self.shown if entry.id in self.have)
        updates = sum(1 for entry in self.shown if self.entries.status(entry) == UPDATE)
        parts = [tr_n("{n} plugin", "{n} plugins", len(self.shown))]
        if installed:
            parts.append(tr_n("{n} installed", "{n} installed", installed))
        if updates:
            parts.append(tr_n("{n} update", "{n} updates", updates))
        self.counts.text = escape_caption(", ".join(parts)) if self.shown else tr("No plugins")
        self._describe()

    async def on_sort_chosen(self, event: Any) -> bool:
        """A column's title pressed: sorted by it, pressed again the other way round."""
        selected = self.current
        if self.entries.sort == event.by:
            self.entries.descending = not self.entries.descending
        else:
            self.entries.sort, self.entries.descending = event.by, False
        self._filter(self._words or "")
        if selected is not None and selected in self.shown:
            self.entries.cursor = self.shown.index(selected)
        return True

    @property
    def current(self) -> Any:
        """The index entry under the cursor, or None when none is listed."""
        cursor = self.entries.cursor
        return self.shown[cursor] if 0 <= cursor < len(self.shown) else None

    # -- the one under the cursor -------------------------------------------------------------------

    def _describe(self) -> None:
        entry = self.current
        status = self.entries.status(entry) if entry is not None else None
        self.pick.text = {UPDATE: tr("~U~pdate"), INSTALLED: tr("Installed")}.get(status, tr("~I~nstall"))
        self.pick.disabled = status not in (UPDATE, AVAILABLE)
        if entry is None:
            self.about.text = ""
            return
        from navigator.lib.plugins.manifest import kind_line

        lines = [entry.description] if entry.description else []
        kind = kind_line(entry.category, entry.tags)
        if kind:
            lines.append(kind)
        if status == UNAVAILABLE:
            lines.append(tr("No release of it is for this Navigator, Python or machine."))
        else:
            if status == UPDATE:
                lines.append(tr("Version {installed} is installed; {latest} is newer.").format(
                    installed=self.have[entry.id], latest=newest(entry)))
            elif status == INSTALLED:
                lines.append(tr("Version {installed} is installed, the latest.").format(installed=self.have[entry.id]))
            lines.append(" — ".join(part for part in (entry.license, ", ".join(entry.maintainers), entry.homepage)
                                    if part))
        self.about.text = escape_caption("\n".join(lines))

    def accept(self) -> tuple[str, str, str] | None:
        entry = self.current
        if entry is None or self.entries.status(entry) not in (UPDATE, AVAILABLE):
            return None
        return "install", entry.id, newest(entry)


__all__ = ["PluginCatalogueDialog"]
