"""Each format converted and laid out by Navigator's renderers, and hostile files refused."""

from __future__ import annotations

import zipfile

import pytest
from conftest import docx, epub, notebook, odf, zipped

import navigator_plugin_documents as plugin
from navigator_plugin_documents import zipread
from navigator_plugin_documents.formats import docx as docx_format
from navigator_plugin_documents.formats import fb2, ipynb
from navigator_plugin_documents.formats import odf as odf_format


def shown(render, data: bytes, width: int = 60) -> list[str]:
    return [row.text.rstrip() for row in render(data, width, codec="utf-8", unicode=True).rows]


def text(render, data: bytes, width: int = 60) -> str:
    return "\n".join(shown(render, data, width))


# -- EPUB ------------------------------------------------------------------------------------------


def test_an_epub_is_its_chapters_in_spine_order_under_its_title():
    book = epub({"two.xhtml": "<h1>Second</h1><p>Later&nbsp;on.</p>", "one.xhtml": "<h1>First</h1><p>Begin.</p>"},
                title="My Book")
    # The spine is the dictionary's order: two, then one.
    rows = text(plugin.render_epub, book)
    assert "My Book" in rows
    assert rows.index("Second") < rows.index("First")
    assert "Later" in rows and "Begin." in rows
    assert "ignored" not in rows  # each chapter's <head> is left out


def test_an_epub_without_its_container_is_a_page_saying_why():
    rows = text(plugin.render_epub, zipped({"mimetype": "application/epub+zip"}))
    assert "This document cannot be shown" in rows
    assert "container.xml" in rows


# -- DOCX ------------------------------------------------------------------------------------------


def _p(text: str, style: str = "", props: str = "") -> str:
    style_xml = f'<w:pStyle w:val="{style}"/>' if style else ""
    return f"<w:p><w:pPr>{style_xml}{props}</w:pPr><w:r><w:t>{text}</w:t></w:r></w:p>"


def test_docx_headings_lists_tables_links_and_footnotes():
    numbering = ('<w:abstractNum w:abstractNumId="1"><w:lvl w:ilvl="0"><w:numFmt w:val="decimal"/></w:lvl>'
                 '</w:abstractNum><w:num w:numId="7"><w:abstractNumId w:val="1"/></w:num>')
    listed = '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="7"/></w:numPr>'
    body = (_p("The Title", "Title") + _p("Part one", "Heading1") + _p("Plain words.")
            + _p("first", props=listed) + _p("second", props=listed)
            + '<w:p><w:r><w:rPr><w:b/></w:rPr><w:t>bold</w:t></w:r>'
              '<w:hyperlink r:id="rId9"><w:r><w:t>a link</w:t></w:r></w:hyperlink>'
              '<w:r><w:footnoteReference w:id="1"/></w:r></w:p>'
            + "<w:tbl><w:tr><w:tc>" + _p("cell A") + "</w:tc><w:tc>" + _p("cell B") + "</w:tc></w:tr></w:tbl>")
    rels = ('<Relationship Id="rId9" Type="hyperlink" Target="https://example.org/" TargetMode="External"/>')
    notes = ('<w:footnote w:type="separator" w:id="-1"><w:p/></w:footnote>'
             '<w:footnote w:id="1"><w:p><w:r><w:t>A note.</w:t></w:r></w:p></w:footnote>')
    data = docx(body, numbering=numbering, rels=rels, footnotes=notes)
    page = docx_format.to_html(data)
    assert "<h1>The Title</h1>" in page and "<h1>Part one</h1>" in page
    assert "<ol><li>first</li><li>second</li></ol>" in page
    assert "<strong>bold</strong>" in page and 'href="https://example.org/"' in page
    assert "<td>cell A</td><td>cell B</td>" in page
    assert "[1] A note." in page
    layout = plugin.render_docx(data, 60, codec="utf-8", unicode=True)
    rows = "\n".join(row.text for row in layout.rows)
    assert "1. first" in rows and "2. second" in rows
    assert "cell A" in rows and "│" in rows  # the table drawn in box characters
    assert any(link.href == "https://example.org/" for link in layout.links())


