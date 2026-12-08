"""The music plugin's tests: run from Navigator's repository root (``pytest plugins/music/tests``) or from
``plugins/music``.  Songs are tiny MP3s -- forty silent MPEG frames, about a second -- tagged with mutagen."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_music"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

pytest.importorskip("mutagen")

#: One MPEG-1 layer III frame, 128 kbit/s at 44.1 kHz: 417 bytes.
FRAME = bytes([0xFF, 0xFB, 0x90, 0x64]) + bytes(413)


def song(path: Path, **tags: str) -> Path:
    """An MP3 at *path* with *tags* (mutagen's easy names: artist, title, tracknumber...)."""
    from mutagen.easyid3 import EasyID3

    path.write_bytes(FRAME * 40)
    if tags:
        id3 = EasyID3()
        for key, value in tags.items():
            id3[key] = value
        id3.save(path)
    return path


def tags_of(path: Path) -> dict[str, str]:
    import mutagen

    found = mutagen.File(path, easy=True)
    return {key: value[0] for key, value in (found.tags or {}).items()}
