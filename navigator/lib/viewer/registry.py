"""What plugins add to F3: a viewer of their own for some files, and formats
Markup view renders (``navigator-plugins`` skill).

Navigator's own are not here: ``Manager.view`` knows the sheet, the database
windows and the text viewer, and ``MarkupView.format_by_name`` the five
formats ``[viewer]``'s masks name.  A plugin's are asked **first** for a viewer
(it can step aside by answering False) and **after** the built-in formats for a
Markup view, so a setting that routes ``*.md`` to Markdown still does.
"""

from __future__ import annotations

import fnmatch
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any


def _matches(name: str, masks: str) -> bool:
    name = name.lower()
    return any(fnmatch.fnmatchcase(name, mask.strip().lower()) for mask in masks.split(";") if mask.strip())


# -- a viewer window of a plugin's ---------------------------------------------------------------


@dataclass(frozen=True)
class ViewerKind:
    """F3 on a file whose name matches *masks* goes to ``open(manager, place)``:
    an ``async def`` given the file manager window and the file's
    :class:`~navigator.lib.drives.Location` (on any drive), that opens whatever
    it likes -- a window on ``manager.desktop`` -- and answers whether it did.
    False lets the next viewer, or Navigator's own, have the file.  Not asked for
    Alt+F3's *plain* viewer, nor when a mode (*As hex*...) was asked for."""

    masks: str
    open: Callable[[Any, Any], Awaitable[bool]]
    owner: str = ""


VIEWERS: list[ViewerKind] = []


def register_viewer(masks: str, open: Callable[[Any, Any], Awaitable[bool]], *, owner: str = "") -> ViewerKind:
    """:class:`ViewerKind` added.  *open* is held to ``async def``.  Taken
    back by :func:`unregister_viewer`."""
    import asyncio

    if not asyncio.iscoroutinefunction(open):
        raise TypeError("a viewer's open function must be `async def`")
    kind = ViewerKind(masks, open, owner)
    VIEWERS.append(kind)
    return kind


def unregister_viewer(kind: ViewerKind) -> None:
    """Take back *kind*, given by :func:`register_viewer`."""
    if kind in VIEWERS:
        VIEWERS.remove(kind)


def viewers_for(name: str) -> list[ViewerKind]:
    """The plugin viewers whose masks match *name*, in the order registered."""
    return [kind for kind in VIEWERS if _matches(name, kind.masks)]


# -- a format Markup view renders ----------------------------------------------------------------


@dataclass(frozen=True)
class MarkupFormat:
    """A format F3's Markup view lays out: files whose name matches *masks*,
    when none of Navigator's five does, rendered by ``render(data, width, *,
    codec, unicode)`` -- on a thread, as :func:`navigator.lib.viewer.markdown.render`
    is -- into a ``Layout``.  *label* names it in the mark (``{Org}``) and *short*
    in the Options menu.  *limit* is the largest file it renders, in bytes; 0
    is the text formats' ``RENDER_LIMIT`` (a zipped document holding pictures
    is bigger than a page of text, and only its text is read)."""

    name: str
    masks: str
    render: Callable[..., Any]
    label: str
    short: str = ""
    owner: str = ""
    limit: int = 0


MARKUP_FORMATS: dict[str, MarkupFormat] = {}

#: What Navigator's own formats are called, which a plugin's may not be.
BUILT_IN_FORMATS = ("image", "pdf", "html", "rst", "markdown")


def register_markup_format(name: str, masks: str, render: Callable[..., Any], *, label: str, short: str = "",
                           owner: str = "", limit: int = 0) -> MarkupFormat:
    """:class:`MarkupFormat` added; ``ValueError`` for a name in use or a
    negative *limit*.  Taken back by :func:`unregister_markup_format`."""
    if name in MARKUP_FORMATS or name in BUILT_IN_FORMATS or not name:
        raise ValueError(f"there is a markup format called {name!r} already")
    if limit < 0:
        raise ValueError(f"a markup format's limit cannot be negative: {limit}")
    MARKUP_FORMATS[name] = MarkupFormat(name, masks, render, label, short, owner, limit)
    return MARKUP_FORMATS[name]


def unregister_markup_format(name: str) -> None:
    """Take back the markup format *name*, given by :func:`register_markup_format`."""
    MARKUP_FORMATS.pop(name, None)


def markup_format_for(name: str) -> str:
    """The plugin format *name* (a file's name) is rendered in, or ""."""
    for each in MARKUP_FORMATS.values():
        if _matches(name, each.masks):
            return each.name
    return ""
