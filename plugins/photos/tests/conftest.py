"""The photos plugin's tests: run from Navigator's repository root (``pytest plugins/photos/tests``)
or from ``plugins/photos``.  Pictures are made with Pillow, with the EXIF each test needs."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_photos"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

Image = pytest.importorskip("PIL.Image")


def picture(path: Path, *, taken: str = "", offset: str = "", camera: tuple[str, str] = ("", ""),
            orientation: int = 1, size: tuple[int, int] = (40, 20), gps: bool = False) -> Path:
    """A JPEG (or another format, by *path*'s name) *size* big with the EXIF asked for."""
    image = Image.new("RGB", size, (200, 30, 30))
    image.putpixel((0, 0), (0, 0, 255))  # a corner to tell which way it was turned
    exif = Image.Exif()
    if orientation != 1:
        exif[0x0112] = orientation
    if camera[0]:
        exif[0x010F] = camera[0]
    if camera[1]:
        exif[0x0110] = camera[1]
    if taken:
        extra = exif.get_ifd(0x8769)
        extra[0x9003] = taken
        if offset:
            extra[0x9011] = offset
    if gps:
        exif.get_ifd(0x8825)[1] = "N"
    options = {"exif": exif.tobytes()} if len(exif) or taken or gps else {}
    image.save(path, **options)
    return path
