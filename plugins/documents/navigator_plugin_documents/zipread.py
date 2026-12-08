"""Reading the parts of a zipped document (EPUB, DOCX, OpenDocument) without
trusting it: each member is held to :data:`MEMBER_LIMIT` decompressed and the
whole read to :data:`TOTAL_LIMIT`, so a small file that inflates to gigabytes
(a "zip bomb") is refused rather than read; an encrypted member is refused.

XML is parsed by :func:`xml_of`, which also refuses a document declaring
entities: none of these formats needs one, and refusing them is simpler than
trusting the parser's limits on their expansion.  Python's parser never
fetches an external entity.
"""

from __future__ import annotations

import io
import posixpath
import re
import zipfile
import xml.etree.ElementTree as ET

#: The most one member may inflate to.
MEMBER_LIMIT = 64 << 20
#: The most one document may inflate to, all its members read.
TOTAL_LIMIT = 256 << 20


class DocumentError(ValueError):
    """The file is not the document its name says, or is one this will not read."""


class Package:
    """A zipped document's members, read under the limits."""

    def __init__(self, data: bytes) -> None:
        try:
            self.zip = zipfile.ZipFile(io.BytesIO(data))
        except (zipfile.BadZipFile, OSError) as error:
            raise DocumentError(f"not a zip file: {error}") from None
        self.names = {info.filename for info in self.zip.infolist()}
        self.budget = TOTAL_LIMIT

    def __contains__(self, name: str) -> bool:
        return name in self.names

    def read(self, name: str) -> bytes:
        """Member *name*'s bytes; :class:`DocumentError` when it is missing,
        encrypted or bigger than the limits allow."""
        try:
            info = self.zip.getinfo(name)
        except KeyError:
            raise DocumentError(f"{name} is missing") from None
        if info.flag_bits & 0x1:
            raise DocumentError(f"{name} is encrypted")
        limit = min(MEMBER_LIMIT, self.budget)
        if info.file_size > limit:
            raise DocumentError(f"{name} is too big")
        try:
            with self.zip.open(info) as stream:
                data = stream.read(limit + 1)
        except (zipfile.BadZipFile, OSError, EOFError, NotImplementedError, RuntimeError) as error:
            raise DocumentError(f"{name}: {error}") from None
        if len(data) > limit:
            # The header lied about the size.
            raise DocumentError(f"{name} is too big")
        self.budget -= len(data)
        return data

    def xml(self, name: str) -> ET.Element:
        """Member *name* parsed as XML (:func:`xml_of`)."""
        return xml_of(self.read(name), name)


_ENTITY = re.compile(rb"<!ENTITY", re.IGNORECASE)


def xml_of(data: bytes, name: str = "document") -> ET.Element:
    """*data* parsed as XML; :class:`DocumentError` when it will not parse or
    declares entities."""
    if _ENTITY.search(data):
        raise DocumentError(f"{name} declares entities")
    try:
        return ET.fromstring(data)
    except ET.ParseError as error:
        raise DocumentError(f"{name}: {error}") from None


def local(tag: object) -> str:
    """An element's or attribute's name without its ``{namespace}``."""
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def attribute(element: ET.Element, name: str, default: str = "") -> str:
    """*element*'s attribute called *name* in whatever namespace."""
    for key, value in element.attrib.items():
        if local(key) == name:
            return value
    return default


def joined(base: str, href: str) -> str:
    """*href*, relative to the member *base*, as a member name."""
    from urllib.parse import unquote

    href = unquote(href.split("#", 1)[0])
    return posixpath.normpath(posixpath.join(posixpath.dirname(base), href)).lstrip("/")
