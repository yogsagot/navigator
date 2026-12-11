"""What the entry page does: ``name: value`` lines listed, added, changed, deleted and switched.

:attr:`EntryPane.entries` is the page's lines, replaced -- never mutated -- on
every change, each change told to the window as :class:`EntriesChanged`.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

from navkit.events import Event, KeyEvent
from navkit.i18n import tr

from navml.widgets.dialog.tab_page import TabPage

from navigator_plugin_api.bru import Entry


@dataclass(frozen=True)
class EntriesChanged(Event):
    """An entry page's lines changed: *pane* is the page."""

    pane: Any = None


class EntryPane(TabPage):
    """A request's ``name: value`` lines on a page (see the markup)."""

    emits = (EntriesChanged,)

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._entries: list[Entry] = []
        #: What *Add* seeds a new line's name with, and what the box is titled.
        self.noun = ""
        #: The names whose values are secret -- shown masked, the box asking
        #: -- or None for a page whose lines cannot be (all but an environment's).
        self.secrets: set[str] | None = None

    @property
    def entries(self) -> list[Entry]:
        """The lines, in order."""
        return list(self._entries)

    @entries.setter
    def entries(self, entries: list[Entry]) -> None:
        self._entries = [replace(entry) for entry in entries]
        self._show()

    def _show(self) -> None:
        cursor = self.lines.cursor
        secret = self.secrets or set()
        self.lines.items = [f"{'' if entry.enabled else '~ '}{entry.key}: "
                            f"{'•' * min(8, len(entry.value)) if entry.key in secret else entry.value}"
                            for entry in self._entries]
        self.lines.cursor = min(cursor, max(0, len(self._entries) - 1))

    def _changed(self, entries: list[Entry], cursor: int | None = None) -> None:
        self._entries = entries
        self._show()
        if cursor is not None:
            self.lines.cursor = cursor
        self.spawn(self.emit(EntriesChanged(pane=self)))

    @property
    def current(self) -> int | None:
        """The index of the line under the cursor, or None."""
        return self.lines.cursor if self._entries else None

    async def add_entry(self) -> None:
        """*Add*: a new line, asked for in a box, after the cursor's."""
        from navigator_plugin_api.entry_dialog import EntryDialog

        app = self.application
        if app is None:
            return
        box = EntryDialog(title=tr("Add"), secret=False if self.secrets is not None else None)
        made = await box.execute(app)
        if made is None:
            return
        self._mark_secret(made.key, box)
        at = (self.current + 1) if self.current is not None else len(self._entries)
        self._changed([*self._entries[:at], made, *self._entries[at:]], at)
        self.lines.focus()

    async def edit_entry(self) -> None:
        """*Edit*: the line under the cursor, in a box."""
        from navigator_plugin_api.entry_dialog import EntryDialog

        app, index = self.application, self.current
        if app is None or index is None:
            return
        old = self._entries[index]
        box = EntryDialog(old, title=tr("Edit"),
                          secret=(old.key in self.secrets) if self.secrets is not None else None)
        changed = await box.execute(app)
        if changed is None:
            return
        if self.secrets is not None:
            self.secrets.discard(old.key)
        self._mark_secret(changed.key, box)
        entries = self.entries
        entries[index] = changed
        self._changed(entries, index)
        self.lines.focus()

    def _mark_secret(self, key: str, box: Any) -> None:
        if self.secrets is None:
            return
        if box.is_secret:
            self.secrets.add(key)
        else:
            self.secrets.discard(key)

    def delete_entry(self) -> None:
        """*Delete*: the line under the cursor."""
        index = self.current
        if index is None:
            return
        self._changed([entry for n, entry in enumerate(self._entries) if n != index], max(0, index - 1))

    def toggle_entry(self) -> None:
        """*Toggle*: the line under the cursor sent, or kept but not sent."""
        index = self.current
        if index is None:
            return
        entries = self.entries
        entries[index] = replace(entries[index], enabled=not entries[index].enabled)
        self._changed(entries, index)

    async def on_key(self, event: KeyEvent) -> bool:
        if not self.lines.focused:
            return False
        if event.matches("enter"):
            self.spawn(self.edit_entry())
            return True
        if event.matches("insert"):
            self.spawn(self.add_entry())
            return True
        if event.matches("delete"):
            self.delete_entry()
            return True
        if event.matches("space"):
            self.toggle_entry()
            return True
        return False
