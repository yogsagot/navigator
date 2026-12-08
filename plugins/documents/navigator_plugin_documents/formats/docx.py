"""Word's DOCX (Office Open XML): the text of ``word/document.xml`` as HTML.

Headings come from the paragraph styles Word gives them (*Title*,
*Heading 1*...), list items from their numbering (bulleted or numbered, as
``word/numbering.xml`` says), tables as tables, bold, italic and struck-out
runs as such, hyperlinks with their targets from the relationships, and the
footnotes and endnotes at the end.  What Word lays out -- fonts, columns,
pictures -- is not shown.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from navigator_plugin_documents.formats.html_out import Html
from navigator_plugin_documents.zipread import Package, attribute, local

_HEADING = re.compile(r"heading\s*([1-9])$", re.IGNORECASE)

#: Elements whose children are walked as if they were not there.
_TRANSPARENT = frozenset({"sdt", "sdtContent", "smartTag", "customXml", "ins", "fldSimple", "moveTo", "bdo", "dir"})
#: Elements never shown.
_SKIPPED = frozenset({"del", "moveFrom", "sectPr", "pPr", "rPr", "tblPr", "tblGrid", "trPr", "tcPr", "bookmarkStart",
                      "bookmarkEnd", "proofErr", "commentRangeStart", "commentRangeEnd", "drawing", "pict", "object"})


def _on(element: ET.Element | None) -> bool:
    """A toggle property (``<w:b/>``, ``<w:i w:val="0"/>``) set?"""
    return element is not None and attribute(element, "val", "true").lower() not in ("0", "false", "off", "none")


def _child(element: ET.Element, name: str) -> ET.Element | None:
    for each in element:
        if local(each.tag) == name:
            return each
    return None


class _Document:
    """One DOCX walked into :class:`Html`."""

    def __init__(self, package: Package) -> None:
        self.package = package
        self.links = self._relationships()
        self.ordered = self._numbering()
        self.notes: list[tuple[str, str]] = []
        self.out = Html()
        #: The lists open: each its level and whether it is numbered.
        self.lists: list[tuple[int, bool]] = []

    def _relationships(self) -> dict[str, str]:
        name = "word/_rels/document.xml.rels"
        if name not in self.package:
            return {}
        return {attribute(each, "Id"): attribute(each, "Target") for each in self.package.xml(name).iter()
                if local(each.tag) == "Relationship" and attribute(each, "TargetMode") == "External"}

    def _numbering(self) -> dict[tuple[str, int], bool]:
        """Whether each list (``numId``) is numbered at each level."""
        if "word/numbering.xml" not in self.package:
            return {}
        root = self.package.xml("word/numbering.xml")
        abstract: dict[str, dict[int, bool]] = {}
        for each in root:
            if local(each.tag) == "abstractNum":
                levels = {}
                for level in each:
                    if local(level.tag) == "lvl":
                        form = _child(level, "numFmt")
                        kind = attribute(form, "val", "bullet") if form is not None else "bullet"
                        levels[int(attribute(level, "ilvl", "0") or 0)] = kind not in ("bullet", "none")
                abstract[attribute(each, "abstractNumId")] = levels
        ordered = {}
        for each in root:
            if local(each.tag) == "num":
                base = _child(each, "abstractNumId")
                for level, numbered in abstract.get(attribute(base, "val") if base is not None else "", {}).items():
                    ordered[(attribute(each, "numId"), level)] = numbered
        return ordered

    # -- blocks ------------------------------------------------------------------------------

    def blocks(self, parent: ET.Element) -> None:
        for element in parent:
            name = local(element.tag)
            if name == "p":
                self.paragraph(element)
            elif name == "tbl":
                self.close_lists()
                self.table(element)
            elif name in _TRANSPARENT:
                self.blocks(element)
        self.close_lists()

    def paragraph(self, element: ET.Element) -> None:
        props = _child(element, "pPr")
        style = ""
        numbering = None
        if props is not None:
            found = _child(props, "pStyle")
            style = attribute(found, "val") if found is not None else ""
            numbering = _child(props, "numPr")
        heading = 0
        if style.lower() == "title":
            heading = 1
        elif style.lower() == "subtitle":
            heading = 2
        elif matched := _HEADING.match(style.replace("Heading", "heading ")):
            heading = min(int(matched.group(1)), 6)
        if numbering is not None and not heading:
            level_element = _child(numbering, "ilvl")
            number = _child(numbering, "numId")
            level = int(attribute(level_element, "val", "0") or 0) if level_element is not None else 0
            num_id = attribute(number, "val") if number is not None else ""
            if num_id != "0":
                self.list_item(level, self.ordered.get((num_id, level), False))
                self.inline(element)
                self.out.tag("</li>")
                return
        self.close_lists()
        tag = f"h{heading}" if heading else "p"
        self.out.tag(f"<{tag}>")
        self.inline(element)
        self.out.tag(f"</{tag}>")

    def list_item(self, level: int, ordered: bool) -> None:
        while self.lists and self.lists[-1][0] > level:
            self._close_one()
        if self.lists and self.lists[-1][0] == level and self.lists[-1][1] != ordered:
            self._close_one()
        if not self.lists or self.lists[-1][0] < level:
            self.lists.append((level, ordered))
            self.out.tag("<ol>" if ordered else "<ul>")
        self.out.tag("<li>")

    def _close_one(self) -> None:
        _level, ordered = self.lists.pop()
        self.out.tag("</ol>" if ordered else "</ul>")

    def close_lists(self) -> None:
        while self.lists:
            self._close_one()

    def table(self, element: ET.Element) -> None:
        self.out.tag("<table>")
        for row in element:
            if local(row.tag) != "tr":
                continue
            self.out.tag("<tr>")
            for cell in row:
                if local(cell.tag) != "tc":
                    continue
                self.out.tag("<td>")
                first = True
                for block in cell:
                    if local(block.tag) == "p":
                        if not first:
                            self.out.tag("<br>")
                        self.inline(block)
                        first = False
                    elif local(block.tag) == "tbl":
                        self.table(block)
                self.out.tag("</td>")
            self.out.tag("</tr>")
        self.out.tag("</table>")

    # -- runs --------------------------------------------------------------------------------

    def inline(self, parent: ET.Element) -> None:
        for element in parent:
            name = local(element.tag)
            if name == "r":
                self.run(element)
            elif name == "hyperlink":
                target = self.links.get(attribute(element, "id"), "")
                self.out.tag(f'<a href="{_quoted(target)}">' if target else "<span>")
                self.inline(element)
                self.out.tag("</a>" if target else "</span>")
            elif name in _TRANSPARENT:
                self.inline(element)

    def run(self, element: ET.Element) -> None:
        props = _child(element, "rPr")
        wrap: list[str] = []
        if props is not None:
            if _on(_child(props, "b")):
                wrap.append("strong")
            if _on(_child(props, "i")):
                wrap.append("em")
            if _on(_child(props, "strike")) or _on(_child(props, "dstrike")):
                wrap.append("s")
        for tag in wrap:
            self.out.tag(f"<{tag}>")
        for each in element:
            name = local(each.tag)
            if name == "t":
                self.out.text(each.text or "")
            elif name in ("tab", "ptab"):
                self.out.text("\t")
            elif name in ("br", "cr"):
                self.out.tag("<br>")
            elif name == "noBreakHyphen":
                self.out.text("‑")
            elif name in ("footnoteReference", "endnoteReference"):
                self.out.text(f"[{attribute(each, 'id')}]")
        for tag in reversed(wrap):
            self.out.tag(f"</{tag}>")

    def footnotes(self, member: str, heading: str) -> None:
        if member not in self.package:
            return
        notes = [each for each in self.package.xml(member)
                 if local(each.tag) in ("footnote", "endnote") and attribute(each, "type", "normal") == "normal"]
        if not notes:
            return
        self.out.tag("<hr>")
        self.out.element("h2", heading)
        for note in notes:
            self.out.tag("<p>")
            self.out.text(f"[{attribute(note, 'id')}] ")
            for paragraph in note:
                if local(paragraph.tag) == "p":
                    self.inline(paragraph)
                    self.out.text(" ")
            self.out.tag("</p>")


def _quoted(text: str) -> str:
    from html import escape

    return escape(text, quote=True)


def to_html(data: bytes, *, notes: str = "Notes") -> str:
    """The DOCX *data* as HTML; *notes* heads the footnotes."""
    package = Package(data)
    root = package.xml("word/document.xml")
    document = _Document(package)
    document.out.tag("<html><body>")
    body = next((each for each in root if local(each.tag) == "body"), root)
    document.blocks(body)
    document.footnotes("word/footnotes.xml", notes)
    document.footnotes("word/endnotes.xml", notes)
    document.out.tag("</body></html>")
    return document.out.done()
