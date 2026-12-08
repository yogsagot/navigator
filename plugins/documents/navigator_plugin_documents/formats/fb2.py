"""FictionBook (``.fb2``, or a ``.fb2.zip`` holding one) as HTML.

The book's title, its annotation, then each ``<body>``: sections nest, and a
section's ``<title>`` is a heading one level deeper than its parent's.
Poems, epigraphs and citations are quotes, their authors in italics; the
pictures (``<binary>``) are left out.  The file's own encoding is honoured
(the XML declaration says it: often ``windows-1251``).
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from navigator_plugin_documents.formats.html_out import Html
from navigator_plugin_documents.zipread import DocumentError, Package, local, xml_of

_INLINE = {"emphasis": "em", "strong": "strong", "strikethrough": "s", "code": "code", "sub": "sub", "sup": "sup"}
_ENCODING = re.compile(rb"""^\s*<\?xml[^>]*\bencoding\s*=\s*["']([\w.:-]+)["']""")


class _Book:
    def __init__(self) -> None:
        self.out = Html()

    def inline(self, element: ET.Element) -> None:
        self.out.text(element.text or "")
        for each in element:
            name = local(each.tag)
            tag = _INLINE.get(name)
            if tag:
                self.out.tag(f"<{tag}>")
                self.inline(each)
                self.out.tag(f"</{tag}>")
            elif name != "image":
                self.inline(each)
            self.out.text(each.tail or "")

    def paragraphs(self, element: ET.Element, tag: str = "p") -> None:
        for each in element:
            name = local(each.tag)
            if name in ("p", "v", "subtitle", "text-author"):
                if name == "subtitle":
                    self.out.tag("<p><strong>")
                elif name == "text-author":
                    self.out.tag("<p><em>")
                else:
                    self.out.tag(f"<{tag}>")
                self.inline(each)
                if name == "subtitle":
                    self.out.tag("</strong></p>")
                elif name == "text-author":
                    self.out.tag("</em></p>")
                else:
                    self.out.tag(f"</{tag}>")
            elif name == "empty-line":
                self.out.tag("<br>")
            elif name in ("poem", "epigraph", "cite"):
                self.out.tag("<blockquote>")
                self.paragraphs(each)
                self.out.tag("</blockquote>")
            elif name == "stanza":
                self.out.tag("<p>")
                first = True
                for line in each:
                    if local(line.tag) == "v":
                        if not first:
                            self.out.tag("<br>")
                        self.inline(line)
                        first = False
                    elif local(line.tag) in ("title", "subtitle"):
                        self.out.tag("<strong>")
                        self.out.text(" ".join(" ".join(p.itertext()) for p in line))
                        self.out.tag("</strong><br>")
                self.out.tag("</p>")
            elif name == "title":
                self.out.tag("<p><strong>")
                self.out.text(" ".join(" ".join(p.itertext()).strip() for p in each))
                self.out.tag("</strong></p>")
            elif name == "table":
                self.table(each)

    def table(self, element: ET.Element) -> None:
        self.out.tag("<table>")
        for row in element:
            if local(row.tag) != "tr":
                continue
            self.out.tag("<tr>")
            for cell in row:
                if local(cell.tag) in ("td", "th"):
                    tag = local(cell.tag)
                    self.out.tag(f"<{tag}>")
                    self.inline(cell)
                    self.out.tag(f"</{tag}>")
            self.out.tag("</tr>")
        self.out.tag("</table>")

    def section(self, element: ET.Element, depth: int) -> None:
        for each in element:
            name = local(each.tag)
            if name == "title":
                level = min(depth, 6)
                text = " ".join(" ".join(p.itertext()).strip() for p in each if local(p.tag) == "p")
                self.out.element(f"h{level}", text or " ".join(each.itertext()).strip())
            elif name == "section":
                self.section(each, depth + 1)
            elif name == "annotation":
                self.out.tag("<blockquote>")
                self.paragraphs(each)
                self.out.tag("</blockquote>")
            else:
                self.paragraphs(_holder(each))


def _holder(element: ET.Element) -> ET.Element:
    holder = ET.Element("holder")
    holder.append(element)
    return holder


def _child(element: ET.Element, *path: str) -> ET.Element | None:
    for name in path:
        found = next((each for each in element if local(each.tag) == name), None)
        if found is None:
            return None
        element = found
    return element


def unzipped(data: bytes) -> bytes:
    """The ``.fb2`` inside a ``.fb2.zip``; *data* itself when it is not zipped."""
    if not data.startswith(b"PK"):
        return data
    package = Package(data)
    for name in sorted(package.names):
        if name.lower().endswith(".fb2"):
            return package.read(name)
    raise DocumentError("the zip file holds no .fb2 book")


def _parsed(data: bytes) -> ET.Element:
    declared = _ENCODING.match(data)
    if declared and declared.group(1).lower() not in (b"utf-8", b"utf8"):
        # Python's parser knows a few encodings itself; re-encode the rest.
        try:
            text = data.decode(declared.group(1).decode("ascii"))
        except (LookupError, UnicodeDecodeError):
            return xml_of(data, "book")
        # The declaration up to its encoding's closing quote, the rest of it kept.
        data = _ENCODING.sub(b'<?xml version="1.0" encoding="utf-8"', text.encode("utf-8"), count=1)
    return xml_of(data, "book")


def to_html(data: bytes) -> str:
    """The FictionBook *data* as HTML."""
    root = _parsed(unzipped(data))
    if local(root.tag) != "FictionBook":
        raise DocumentError("not a FictionBook file")
    book = _Book()
    info = _child(root, "description", "title-info")
    title = _child(info, "book-title") if info is not None else None
    heading = " ".join(title.itertext()).strip() if title is not None else ""
    book.out.tag("<html><head><title>")
    book.out.text(heading)
    book.out.tag("</title></head><body>")
    if info is not None:
        authors = []
        for author in info:
            if local(author.tag) == "author":
                names = [" ".join(part.itertext()).strip() for part in author
                         if local(part.tag) in ("first-name", "middle-name", "last-name", "nickname")]
                authors.append(" ".join(name for name in names if name))
        if any(authors):
            book.out.element("p", ", ".join(name for name in authors if name))
        annotation = _child(info, "annotation")
        if annotation is not None:
            book.out.tag("<blockquote>")
            book.paragraphs(annotation)
            book.out.tag("</blockquote>")
    for body in root:
        if local(body.tag) != "body":
            continue
        book.out.tag("<hr>")
        book.section(body, 1)
    book.out.tag("</body></html>")
    return book.out.done()
