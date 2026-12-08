"""What the tags box means: the fields the user changed, by mutagen's names."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr_n
from navml.widgets.dialog.dialog import Dialog

#: Each tag and the control that edits it (``title`` is a widget's, so its field is ``title_field``).
CONTROLS = {"title": "title_field", "artist": "artist", "album": "album", "albumartist": "albumartist",
            "date": "date", "tracknumber": "tracknumber", "discnumber": "discnumber", "genre": "genre"}


class TagsDialog(Dialog):
    """*shared*: each tag the songs all have the same (absent where they differ); *count* songs."""

    def __init__(self, shared: dict[str, str] | None = None, count: int = 1, subject: str = "", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.shared = dict(shared or {})
        for key, control in CONTROLS.items():
            getattr(self, control).value = self.shared.get(key, "")
        self.subject.text = subject if count == 1 else tr_n(
            "{n} song: an empty field is one they differ in", "{n} songs: an empty field is one they differ in", count)

    def accept(self) -> dict[str, str]:
        """The tags changed: a field typed into, or one emptied that they all had."""
        changes = {}
        for key, control in CONTROLS.items():
            value = getattr(self, control).value.strip()
            if value != self.shared.get(key, ""):
                changes[key] = value
        return changes
