"""EPUB: the book's chapters in reading order, as one HTML page.

``META-INF/container.xml`` names the package document (the OPF), whose
manifest says where each item is and whose spine says their order.  Each
chapter is XHTML; what is between its ``<body>`` tags is passed to the HTML
renderer as it is -- read as text, not parsed as XML, because books often use
HTML's entities (``&nbsp;``) that XML does not know, and the renderer forgives
what XML would not.  Pictures are their ``[alt]`` text.
"""

from __future__ import annotations

import re
from html import escape

from navigator_plugin_documents.zipread import DocumentError, Package, attribute, joined, local

_BODY = re.compile(rb"<body\b[^>]*>(.*?)(?:</body\s*>|\Z)", re.IGNORECASE | re.DOTALL)
_ENCODING = re.compile(rb"""^\s*<\?xml[^>]*\bencoding\s*=\s*["']([\w.:-]+)["']""")
_HTML_TYPES = ("application/xhtml+xml", "text/html", "application/x-dtbook+xml")


def package_path(book: Package) -> str:
    """The member that is the book's package document."""
    container = book.xml("META-INF/container.xml")
    for element in container.iter():
        if local(element.tag) == "rootfile":
            path = attribute(element, "full-path")
            if path:
                return path
    raise DocumentError("META-INF/container.xml names no package document")


def chapters(book: Package, opf_path: str) -> tuple[str, list[str]]:
    """The book's title and its chapters' member names, in reading order."""
    opf = book.xml(opf_path)
    title = ""
    items: dict[str, tuple[str, str]] = {}
    order: list[str] = []
    for element in opf.iter():
        name = local(element.tag)
        if name == "title" and not title:
            title = "".join(element.itertext()).strip()
        elif name == "item":
            items[attribute(element, "id")] = (attribute(element, "href"), attribute(element, "media-type"))
        elif name == "itemref" and attribute(element, "linear", "yes") != "no":
            order.append(attribute(element, "idref"))
    found = []
    for idref in order:
        href, kind = items.get(idref, ("", ""))
        if href and (kind in _HTML_TYPES or not kind):
            found.append(joined(opf_path, href))
    return title, found


def body_of(data: bytes) -> str:
    """What is inside a chapter's ``<body>``, decoded; the whole when it has none."""
    declared = _ENCODING.match(data)
    codec = declared.group(1).decode("ascii") if declared else "utf-8"
    found = _BODY.search(data)
    inner = found.group(1) if found else data
    try:
        return inner.decode(codec, errors="replace")
    except LookupError:
        return inner.decode("utf-8", errors="replace")


def to_html(data: bytes) -> str:
    """The EPUB *data* as one HTML page."""
    book = Package(data)
    title, parts = chapters(book, package_path(book))
    if not parts:
        raise DocumentError("the book has no chapters")
    out = [f"<html><head><title>{escape(title)}</title></head><body>" if title else "<html><body>"]
    for name in parts:
        if name not in book:
            continue
        out.append("<div>" + body_of(book.read(name)) + "</div>")
    out.append("</body></html>")
    return "".join(out)