def test_a_bullet_list_is_unordered_and_nests_by_level():
    numbering = ('<w:abstractNum w:abstractNumId="1"><w:lvl w:ilvl="0"><w:numFmt w:val="bullet"/></w:lvl>'
                 '<w:lvl w:ilvl="1"><w:numFmt w:val="bullet"/></w:lvl></w:abstractNum>'
                 '<w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num>')

    def item(text, level):
        return _p(text, props=f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="2"/></w:numPr>')

    page = docx_format.to_html(docx(item("top", 0) + item("inner", 1) + item("back", 0), numbering=numbering))
    assert page.count("<ul>") == 2 and page.count("</ul>") == 2
    assert page.index("inner") < page.index("back")


# -- OpenDocument ----------------------------------------------------------------------------------


def test_odt_headings_lists_links_and_notes():
    body = ('<office:text><text:h text:outline-level="2">Chapter</text:h>'
            '<text:p>One<text:s text:c="3"/>two <text:a xlink:href="https://example.org/">site</text:a>'
            '<text:note><text:note-citation>1</text:note-citation><text:note-body><text:p>The note.</text:p>'
            '</text:note-body></text:note></text:p>'
            '<text:list><text:list-item><text:p>item</text:p></text:list-item></text:list></office:text>')
    page = odf_format.to_html(odf(body))
    assert "<h2>Chapter</h2>" in page
    assert "One   two" in page and 'href="https://example.org/"' in page
    assert "<ul><li><p>item</p></li></ul>" in page
    assert "[1]" in page and "[1] The note." in page


def test_a_spreadsheet_drops_empty_ends_and_expands_repeats():
    row = ('<table:table-row><table:table-cell><text:p>a</text:p></table:table-cell>'
           '<table:table-cell table:number-columns-repeated="2"><text:p>b</text:p></table:table-cell>'
           '<table:table-cell table:number-columns-repeated="16000"/></table:table-row>')
    blanks = '<table:table-row table:number-rows-repeated="1048000"><table:table-cell/></table:table-row>'
    body = f'<office:spreadsheet><table:table table:name="Sheet1">{row}{blanks}</table:table></office:spreadsheet>'
    page = odf_format.to_html(odf(body))
    assert "<h2>Sheet1</h2>" in page
    assert page.count("<tr>") == 1
    assert "<td>a</td><td>b</td><td>b</td></tr>" in page


def test_a_long_sheet_stops_at_the_limit_and_says_how_many_more():
    row = '<table:table-row table:number-rows-repeated="{n}"><table:table-cell><text:p>x</text:p></table:table-cell></table:table-row>'
    body = (f'<office:spreadsheet><table:table table:name="S">{row.format(n=odf_format.MAX_ROWS + 50)}'
            "</table:table></office:spreadsheet>")
    page = odf_format.to_html(odf(body))
    assert page.count("<tr>") == odf_format.MAX_ROWS
    assert "... 1 more rows" in page  # it stops counting one past the limit


def test_a_presentation_is_a_heading_a_slide():
    body = ('<office:presentation><draw:page draw:name="page1"><draw:frame><draw:text-box><text:p>Hello</text:p>'
            '</draw:text-box></draw:frame></draw:page><draw:page draw:name="Summary"><draw:frame><draw:text-box>'
            '<text:p>Bye</text:p></draw:text-box></draw:frame></draw:page></office:presentation>')
    page = odf_format.to_html(odf(body))
    assert "<h2>Slide 1</h2><p>Hello</p>" in page
    assert "<h2>Summary</h2><p>Bye</p>" in page


# -- FictionBook -----------------------------------------------------------------------------------

FB2 = """<?xml version="1.0" encoding="windows-1251"?>
<FictionBook xmlns="http://www.gribuser.ru/xml/fictionbook/2.0" xmlns:l="http://www.w3.org/1999/xlink">
<description><title-info><author><first-name>Anna</first-name><last-name>Karenina</last-name></author>
<book-title>Книга</book-title><annotation><p>About it.</p></annotation></title-info></description>
<body><section><title><p>Глава 1</p></title><p>Text <emphasis>here</emphasis>.</p>
<poem><stanza><v>line one</v><v>line two</v></stanza><text-author>Poet</text-author></poem>
<section><title><p>Inner</p></title><p>Deeper.</p></section></section></body>
<binary id="x" content-type="image/png">AAAA</binary></FictionBook>"""


def test_fictionbook_in_its_own_encoding_with_nested_sections():
    data = FB2.encode("windows-1251")
    page = fb2.to_html(data)
    assert "<title>Книга</title>" in page and "Anna Karenina" in page
    # The book title heads the page, so a body's sections begin at h2.
    assert "<h2>Глава 1</h2>" in page and "<h3>Inner</h3>" in page
    assert "<em>here</em>" in page and "line one<br>line two" in page
    assert "AAAA" not in page
    assert fb2.to_html(zipped({"book.fb2": data})) == page


# -- notebooks -------------------------------------------------------------------------------------


def test_a_notebook_is_markdown_with_fenced_code_and_outputs():
    data = notebook([
        {"cell_type": "markdown", "source": ["# Analysis\n", "Words."]},
        {"cell_type": "code", "source": "print(1)\n```", "outputs": [
            {"output_type": "stream", "name": "stdout", "text": ["1\n"]},
            {"output_type": "display_data", "data": {"image/png": "iVBOR"}},
            {"output_type": "error", "ename": "E", "evalue": "v", "traceback": ["\x1b[31mBoom\x1b[0m"]},
        ]},
    ])
    text_ = ipynb.to_markdown(data)
    assert text_.startswith("# Analysis\nWords.")
    assert "````python\nprint(1)\n```\n````" in text_  # the fence outgrows the backticks inside
    assert "```text\n1\n```" in text_
    assert "*[image/png output]*" in text_
    assert "Boom" in text_ and "\x1b" not in text_
    rows = text(plugin.render_notebook, data)
    assert "Analysis" in rows and "print(1)" in rows


def test_a_broken_notebook_is_a_page_saying_why():
    assert "This document cannot be shown" in text(plugin.render_notebook, b"{not json")


# -- hostile files ---------------------------------------------------------------------------------


def test_a_member_inflating_past_the_limit_is_refused(monkeypatch):
    monkeypatch.setattr(zipread, "MEMBER_LIMIT", 1000)
    data = docx("<w:p><w:r><w:t>" + "x" * 5000 + "</w:t></w:r></w:p>")
    with pytest.raises(zipread.DocumentError, match="too big"):
        docx_format.to_html(data)
    assert "too big" in text(plugin.render_docx, data)


def test_the_whole_document_is_held_to_a_total(monkeypatch):
    monkeypatch.setattr(zipread, "TOTAL_LIMIT", 100)
    package = zipread.Package(zipped({"a": b"x" * 80, "b": b"y" * 80}))
    package.read("a")
    with pytest.raises(zipread.DocumentError):
        package.read("b")


def test_entities_are_refused():
    bomb = ('<?xml version="1.0"?><!DOCTYPE d [<!ENTITY a "aaaa"><!ENTITY b "&a;&a;&a;">]>'
            f'<w:document {"xmlns:w=" + chr(34) + "x" + chr(34)}><w:body>&b;</w:body></w:document>')
    data = zipped({"word/document.xml": bomb})
    with pytest.raises(zipread.DocumentError, match="entities"):
        docx_format.to_html(data)


def test_an_encrypted_member_is_refused():
    data = docx("<w:p/>")
    with zipfile.ZipFile(__import__("io").BytesIO(data)) as archive:
        infos = archive.infolist()
    package = zipread.Package(data)
    info = package.zip.getinfo("word/document.xml")
    info.flag_bits |= 0x1
    with pytest.raises(zipread.DocumentError, match="encrypted"):
        package.read("word/document.xml")
    assert infos


def test_not_a_zip_file():
    assert "not a zip file" in text(plugin.render_odf, b"plain text")
