"""What the git plugin offers other plugins: things that write a commit message.

Another plugin adds a *message source* -- a caption and ``async
suggest(window) -> str | None`` -- and every Commit window opened after it
lists the caption in its *Git* menu.  Chosen, ``suggest`` is given the window
(``window.repo.staged_diff()`` on a thread is what is about to be committed;
``window.message_text()`` what is written so far) and what it answers
becomes the message (``window.set_message``); None leaves it as it was.  The
assistant plugin's *Suggest message...* is one::

    try:
        from navigator_plugin_git import api
    except ImportError:
        api = None          # the git plugin is not installed: nothing to add to
    if api is not None:
        source = api.add_message_source(tr("~S~uggest message..."), suggest, owner="assistant")
        host.on_close(lambda: api.remove_message_source(source))

Plugins cannot say they need each other, so the import is tried.
"""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

__all__ = ["MESSAGE_SOURCES", "MessageSource", "add_message_source", "remove_message_source"]


@dataclass(frozen=True)
class MessageSource:
    """A way to write a commit message: its menu caption and what does it."""

    key: str
    caption: str
    suggest: Callable[[Any], Awaitable[str | None]]
    owner: str = ""


#: Every message source, by key, in the order added.
MESSAGE_SOURCES: dict[str, MessageSource] = {}


def add_message_source(caption: str, suggest: Callable[[Any], Awaitable[str | None]], *,
                       owner: str = "") -> MessageSource:
    """*suggest* listed as *caption* in the Commit windows opened from now on."""
    if not asyncio.iscoroutinefunction(suggest):
        raise TypeError("a message source's suggest must be `async def`")
    key = f"{owner or 'source'}:{len(MESSAGE_SOURCES)}:{caption}"
    source = MESSAGE_SOURCES[key] = MessageSource(key, caption, suggest, owner)
    return source


def remove_message_source(source: MessageSource) -> None:
    """*source* taken away; a window still listing it does nothing when it is chosen."""
    MESSAGE_SOURCES.pop(source.key, None)
