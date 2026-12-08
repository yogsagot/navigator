"""The freedesktop.org file tags: the ``user.xdg.tags`` extended attribute,
a comma-separated UTF-8 list -- what KDE's Dolphin and Baloo write and read,
so a tag given here is one there and back.  A tag cannot hold a comma (the
format has no way to escape one).  Links are never followed: a link's own
tags are its own, as Baloo has them."""

from __future__ import annotations

import errno
import os
from pathlib import Path

ATTRIBUTE = "user.xdg.tags"

#: Errors that mean "no tags here", not a failure: none set, a file system
#: without user attributes, or not allowed to read them.
QUIET = (errno.ENODATA, errno.ENOTSUP, errno.EPERM, errno.EACCES, errno.ENOENT, errno.EOPNOTSUPP)


def decode(data: bytes) -> list[str]:
    """The tags in an attribute's value, each once, in their order."""
    seen: list[str] = []
    for part in data.decode("utf-8", errors="replace").split(","):
        tag = part.strip()
        if tag and tag not in seen:
            seen.append(tag)
    return seen


def encode(tags: list[str]) -> bytes:
    """*tags* as the attribute's value; ``ValueError`` for a tag with a comma."""
    for tag in tags:
        if "," in tag:
            raise ValueError(f"a tag cannot hold a comma: {tag!r}")
    return ",".join(tag.strip() for tag in tags if tag.strip()).encode("utf-8")


def read(path: Path | str) -> list[str]:
    """*path*'s tags; none where it has none or cannot have any."""
    try:
        return decode(os.getxattr(path, ATTRIBUTE, follow_symlinks=False))
    except OSError as error:
        if error.errno in QUIET:
            return []
        raise


def parse(text: str) -> list[str]:
    """What the user typed -- ``red, work ,  later`` -- as tags, each once."""
    return decode(text.encode("utf-8"))


def supported(directory: Path | str) -> bool:
    """Whether the file system *directory* is on keeps user attributes."""
    try:
        os.getxattr(directory, ATTRIBUTE, follow_symlinks=False)
    except OSError as error:
        return error.errno not in (errno.ENOTSUP, errno.EOPNOTSUPP)
    return True
