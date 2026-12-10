"""Documents for Navigator: books, office documents, notebooks, reStructuredText and PDF read in F3.

A plugin (``plugin.toml``'s entry is :class:`DocumentsPlugin`) that adds seven
formats to F3's *Markup view* (``host.register_markup_format``), so these
files open rendered -- headings, lists, tables and links laid out as an HTML
page is -- and ``View > Markup view`` turns back to their bytes:

* **EPUB** books (:mod:`.formats.epub`);
* **Word** documents, ``.docx`` (:mod:`.formats.docx`);
* **OpenDocument** text, spreadsheets and presentations (:mod:`.formats.odf`);
* **FictionBook** books, ``.fb2`` and ``.fb2.zip`` (:mod:`.formats.fb2`);
* **Jupyter notebooks**, ``.ipynb`` (:mod:`.formats.ipynb`, laid out as Markdown);
* **reStructuredText**, through docutils (:mod:`.formats.rst`), and **PDF**'s text, through pypdf
  (:mod:`.formats.pdf`) -- Navigator's own until 2026-12-10, each with its switch and masks on Options >
  Settings > *Documents* (``[plugin_documents]``).

The first five turn the file into HTML (a notebook into Markdown) with the
standard library alone, and Navigator's own renderer lays that out, on the
viewer's thread.  A file that will not read is shown as a page saying why.
"""

from __future__ import annotations

from collections.abc import Callable
from html import escape
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_documents.settings import DocumentsData
from navigator_plugin_documents.zipread import DocumentError

#: The largest file each format opens: a book or document with pictures is
#: bigger than the 4 MiB Navigator's text formats stop at, and only its text is read.
LIMIT = 64 << 20


def _failed(error: Exception) -> str:
    """The page shown in place of a document that will not read."""
    reason = str(error) or type(error).__name__
    return (f"<html><body><h1>{escape(tr('This document cannot be shown'))}</h1>"
            f"<p>{escape(reason)}</p></body></html>")


def _as_html(convert: Callable[[bytes], str]) -> Callable[..., Any]:
    """A Markup view renderer: *convert* the file to HTML and lay it out."""
    def render(data: bytes, width: int, *, codec: str = "utf-8", unicode: bool = True) -> Any:
        from navigator.lib.viewer import html

        try:
            page = convert(data)
        except (DocumentError, ValueError, KeyError, IndexError, LookupError, OSError, RecursionError) as error:
            page = _failed(error)
        return html.render(page.encode("utf-8"), width, codec="utf-8", unicode=unicode)
    return render


def _epub(data: bytes) -> str:
    from navigator_plugin_documents.formats import epub

    return epub.to_html(data)


def _docx(data: bytes) -> str:
    from navigator_plugin_documents.formats import docx

    return docx.to_html(data, notes=tr("Notes"))


def _odf(data: bytes) -> str:
    from navigator_plugin_documents.formats import odf

    return odf.to_html(data, labels={"notes": tr("Notes"), "slide": tr("Slide {n}"),
                                     "more": tr("... {count} more rows"), "empty": tr("(empty)")})


def _fb2(data: bytes) -> str:
    from navigator_plugin_documents.formats import fb2

    return fb2.to_html(data)


def render_notebook(data: bytes, width: int, *, codec: str = "utf-8", unicode: bool = True) -> Any:
    """Markup view's renderer for a notebook: it is Markdown once converted."""
    from navigator.lib.viewer import html, markdown

    from navigator_plugin_documents.formats import ipynb

    try:
        text = ipynb.to_markdown(data, labels={"output": tr("[{kind} output]")})
    except (DocumentError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as error:
        return html.render(_failed(error).encode("utf-8"), width, codec="utf-8", unicode=unicode)
    return markdown.render(text.encode("utf-8"), width, codec="utf-8", unicode=unicode)


render_epub = _as_html(_epub)
render_docx = _as_html(_docx)
render_odf = _as_html(_odf)
render_fb2 = _as_html(_fb2)

#: Each format: its name, the files it takes and its renderer.
FORMATS: tuple[tuple[str, str, Callable[..., Any]], ...] = (
    ("epub", "*.epub", render_epub),
    ("docx", "*.docx;*.docm;*.dotx;*.dotm", render_docx),
    ("odf", "*.odt;*.ott;*.ods;*.ots;*.odp;*.otp", render_odf),
    ("fb2", "*.fb2;*.fb2.zip", render_fb2),
    ("ipynb", "*.ipynb", render_notebook),
)


def labels() -> dict[str, str]:
    """What the viewer's mark calls each format."""
    return {"epub": tr("EPUB"), "docx": tr("Word"), "odf": tr("OpenDocument"), "fb2": tr("FictionBook"),
            "ipynb": tr("Notebook")}


def render_rst(data: bytes, width: int, *, codec: str = "utf-8", unicode: bool = True) -> Any:
    """Markup view's renderer for reStructuredText: docutils' tree laid out (:mod:`.formats.rst`)."""
    from navigator_plugin_documents.formats import rst

    return rst.render(data, width, codec=codec, unicode=unicode)


def render_pdf(data: bytes, width: int, *, codec: str = "utf-8", unicode: bool = True) -> Any:
    """Markup view's renderer for a PDF: its text, page by page, through pypdf (:mod:`.formats.pdf`)."""
    from navigator_plugin_documents.formats import pdf

    return pdf.render(data, width, codec=codec, unicode=unicode)


#: The two formats with a switch and masks of their own (``[plugin_documents]``), Navigator's until 2026-12-10:
#: their name, renderer, and the largest file each renders (a PDF's pictures make it big; only its text is read).
SWITCHED: tuple[tuple[str, Callable[..., Any], int], ...] = (
    ("rst", render_rst, 0),
    ("pdf", render_pdf, LIMIT),
)


class DocumentsPlugin(Plugin):
    """Seven formats for F3's Markup view; reStructuredText and PDF switched and masked on Options >
    Settings > Documents, registered again when that page is saved."""

    sections = (DocumentsData,)

    def register(self) -> None:
        from navigator_plugin_documents.settings_page import DocumentsSettingsPage

        names = labels()
        for name, masks, render in FORMATS:
            self.host.register_markup_format(name, masks, render, label=names[name], short=names[name], limit=LIMIT)
        self.host.register_settings_page("settings", DocumentsSettingsPage, DocumentsData.name)
        self.switched()
        self.host.on("settings.saved", self._saved)

    def switched(self) -> None:
        """reStructuredText and PDF registered as ``[plugin_documents]`` says: each with its masks while
        its switch is on, taken away while it is off."""
        from navigator.lib.viewer import registry

        from navigator_plugin_documents.settings import settings

        section = settings()
        captions = {"rst": (tr("reST"), tr("RST")), "pdf": (tr("PDF"), tr("PDF"))}
        for name, render, limit in SWITCHED:
            registry.unregister_markup_format(self.host.own(name))
            if getattr(section, f"render_{name}"):
                label, short = captions[name]
                self.host.register_markup_format(name, getattr(section, f"{name}_masks"), render,
                                                 label=label, short=short, limit=limit)

    def _saved(self, call: Any) -> None:
        """``settings.saved``: the switches and masks again, when it was this plugin's section (or the file)."""
        if call.get("section") in (None, DocumentsData.name):
            self.switched()
