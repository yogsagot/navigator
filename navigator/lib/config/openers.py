"""What plugins add to Enter on a file: an opener for some names, asked
before ``extensions.ini`` (``navigator-plugins`` skill).

Enter on a file that is not a program goes to ``Shell._open_here``: each
opener whose masks match the name is asked first, in the order registered,
and the first that answers True has opened it -- the vaults plugin mounts a
vault on Enter on its ``gocryptfs.conf``.  False, or a raise (reported),
passes the file on, at last to ``extensions.ini`` and the desktop.  A file
on the disk only.  An opener goes before the user's own ``extensions.ini``,
so a plugin gates its own with a setting of its own.
"""

from __future__ import annotations

import asyncio
import fnmatch
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Opener:
    """Enter on a file whose name matches *masks* (``*.hc;gocryptfs.conf``) goes to
    ``open(manager, path)`` -- an ``async def`` given the active file manager
    window and the file's path -- which answers whether it opened it."""

    masks: str
    open: Callable[[Any, Path], Awaitable[bool]]
    owner: str = ""


#: The plugins' openers, asked in this order.
OPENERS: list[Opener] = []


def register_opener(masks: str, open: Callable[[Any, Path], Awaitable[bool]], *, owner: str = "") -> Opener:
    """:class:`Opener` added; *open* is held to ``async def``.  Taken back by :func:`unregister_opener`."""
    if not asyncio.iscoroutinefunction(open):
        raise TypeError("an opener's open function must be `async def`")
    opener = Opener(masks, open, owner)
    OPENERS.append(opener)
    return opener


def unregister_opener(opener: Opener) -> None:
    """Take back *opener*, given by :func:`register_opener`."""
    if opener in OPENERS:
        OPENERS.remove(opener)


def openers_for(name: str) -> list[Opener]:
    """The openers whose masks match *name*, in the order registered."""
    name = name.lower()
    return [each for each in OPENERS
            if any(fnmatch.fnmatchcase(name, mask.strip().lower()) for mask in each.masks.split(";") if mask.strip())]


async def open_by_plugin(manager: Any, path: Path) -> bool:
    """*path* offered to each opener for its name; True once one opened it."""
    for opener in openers_for(path.name):
        try:
            if await opener.open(manager, path):
                return True
        except Exception as error:
            from navkit.hooks import HOOKS

            HOOKS.report(error, f"opener of {opener.owner or 'unnamed'} for {path.name}")
    return False


__all__ = ["OPENERS", "Opener", "open_by_plugin", "openers_for", "register_opener", "unregister_opener"]
