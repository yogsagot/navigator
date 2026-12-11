"""What the entry box means: an :class:`~navigator_plugin_api.bru.Entry`."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_api.bru import Entry


class EntryDialog(Dialog):
    """One ``name: value`` line: its name, its value, whether it is sent."""

    def __init__(self, entry: Entry | None = None, *, title: str = "", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        entry = entry or Entry("", "")
        self.entry_name.value = entry.key
        self.entry_value.value = entry.value
        self.enabled_box.value = 1 if entry.enabled else 0
        if title:
            self.title = title

    def valid(self) -> bool:
        if self.entry_name.value.strip():
            return True
        if self.application is not None:
            box = Dialog(title=tr("Error"), prompt=tr("The name is empty"), buttons="ok")
            self.spawn(box.execute(self.application))
        return False

    def accept(self) -> Entry:
        return Entry(self.entry_name.value.strip(), self.entry_value.value, bool(self.enabled_box.value & 1))
