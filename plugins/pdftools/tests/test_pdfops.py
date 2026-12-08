"""Each operation on real PDFs: what is written, in what order, and what is refused."""

from __future__ import annotations

import pytest
from conftest import pdf, rotations, widths

from navigator.lib.plugins.hooks import WriteRefused

from navigator_plugin_pdftools import pdfops


def job():
    return pdfops.PdfJob()


def test_ranges():
    assert pdfops.parse_ranges("1-3, 5,8-", 9) == [0, 1, 2, 4, 7, 8]
    assert pdfops.parse_ranges("", 3) == [0, 1, 2] and pdfops.parse_ranges("all", 2) == [0, 1]
    assert pdfops.parse_ranges("-2", 5) == [0, 1] and pdfops.parse_ranges("3,1", 3) == [2, 0]
    for bad in ("0", "4", "2-1", "x", "1..3"):
        with pytest.raises(ValueError):
            pdfops.parse_ranges(bad, 3)
    assert pdfops.range_label("1-3, 5") == "p1-3,5"


def test_merge_in_the_order_given_and_never_over_a_file(tmp_path):
    a, b = pdf(tmp_path / "a.pdf", 2, first=1), pdf(tmp_path / "b.pdf", 1, first=10)
    (tmp_path / "merged.pdf").write_text("taken")
    written = pdfops.merge([b, a], tmp_path / "merged.pdf", job())
    assert written == [tmp_path / "merged (2).pdf"]
    assert widths(written[0]) == [110, 101, 102]
    assert (tmp_path / "merged.pdf").read_text() == "taken"


def test_split_extract_and_rotate(tmp_path):
    source = pdf(tmp_path / "doc.pdf", 3)
    assert [p.name for p in pdfops.split(source, job())] == ["doc-001.pdf", "doc-002.pdf", "doc-003.pdf"]
    assert widths(tmp_path / "doc-002.pdf") == [102]
    extracted = pdfops.extract(source, "3,1", job())
    assert extracted == [tmp_path / "doc-p3,1.pdf"] and widths(extracted[0]) == [103, 101]
    rotated = pdfops.rotate(source, "2", 90, job())
    assert rotated == [tmp_path / "doc-rotated.pdf"] and rotations(rotated[0]) == [0, 90, 0]
    pdfops.rotate(source, "all", 180, job(), replace=True)
    assert rotations(source) == [180, 180, 180]
    assert not [p for p in tmp_path.iterdir() if p.name.startswith(".pdftools-")]


def test_encrypt_and_decrypt(tmp_path):
    source = pdf(tmp_path / "doc.pdf", 2)
    locked = pdfops.encrypt(source, "s3cret", job())[0]
    assert pdfops.is_encrypted(locked)
    with pytest.raises(pdfops.PdfError, match="needs a password"):
        pdfops.split(locked, job())
    with pytest.raises(pdfops.PdfError, match="Wrong password"):
        pdfops.decrypt(locked, "nope", job())
    opened = pdfops.decrypt(locked, "s3cret", job())[0]
    assert opened.name == "doc-encrypted-decrypted.pdf" and not pdfops.is_encrypted(opened)
    assert widths(opened) == [101, 102]


def test_a_refusal_comes_before_anything_is_written(tmp_path):
    source = pdf(tmp_path / "doc.pdf", 3)
    asked = []

    def ask(paths, exists):
        asked.append((list(paths), list(exists)))
        raise WriteRefused("not here")

    with pytest.raises(WriteRefused):
        pdfops.split(source, job(), ask)
    assert asked == [([tmp_path / f"doc-00{n}.pdf" for n in (1, 2, 3)], [False, False, False])]
    assert sorted(p.name for p in tmp_path.iterdir()) == ["doc.pdf"]


def test_not_a_pdf_is_said(tmp_path):
    (tmp_path / "fake.pdf").write_text("hello")
    with pytest.raises(pdfops.PdfError, match="not a PDF"):
        pdfops.split(tmp_path / "fake.pdf", job())
