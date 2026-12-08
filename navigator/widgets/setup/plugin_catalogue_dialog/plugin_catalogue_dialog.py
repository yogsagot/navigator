"""The handlers behind ``plugin_catalogue_dialog.nml``: the index's entries, filtered as *Find* is typed."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navkit.reactive import effect

from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

#: The id column's width in a row, and the version's.
ID_WIDTH = 14
VERSION_WIDTH = 10


class PluginCatalogueDialog(Dialog):
    """*index* (``navigator.lib.plugins.index.Index``, fetched by the caller)
    and *have*, the installed plugins' versions by id."""

    def __init__(self, index: Any = None, have: dict[str, str] | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.index = index
        self.have = dict(have or {})
        self.shown: list[Any] = []
        self._words: str | None = None
        self._filter("")
        notes = list(getattr(index, "notes", []))
        self.note.text = escape_caption(notes[0]) if notes else ""

    def mounted(self) -> None:
        super().mounted()
        effect(self, PluginCatalogueDialog._follow)

    def _follow(self) -> None:
        """A word typed in *Find*, or the cursor moved (an effect)."""
        words = self.find.value
        _ = self.entries.cursor
        if words != self._words:
            self._filter(words)
        self._describe()

    def _newest(self, entry: Any) -> str:
        usable = entry.usable()
        return usable[0].version if usable else ""

    def row_text(self, entry: Any) -> str:
        """*entry*'s row: its id, its newest usable version and its name, and the version installed if any."""
        newest = self._newest(entry) or "-"
        mark = ""
        if entry.id in self.have:
            mark = "  " + tr("(installed: {version})").format(version=self.have[entry.id])
        return escape_caption(f"{entry.id[:ID_WIDTH]:<{ID_WIDTH}} {newest[:VERSION_WIDTH]:<{VERSION_WIDTH}} "
                              f"{entry.name}{mark}")

    def _filter(self, words: str) -> None:
        self._words = words
        self.shown = self.index.search(words) if self.index is not None else []
        self.entries.items = [self.row_text(entry) for entry in self.shown] or [tr("No plugins")]
        self.entries.cursor = 0
        self._describe()

    @property
    def current(self) -> Any:
        """The index entry under the cursor, or None when none is listed."""
        cursor = self.entries.cursor
        return self.shown[cursor] if 0 <= cursor < len(self.shown) else None

    def _describe(self) -> None:
        entry = self.current
        self.pick.disabled = entry is None or not self._newest(entry)
        if entry is None:
            self.about.text = ""
            return
        lines = [entry.description] if entry.description else []
        if not self._newest(entry):
            lines.append(tr("No release of it is for this Navigator, Python or machine."))
        else:
            lines.append(" — ".join(part for part in (entry.license, ", ".join(entry.maintainers), entry.homepage)
                                    if part))
        self.about.text = escape_caption("\n".join(lines))

    def accept(self) -> tuple[str, str, str] | None:
        entry = self.current
        if entry is None or not self._newest(entry):
            return None
        return "install", entry.id, self._newest(entry)


__all__ = ["PluginCatalogueDialog"]
