"""``[plugin_documents]`` in ``navigator.ini``: whether F3 renders reStructuredText and PDF, and by what masks.

Navigator's ``[viewer] render_rst``, ``rst_masks``, ``render_pdf`` and ``pdf_masks`` until those formats became
this plugin's (2026-12-10); the other formats it adds have no switch, as before."""

from __future__ import annotations

from typing import cast

from navigator.settings import SETTINGS, Section, Setting


class DocumentsData(Section):
    """F3's reStructuredText and PDF: on or off, and the masks each takes."""

    name = "plugin_documents"
    title = "Documents"

    render_rst: bool = Setting(
        True, doc="F3 renders a reStructuredText file -- sections, lists, tables -- rather than its source",
    )
    rst_masks: str = Setting(
        "*.rst;*.rest", doc="The files F3 renders as reStructuredText, as masks separated by ';'",
    )
    render_pdf: bool = Setting(
        True, doc="F3 shows a PDF file's text, page by page, rather than its source",
    )
    pdf_masks: str = Setting(
        "*.pdf", doc="The files F3 renders as PDF, as masks separated by ';'",
    )


def settings() -> DocumentsData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_documents``."""
    return cast(DocumentsData, getattr(SETTINGS, DocumentsData.name))
