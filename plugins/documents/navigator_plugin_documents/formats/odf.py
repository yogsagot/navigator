"""OpenDocument: a text document, a spreadsheet or a presentation
(``content.xml`` of an ``.odt``, ``.ods`` or ``.odp``) as HTML.

* Text: headings at their outline level, paragraphs, lists, tables, links
  and notes (their text at the end, a ``[n]`` where they were).
* Spreadsheet: each sheet a heading and a table of what its cells show,
  empty rows and columns at the ends left out, at most :data:`MAX_ROWS` rows
  and :data:`MAX_COLUMNS` columns a sheet.
* Presentation: each slide a heading (its name, else *Slide n*) and its text.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET

from navigator_plugin_documents.formats.html_out import Html
from navigator_plugin_documents.zipread import Package, attribute, local

#: The rows and columns of one sheet shown at most.
MAX_ROWS = 2000
MAX_COLUMNS = 256

#: Elements never shown.
_SKIPPED = frozenset({"annotation", "annotation-end", "bookmark", "bookmark-start", "bookmark-end", "soft-page-break",
                      "sequence-decls", "variable-decls", "user-field-decls", "tracked-changes", "notes",
                      "forms", "image", "object", "table-columns", "table-column", "table-header-columns"})


class _Content:
    """One ``content.xml`` walked into :class:`Html`."""

    def __init__(self, labels: dict[str, str]) -> None:
        self.out = Html()
        self.notes: list[tuple[str, ET.Element]] = []
        self.labels = labels

    # -- text ---------------------------------------------------------------------------------

    def blocks(self, parent: ET.Element) -> None:
        for element in parent:
            name = local(element.tag)
            if name in _SKIPPED:
                continue
            if name == "h":
                level = min(max(int(attribute(element, "outline-level", "1") or 1), 1), 6)
                self.out.tag(f"<h{level}>")
                self.inline(element)
                self.out.tag(f"</h{level}>")
            elif name == "p":
                self.out.tag("<p>")
                self.inline(element)
                self.out.tag("</p>")
            elif name == "list":
                self.out.tag("<ul>")
                for item in element:
                    if local(item.tag) in ("list-item", "list-header"):
                        self.out.tag("<li>")
                        self.blocks(item)
                        self.out.tag("</li>")
                self.out.tag("</ul>")
            elif name == "table":
                self.table(element, sheet=False)
            elif name == "page":
                self.slide(element)
            else:
                # Sections, frames, text boxes, indexes: their text where they are.
                self.blocks(element)

    def inline(self, parent: ET.Element) -> None:
        self.out.text(parent.text or "")
        for element in parent:
            name = local(element.tag)
            if name == "s":
                self.out.text(" " * max(int(attribute(element, "c", "1") or 1), 1))
            elif name == "tab":
                self.out.text("\t")
            elif name == "line-break":
                self.out.tag("<br>")
            elif name == "a":
                target = attribute(element, "href")
                self.out.tag(f'<a href="{_quoted(target)}">' if target.startswith(("http:", "https:", "mailto:"))
                             else "<span>")
                self.inline(element)
                self.out.tag("</a>" if target.startswith(("http:", "https:", "mailto:")) else "</span>")
            elif name == "note":
                citation = next((each for each in element if local(each.tag) == "note-citation"), None)
                body = next((each for each in element if local(each.tag) == "note-body"), None)
                mark = "".join(citation.itertext()) if citation is not None else str(len(self.notes) + 1)
                self.out.text(f"[{mark}]")
                if body is not None:
                    self.notes.append((mark, body))
            elif name not in _SKIPPED:
                self.inline(element)
            self.out.text(element.tail or "")

    # -- tables and sheets -------------------------------------------------------------------

    def table(self, element: ET.Element, *, sheet: bool) -> None:
        rows = _rows(element) if sheet else None
        if sheet:
            assert rows is not None
            name = attribute(element, "name")
            if name:
                self.out.element("h2", name)
            if not rows:
                self.out.element("p", self.labels["empty"])
                return
            self.out.tag("<table>")
            for row in rows[:MAX_ROWS]:
                self.out.tag("<tr>")
                for text in row:
                    self.out.element("td", text)
                self.out.tag("</tr>")
            self.out.tag("</table>")
            if len(rows) > MAX_ROWS:
                self.out.element("p", self.labels["more"].format(count=len(rows) - MAX_ROWS))
            return
        self.out.tag("<table>")
        for row in _each_row(element):
            self.out.tag("<tr>")
            for cell in row:
                if local(cell.tag) != "table-cell":
                    continue
                self.out.tag("<td>")
                first = True
                for block in cell:
                    if local(block.tag) in ("p", "h"):
                        if not first:
                            self.out.tag("<br>")
                        self.inline(block)
                        first = False
                    elif local(block.tag) in ("list", "table"):
                        self.blocks(_wrapped(block))
                self.out.tag("</td>")
            self.out.tag("</tr>")
        self.out.tag("</table>")

    # -- slides -------------------------------------------------------------------------------

    def slide(self, page: ET.Element) -> None:
        self.slides = getattr(self, "slides", 0) + 1
        name = attribute(page, "name")
        default = f"page{self.slides}"
        self.out.element("h2", name if name and name.lower() != default else self.labels["slide"].format(n=self.slides))
        self.blocks(page)

    def endnotes(self) -> None:
        if not self.notes:
            return
        self.out.tag("<hr>")
        self.out.element("h2", self.labels["notes"])
        for mark, body in self.notes:
            self.out.tag("<p>")
            self.out.text(f"[{mark}] ")
            for block in body:
                self.inline(block)
                self.out.text(" ")
            self.out.tag("</p>")


def _wrapped(element: ET.Element) -> ET.Element:
    holder = ET.Element("holder")
    holder.append(element)
    return holder


def _each_row(table: ET.Element):
    for element in table:
        name = local(element.tag)
        if name == "table-row":
            yield element
        elif name in ("table-rows", "table-header-rows", "table-row-group"):
            yield from _each_row(element)


def _cell_text(cell: ET.Element) -> str:
    lines = []
    for block in cell:
        if local(block.tag) in ("p", "h"):
            lines.append(_plain(block))
    return " ".join(line for line in lines if line)


def _plain(element: ET.Element) -> str:
    parts = [element.text or ""]
    for each in element:
        name = local(each.tag)
        if name == "s":
            parts.append(" " * max(int(attribute(each, "c", "1") or 1), 1))
        elif name == "tab":
            parts.append("\t")
        elif name not in ("annotation", "note"):
            parts.append(_plain(each))
        parts.append(each.tail or "")
    return "".join(parts)


def _rows(table: ET.Element) -> list[list[str]]:
    """A sheet's cells as text, repeated rows and cells expanded, empty ones at
    the ends dropped, and no more than the limits (plus one row, to know there
    were more)."""
    rows: list[list[str]] = []
    pending_blank = 0
    for row in _each_row(table):
        cells: list[str] = []
        for cell in row:
            if local(cell.tag) not in ("table-cell", "covered-table-cell"):
                continue
            repeat = max(int(attribute(cell, "number-columns-repeated", "1") or 1), 1)
            text = _cell_text(cell)
            room = MAX_COLUMNS - len(cells)
            if room <= 0:
                break
            cells.extend([text] * min(repeat, room))
        while cells and not cells[-1]:
            cells.pop()
        repeat = max(int(attribute(row, "number-rows-repeated", "1") or 1), 1)
        if not cells:
            # Blank rows count only when something follows them.
            pending_blank += repeat
            continue
        room = MAX_ROWS + 1 - len(rows)
        rows.extend([[]] * min(pending_blank, max(room, 0)))
        pending_blank = 0
        room = MAX_ROWS + 1 - len(rows)
        if room <= 0:
            break
        rows.extend([list(cells) for _ in range(min(repeat, room))])
        if len(rows) > MAX_ROWS:
            break
    width = max((len(row) for row in rows), default=0)
    return [row + [""] * (width - len(row)) for row in rows]


def _quoted(text: str) -> str:
    from html import escape

    return escape(text, quote=True)


def to_html(data: bytes, *, labels: dict[str, str] | None = None) -> str:
    """The OpenDocument *data* as HTML.  *labels* are the captions it adds:
    ``notes``, ``slide`` (``{n}``), ``more`` (``{count}``) and ``empty``."""
    labels = {"notes": "Notes", "slide": "Slide {n}", "more": "... {count} more rows", "empty": "(empty)",
              **(labels or {})}
    package = Package(data)
    root = package.xml("content.xml")
    content = _Content(labels)
    content.out.tag("<html><body>")
    body = next((each for each in root if local(each.tag) == "body"), None)
    for part in body if body is not None else ():
        if local(part.tag) == "spreadsheet":
            for sheet in part:
                if local(sheet.tag) == "table":
                    content.table(sheet, sheet=True)
        else:
            content.blocks(part)
    content.endnotes()
    content.out.tag("</body></html>")
    return content.out.done()
