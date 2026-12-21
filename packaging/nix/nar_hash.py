"""The hash nixpkgs' ``fetchFromGitHub`` expects for a GitHub tarball, without Nix.

``fetchFromGitHub`` unpacks the tag's tarball, drops its one top directory and
hashes the tree as a NAR (Nix's archive format: only names, contents, the
executable bit and symbolic links count), so the hash is not the tarball's
own checksum and survives GitHub recompressing it.  This serialises the
unpacked tree the same way and prints the SHA-256 in the SRI form
``sha256-<base64>`` that ``hash = ...`` takes.

    python3 packaging/nix/nar_hash.py TARBALL

Checked against nixpkgs' own hash for python-bidi's v0.6.11 tag
(``tests/test_nix.py`` says how to repeat that by hand).
"""

from __future__ import annotations

import base64
import hashlib
import sys
import tarfile
from typing import BinaryIO


def _string(out: hashlib._Hash, data: bytes) -> None:
    """One NAR string: its length as eight little-endian bytes, the bytes, zeros to a multiple of eight."""
    out.update(len(data).to_bytes(8, "little"))
    out.update(data)
    out.update(b"\0" * (-len(data) % 8))


class _Node:
    """A file, directory or symbolic link of the unpacked tree."""

    def __init__(self) -> None:
        self.member: tarfile.TarInfo | None = None
        self.children: dict[bytes, _Node] = {}


def _tree(archive: tarfile.TarFile) -> _Node:
    """The tarball as a tree, its single top directory removed (as ``fetchzip`` does)."""
    root = _Node()
    for member in archive.getmembers():
        if member.type in (tarfile.XGLTYPE, tarfile.XHDTYPE) or member.name in ("", "."):
            continue
        parts = [part for part in member.name.split("/") if part not in ("", ".")]
        node = root
        for part in parts:
            node = node.children.setdefault(part.encode(), _Node())
        node.member = member
    tops = list(root.children.values())
    if len(tops) != 1 or (tops[0].member is not None and not tops[0].member.isdir()):
        raise SystemExit("nar_hash.py: the tarball does not hold exactly one top directory")
    return tops[0]


def _serialise(out: hashlib._Hash, node: _Node, archive: tarfile.TarFile) -> None:
    """*node* as a NAR node."""
    member = node.member
    _string(out, b"(")
    if member is not None and member.issym():
        _string(out, b"type")
        _string(out, b"symlink")
        _string(out, b"target")
        _string(out, member.linkname.encode())
    elif member is not None and member.isfile():
        _string(out, b"type")
        _string(out, b"regular")
        if member.mode & 0o100:
            _string(out, b"executable")
            _string(out, b"")
        _string(out, b"contents")
        handle: BinaryIO | None = archive.extractfile(member)
        data = handle.read() if handle is not None else b""
        _string(out, data)
    elif member is None or member.isdir():
        _string(out, b"type")
        _string(out, b"directory")
        for name in sorted(node.children):
            _string(out, b"entry")
            _string(out, b"(")
            _string(out, b"name")
            _string(out, name)
            _string(out, b"node")
            _serialise(out, node.children[name], archive)
            _string(out, b")")
    else:
        raise SystemExit(f"nar_hash.py: {member.name} is neither a file, a directory nor a symbolic link")
    _string(out, b")")


def nar_hash(path: str) -> str:
    """The SRI SHA-256 of *path*'s unpacked tree, as ``fetchFromGitHub`` computes it."""
    with tarfile.open(path) as archive:
        out = hashlib.sha256()
        _string(out, b"nix-archive-1")
        _serialise(out, _tree(archive), archive)
    return "sha256-" + base64.b64encode(out.digest()).decode()


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: nar_hash.py TARBALL", file=sys.stderr)
        return 2
    print(nar_hash(argv[0]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
