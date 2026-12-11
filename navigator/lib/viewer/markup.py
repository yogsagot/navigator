"""F3's *Markup view* as a library: which format a file is rendered in, and rendering it.

What the viewer (``FileViewer``'s ``MarkupView``), the editor's split preview
and a plugin all go by, so that a text rendered anywhere is rendered as F3
renders it:

- :func:`format_for` -- the format a name is rendered in: ``image``,
  ``html``, ``ansi`` or ``markdown`` by ``[viewer]``'s masks and switches,
  else a plugin's (``navigator.lib.viewer.registry``), else "";
- :func:`render` -- bytes laid out *width* columns wide in a format, into a
  :class:`~navigator.lib.viewer.layout.Layout` (on a thread: it reads and
  parses the whole text); :func:`limit_for` is the most it renders;
- :func:`label_for` -- what the format is called;
- :func:`laid_row` -- a layout's row as it is painted.

A ``Layout`` is painted by ``navigator.widgets.viewer.layout_view.LayoutView``.
"""

from __future__ import annotations

import fnmatch
from pathlib import Path
from typing import Any, Callable

from navkit.bidi import order_cells
from navkit.i18n import tr

from navigator.lib.viewer import markdown, registry
from navigator.lib.viewer.layout import RENDER_LIMIT, Layout

#: The formats Navigator itself renders text in (``image`` is a picture, not a layout).
TEXT_FORMATS = ("markdown", "html", "ansi")

#: Each of Navigator's text formats' renderer; HTML's and ANSI art's are
#: imported on first use: ``html.parser`` is a few milliseconds of every
#: start, the quick view being in the file manager's markup whether or not it
#: is ever shown.
RENDERERS: dict[str, Callable[..., Layout] | None] = {"markdown": markdown.render, "html": None, "ansi": None}


def format_for(path: Path | str | None) -> str:
    """The format *path* is rendered in when it opens -- ``image``, ``html``,
    ``ansi`` or ``markdown``, or a plugin's (the documents plugin's
    reStructuredText and PDF) -- or "" for none: its name one of
    ``[viewer]``'s ``image_masks``, ``html_masks``, ``ansi_masks`` or
    ``markdown_masks``, that format's switch on, else a plugin format's masks."""
    from navigator.settings import SETTINGS

    if path is None:
        return ""
    settings = SETTINGS.viewer
    name = Path(path).name.lower()
    for format, on, masks in (("image", settings.render_images, settings.image_masks),
                              ("html", settings.render_html, settings.html_masks),
                              ("ansi", settings.render_ansi, settings.ansi_masks),
                              ("markdown", settings.render_markdown, settings.markdown_masks)):
        if on and any(fnmatch.fnmatchcase(name, mask.strip().lower())
                      for mask in masks.split(";") if mask.strip()):
            return format
    # A plugin's, when none of ours takes it.
    return registry.markup_format_for(name) if registry.MARKUP_FORMATS else ""


def is_text_format(format: str) -> bool:
    """Whether *format* lays a text out (:func:`render`) -- one of
    :data:`TEXT_FORMATS` or a plugin's -- rather than showing a picture."""
    return format in TEXT_FORMATS or format in registry.MARKUP_FORMATS


def renderer(format: str) -> Callable[..., Layout]:
    """*format*'s renderer: ``render(data, width, *, codec, unicode) -> Layout``.
    ``KeyError`` for a format nobody renders."""
    if format not in RENDERERS:
        return registry.MARKUP_FORMATS[format].render
    found = RENDERERS[format]
    if found is None:
        if format == "ansi":
            from navigator.lib.viewer import ansi

            found = RENDERERS[format] = ansi.render
        else:
            from navigator.lib.viewer import html

            found = RENDERERS[format] = html.render
    return found


def render(format: str, data: bytes, width: int, *, codec: str = "utf-8", unicode: bool = True) -> Layout:
    """*data*, in *codec*, laid out *width* columns wide as *format* lays it
    out -- with Unicode's box and bullet characters, or ASCII's without
    *unicode*.  Reads and parses the whole text: call it on a thread."""
    return renderer(format)(data, max(1, width), codec=codec, unicode=unicode)


def limit_for(format: str) -> int:
    """The largest text *format* renders, in bytes: a plugin format's own
    ``limit`` when it set one, else ``RENDER_LIMIT``."""
    added = registry.MARKUP_FORMATS.get(format)
    return added.limit if added is not None and added.limit else RENDER_LIMIT


def label_for(format: str) -> str:
    """What the format is called: *Image*, *HTML*, *ANSI art*, *Markdown*, or a plugin format's label."""
    if format == "image":
        return tr("Image")
    if format == "html":
        return tr("HTML")
    if format == "ansi":
        return tr("ANSI art")
    added = registry.MARKUP_FORMATS.get(format)
    return added.label if added is not None else tr("Markdown")


def laid_row(row: Any, width: int) -> tuple[list[Any], list[int | None]]:
    """A rendered *row*'s cells as painted, and the cell each came from (None
    for padding): Hebrew and Arabic in reading order, and a right-to-left
    paragraph's row -- after its gutter or bullet -- set against the right
    edge of *width*."""
    cells = row.cells
    if not row.rtl:
        order = order_cells([cell[0] for cell in cells])
        if order is None:
            return cells, list(range(len(cells)))
        return [(shown, *cells[column][1:]) for column, shown in order], [column for column, _ in order]
    lead, body = cells[: row.lead], cells[row.lead:]
    order = order_cells([cell[0] for cell in body], True, detect=False)
    picked = list(range(len(body))) if order is None else [column for column, _ in order]
    laid = body if order is None else [(shown, *body[column][1:]) for column, shown in order]
    pad = max(0, width - len(lead) - len(laid))
    blank = (" ", body[0][1] if body else (), None)
    return ([*lead, *[blank] * pad, *laid],
            [*range(len(lead)), *[None] * pad, *(row.lead + column for column in picked)])


__all__ = ["RENDERERS", "TEXT_FORMATS", "format_for", "is_text_format", "label_for", "laid_row", "limit_for",
           "render", "renderer"]
