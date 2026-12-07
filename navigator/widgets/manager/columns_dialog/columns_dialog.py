"""What *Columns Setup* answers: the columns ticked, *Brief*, or *Full*."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.appearance import panel_extras

#: The boxes' columns, in their order (``Panel.DETAIL_ORDER``).
COLUMNS = ("size", "attributes", "links", "owner", "date")
#: An archive's boxes: DN's ``dlgArcParms``, its original and packed sizes
#: and ratio, then the rest.
ARCHIVE_COLUMNS = ("size", "packed", "ratio", "attributes", "owner", "date")
#: What *Full* shows, each panel showing those of them its listing has:
#: every column but *Links*.  DN's ``GetFullFlags`` was size, date and time
#: (and packed and ratio in an archive); attributes and the owner stay as the
#: POSIX facts a full listing gives, and the link count, ``ls -l``'s least
#: read figure, is left for its box -- a departure only in what it adds.
ALL_COLUMNS = (frozenset(COLUMNS) | frozenset(ARCHIVE_COLUMNS)) - {"links"}


def full_columns() -> frozenset[str]:
    """What *Full* shows: :data:`ALL_COLUMNS`, and every plugin's column -- one
    hidden by default ticked by name, the others by not being unticked."""
    return ALL_COLUMNS | {column.key for column in panel_extras.COLUMNS.values() if not column.default}


class ColumnsDialog(Dialog):
    """``CM_SetShowParms``'s dialog for one panel: ``("columns", set)``,
    ``("brief",)`` or ``("full",)``."""

    def __init__(self, columns: frozenset[str] = frozenset(COLUMNS), listing: bool = False,
                 archive: bool = False, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        # In an archive the boxes are ``dlgArcParms``'.  A *Find:* listing's
        # are a directory's: DN's last box, the path, is a footer line here.
        if archive and not listing:
            self.keys_shown = ARCHIVE_COLUMNS
            self.show.items = [tr("~O~riginal size"), tr("Pa~c~ked size"), tr("~R~atio"), tr("~A~ttributes"),
                               tr("O~w~ner"), tr("~D~ate")]
            self.show.height = len(ARCHIVE_COLUMNS)
        else:
            self.keys_shown = COLUMNS
        # The plugins' columns, after Navigator's, in their own words: a box
        # each, ticked as the panel shows it (``panel_extras.column_shown``).
        self._plugin_columns = list(panel_extras.COLUMNS.values())
        own = len(self.keys_shown)
        if self._plugin_columns:
            captions = list(self.show.items)
            self.keys_shown = (*self.keys_shown, *(column.key for column in self._plugin_columns))
            self.show.items = [*captions, *(column.caption or column.heading for column in self._plugin_columns)]
            self.show.height = len(self.keys_shown)
            self.modal_height = self.modal_height + len(self._plugin_columns)
        ticked = [key in columns for key in self.keys_shown[:own]]
        ticked += [panel_extras.column_shown(column, columns) for column in self._plugin_columns]
        self.show.value = sum(1 << index for index, on in enumerate(ticked) if on)
        plugins = {column.key for column in self._plugin_columns} | {f"-{column.key}" for column in self._plugin_columns}
        self._kept = frozenset(columns) - set(self.keys_shown) - plugins
        self._own = own

    def accept(self) -> tuple[str, frozenset[str]]:
        ticked = {key for index, key in enumerate(self.keys_shown[:self._own]) if self.show.value & (1 << index)}
        for offset, column in enumerate(self._plugin_columns):
            ticked |= panel_extras.column_choice(column, bool(self.show.value & (1 << (self._own + offset))))
        return "columns", frozenset(ticked) | self._kept
