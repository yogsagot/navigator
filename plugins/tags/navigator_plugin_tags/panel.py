"""The tags in a panel: read with the directory (the annotator, on the
reading thread), shown as a mark after the name, a *Tags* column, and an
order *by tags*."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navigator_plugin_tags import xdgtags

#: The key the annotator keeps an entry's tags under in ``entry.extra``.
KEY = "plugin_tags"


def annotate(location: Any, entries: list[Any]) -> None:
    """Each entry's tags into ``entry.extra``: on the disk only (an archive,
    a server or a find listing of them has no ``user.xdg.tags`` to read)."""
    if location is not None and not location.is_local:
        return
    base = Path(location.local) if location is not None else None
    for entry in entries:
        if entry.name == "..":
            continue
        directory = getattr(entry, "directory", None) or base
        if not isinstance(directory, (str, Path)):
            continue
        try:
            tags = xdgtags.read(Path(directory) / entry.name)
        except OSError:
            tags = []
        if tags:
            entry.extra = entry.extra or {}
            entry.extra[KEY] = tags
        elif entry.extra and KEY in entry.extra:
            del entry.extra[KEY]


def tags_of(entry: Any) -> list[str]:
    extra = getattr(entry, "extra", None)
    return list(extra.get(KEY, ())) if extra else []


def column_text(entry: Any) -> str:
    return ", ".join(tags_of(entry))


def sort_key(entry: Any) -> Any:
    """Tagged first, by their tags; untagged last (None)."""
    tags = tags_of(entry)
    return tuple(tag.casefold() for tag in tags) if tags else None


def mark(panel: Any, entry: Any) -> tuple[str, str] | None:
    """A ``•`` after a tagged name."""
    return ("•", "plugin_tags_mark") if tags_of(entry) else None
