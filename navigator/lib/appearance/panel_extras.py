"""What plugins add to a file panel: a column in the detailed view, and marks
at the end of a name beside the git letter (``navigator-plugins`` skill).

**A column** is always shown while its plugin is loaded: *Columns Setup*
lists Navigator's own.  It is dropped first when the panel is too narrow, sorts
nothing, and its text is asked of ``text(entry)`` on the loop for every row
painted -- so it must be quick, and read what it needs from the entry or from
a cache its plugin fills on a thread.

**A decoration** is one cell a panel draws at the end of every name -- a
version-control letter, a sync state -- where ``mark(panel, entry)`` says what
and in what colour.  The cell is reserved while ``when(panel)`` is true, and drawn
in the stylesheet's ``Panel::git`` part with the class ``mark`` names (a class
Navigator's sheet has -- ``modified``, ``added``... -- or one of the plugin's own,
from a stylesheet it registered).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from navkit.reactive import reactive, untracked


class _Revision:
    """Changes whenever a column or decoration is added or taken away, so a
    panel's layout (a computed) follows: read ``REVISION.n`` where it matters."""

    n: int = reactive(0)


REVISION = _Revision()


def _changed() -> None:
    with untracked():
        REVISION.n += 1


@dataclass(frozen=True)
class PanelColumn:
    key: str
    #: The title, already in the user's language: the plugin translates.
    heading: str
    width: int
    #: ``text(entry) -> str`` for a ``DirEntry``.
    text: Callable[[Any], str]
    #: A sentence for the title's tooltip.
    description: str = ""
    owner: str = ""


@dataclass(frozen=True)
class Decoration:
    key: str
    #: ``mark(panel, entry) -> (character, class) | None``.
    mark: Callable[[Any, Any], tuple[str, str] | None]
    #: ``when(panel) -> bool``: whether this panel reserves its cell.
    when: Callable[[Any], bool]
    owner: str = ""


#: The plugins' columns, in the order registered.
COLUMNS: dict[str, PanelColumn] = {}
#: The plugins' decorations, in the order registered: the first is leftmost.
DECORATIONS: dict[str, Decoration] = {}


def register_column(key: str, heading: str, width: int, text: Callable[[Any], str], *,
                    description: str = "", owner: str = "") -> PanelColumn:
    """A column added.  *key* may not be one of Navigator's; ``ValueError``
    for one in use or a width under 1."""
    from navigator.widgets.manager.panel.painting import Painting

    if key in COLUMNS or key in Painting.DETAIL_COLUMNS or key == "name" or width < 1:
        raise ValueError(f"cannot add a panel column called {key!r} of width {width}")
    COLUMNS[key] = PanelColumn(key, heading, width, text, description, owner)
    _changed()
    return COLUMNS[key]


def unregister_column(key: str) -> None:
    if COLUMNS.pop(key, None) is not None:
        _changed()


def register_decoration(key: str, mark: Callable[[Any, Any], tuple[str, str] | None], *,
                        when: Callable[[Any], bool] | None = None, owner: str = "") -> Decoration:
    """A decoration added; ``ValueError`` for a key in use."""
    if key in DECORATIONS:
        raise ValueError(f"there is a panel decoration called {key!r} already")
    DECORATIONS[key] = Decoration(key, mark, when or (lambda panel: True), owner)
    _changed()
    return DECORATIONS[key]


def unregister_decoration(key: str) -> None:
    if DECORATIONS.pop(key, None) is not None:
        _changed()


def _report(error: BaseException, what: str, owner: str) -> None:
    from navkit.hooks import HOOKS

    HOOKS.report(error, f"{what} of {owner or 'unnamed'}")


def column_text(column: PanelColumn, entry: Any) -> str:
    """*column*'s text for *entry*; what the plugin raises is reported and a blank shown."""
    try:
        return str(column.text(entry))
    except Exception as error:
        _report(error, f"panel column {column.key}", column.owner)
        return ""


def active(panel: Any) -> list[Decoration]:
    """The decorations *panel* reserves a cell for now."""
    found = []
    for each in DECORATIONS.values():
        try:
            if each.when(panel):
                found.append(each)
        except Exception as error:
            _report(error, f"panel decoration {each.key}", each.owner)
    return found


def mark_of(each: Decoration, panel: Any, entry: Any) -> tuple[str, str] | None:
    """*each*'s mark for *entry*, or None for a blank."""
    try:
        found = each.mark(panel, entry)
    except Exception as error:
        _report(error, f"panel decoration {each.key}", each.owner)
        return None
    if not found or not found[0]:
        return None
    return found[0][0], found[1]
