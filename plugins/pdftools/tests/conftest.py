"""The PDF tools' tests: run from Navigator's repository root (``pytest plugins/pdftools/tests``) or from
``plugins/pdftools``.  PDFs are made with pypdf, each page as wide as ``100 + its number`` so a
test can tell which page went where."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_pdftools"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


def pdf(path: Path, pages: int, *, first: int = 1, password: str = "") -> Path:
    """A PDF of *pages* blank pages, widths ``100 + first``, ``100 + first + 1``..."""
    from pypdf import PdfWriter

    writer = PdfWriter()
    for number in range(first, first + pages):
        writer.add_blank_page(width=100 + number, height=200)
    if password:
        writer.encrypt(user_password=password, algorithm="AES-256")
    with open(path, "wb") as stream:
        writer.write(stream)
    return path


def widths(path: Path, password: str = "") -> list[int]:
    from pypdf import PdfReader

    reader = PdfReader(path)
    if reader.is_encrypted:
        reader.decrypt(password)
    return [round(float(page.mediabox.width)) for page in reader.pages]


def rotations(path: Path) -> list[int]:
    from pypdf import PdfReader

    return [page.rotation for page in PdfReader(path).pages]
