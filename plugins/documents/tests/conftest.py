"""The documents plugin's tests: run from Navigator's repository root (``pytest plugins/documents/tests``)
or from ``plugins/documents``.  Documents are built in memory, member by member, so no fixture file is needed."""

from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_documents"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

import pytest  # noqa: E402

from navigator.testing import IDLE, FakeTerminal, Sandbox, Until, plugin_app, run_app, settle  # noqa: E402,F401

#: The first step of a run: the plugin started.
STARTED = Until(lambda app: app.plugins.get("documents").state == "started")


@pytest.fixture(autouse=True)
def sandbox(tmp_path_factory):
    """No setting, database or catalogue of the user's: a sandbox beside, never inside, ``tmp_path``."""
    with Sandbox(tmp_path_factory.mktemp("sandbox")):
        yield


def navigator(where: Path):
    """Navigator on an 80x24 fake terminal, both panels on *where*, the plugin registered (begin a run with
    :data:`STARTED`)."""
    return plugin_app(PACKAGE, directory=where)


def switch(app, **values) -> None:
    """``[plugin_documents]`` set to *values*, and the formats registered again as Options > Settings > Documents'
    OK does."""
    from navigator_plugin_documents.settings import settings

    for name, value in values.items():
        setattr(settings(), name, value)
    app.plugins.get("documents").instance.switched()


def zipped(members: dict[str, str | bytes]) -> bytes:
    """A zip file of *members*."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in members.items():
            archive.writestr(name, data)
    return buffer.getvalue()


W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
R = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'


def docx(body: str, *, numbering: str = "", rels: str = "", footnotes: str = "") -> bytes:
    members: dict[str, str | bytes] = {
        "[Content_Types].xml": "<Types/>",
        "word/document.xml": f'<?xml version="1.0"?><w:document {W} {R}><w:body>{body}</w:body></w:document>',
    }
    if numbering:
        members["word/numbering.xml"] = f"<w:numbering {W}>{numbering}</w:numbering>"
    if rels:
        members["word/_rels/document.xml.rels"] = (
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f"{rels}</Relationships>")
    if footnotes:
        members["word/footnotes.xml"] = f"<w:footnotes {W}>{footnotes}</w:footnotes>"
    return zipped(members)


ODF_NS = ('xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
          'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" '
          'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" '
          'xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0" '
          'xmlns:xlink="http://www.w3.org/1999/xlink"')


def odf(body: str) -> bytes:
    return zipped({
        "mimetype": "application/vnd.oasis.opendocument.text",
        "content.xml": f"<office:document-content {ODF_NS}><office:body>{body}</office:body></office:document-content>",
    })


def epub(chapters: dict[str, str], *, title: str = "A Book") -> bytes:
    manifest = "".join(f'<item id="c{n}" href="{name}" media-type="application/xhtml+xml"/>'
                       for n, name in enumerate(chapters))
    spine = "".join(f'<itemref idref="c{n}"/>' for n in range(len(chapters)))
    members: dict[str, str | bytes] = {
        "mimetype": "application/epub+zip",
        "META-INF/container.xml": ('<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
                                   '<rootfile full-path="OEBPS/content.opf"/></rootfiles></container>'),
        "OEBPS/content.opf": ('<package xmlns="http://www.idpf.org/2007/opf" '
                              'xmlns:dc="http://purl.org/dc/elements/1.1/">'
                              f"<metadata><dc:title>{title}</dc:title></metadata>"
                              f"<manifest>{manifest}</manifest><spine>{spine}</spine></package>"),
    }
    for name, body in chapters.items():
        members["OEBPS/" + name] = (f'<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml">'
                                    f"<head><title>ignored</title></head><body>{body}</body></html>")
    return zipped(members)


def notebook(cells: list[dict], language: str = "python") -> bytes:
    return json.dumps({"nbformat": 4, "metadata": {"kernelspec": {"language": language}}, "cells": cells}).encode()
