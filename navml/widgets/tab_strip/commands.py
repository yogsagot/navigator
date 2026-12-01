"""What a :class:`~navml.widgets.tab_strip.TabStrip`'s menu asks of the window it is in.

The strip owns no documents, so it only names these; the window whose tabs
they are handles them.  *index* is the tab right-clicked, -1 for the current
one -- what a key bound to the command closes.
"""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command


@dataclass(frozen=True)
class CloseTab(Command):
    """Close one tab, asking first about an unsaved text."""

    title = "Close tab"
    index: int = -1


@dataclass(frozen=True)
class CloseAllTabs(Command):
    """Close every tab, asking about each unsaved text."""

    title = "Close all tabs"


@dataclass(frozen=True)
class CloseOtherTabs(Command):
    """Close every tab but one."""

    title = "Close other tabs"
    index: int = -1


__all__ = ["CloseAllTabs", "CloseOtherTabs", "CloseTab"]
