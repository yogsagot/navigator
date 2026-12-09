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
in the stylesheet's ``Panel::mark`` part with the class ``mark`` names (a class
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
    """A plugin's column in the detailed view (:func:`register_column`): its key, title, width and what it
    shows for an entry."""

    key: str
    #: The title, already in the user's language: the plugin translates.
    heading: str
    width: int
    #: ``text(entry) -> str`` for a ``DirEntry``.
    text: Callable[[Any], str]
    #: A sentence for the title's tooltip.
    description: str = ""
    owner: str = ""
    #: Shown until the user unticks it in *Columns Setup*; False, hidden until ticked.
    default: bool = True
    #: Its line in *Columns Setup*, with its ``~hotkey~``; the heading when not given.
    caption: str = ""


def column_shown(column: PanelColumn, wanted: frozenset[str] | set[str]) -> bool:
    """Whether *column* is shown by a panel whose column set is *wanted*: ticked
    (its key there), or shown by default and not unticked (``-key`` there).
    Both are kept in the same set as Navigator's own column names, so the
    desktop and each directory's settings keep them -- also while the plugin is
    not loaded."""
    return column.key in wanted or (column.default and f"-{column.key}" not in wanted)


def column_choice(column: PanelColumn, ticked: bool) -> set[str]:
    """What a panel's column set holds for *column* ticked or not: its key, its
    ``-key``, or nothing (its default)."""
    if ticked:
        return set() if column.default else {column.key}
    return {f"-{column.key}"} if column.default else set()


@dataclass(frozen=True)
class Decoration:
    """A plugin's mark at the end of every name (:func:`register_decoration`): what it draws, and for which
    panels."""

    key: str
    #: ``mark(panel, entry) -> (character, class) | None``.
    mark: Callable[[Any, Any], tuple[str, str] | None]
    #: ``when(panel) -> bool``: whether this panel reserves its cell.
    when: Callable[[Any], bool]
    owner: str = ""


@dataclass(frozen=True)
class PanelTitle:
    """A plugin's piece of the panel title and lines of its tooltip (:func:`register_title`): git's branch."""

    key: str
    #: ``text(panel) -> str``: what follows the path, ``""`` for nothing here.  Short: it is dropped before the
    #: path would be cut too far to keep it.
    text: Callable[[Any], str]
    #: ``tooltip(panel) -> list[str]``: lines added to the title's tooltip, or None for none.
    tooltip: Callable[[Any], list[str]] | None = None
    owner: str = ""


#: The plugins' columns, in the order registered.
COLUMNS: dict[str, PanelColumn] = {}
#: The plugins' pieces of the panel title, in the order registered.
TITLES: dict[str, PanelTitle] = {}
#: The plugins' decorations, in the order registered: the first is leftmost.
DECORATIONS: dict[str, Decoration] = {}


def register_column(key: str, heading: str, width: int, text: Callable[[Any], str], *,
                    description: str = "", owner: str = "", default: bool = True,
                    caption: str = "") -> PanelColumn:
    """A column added.  *key* may not be one of Navigator's; ``ValueError``
    for one in use or a width under 1."""
    from navigator.widgets.manager.panel.painting import Painting

    if key in COLUMNS or key in Painting.DETAIL_COLUMNS or key == "name" or width < 1:
        raise ValueError(f"cannot add a panel column called {key!r} of width {width}")
    COLUMNS[key] = PanelColumn(key, heading, width, text, description, owner, default, caption)
    _changed()
    return COLUMNS[key]


def unregister_column(key: str) -> None:
    """Take back the column *key*, if there is one; the panels lay themselves out again."""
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
    """Take back the decoration *key*, if there is one; the panels lay themselves out again."""
    if DECORATIONS.pop(key, None) is not None:
        _changed()


def register_title(key: str, text: Callable[[Any], str], *, tooltip: Callable[[Any], list[str]] | None = None,
                   owner: str = "") -> PanelTitle:
    """A piece of the panel title added; ``ValueError`` for a key in use."""
    if key in TITLES:
        raise ValueError(f"there is a panel title piece called {key!r} already")
    TITLES[key] = PanelTitle(key, text, tooltip, owner)
    _changed()
    return TITLES[key]


def unregister_title(key: str) -> None:
    """Take back the title piece *key*, if there is one; the panels paint again."""
    if TITLES.pop(key, None) is not None:
        _changed()


def title_texts(panel: Any) -> list[str]:
    """What the plugins put after *panel*'s path, in the order registered, blanks left out; what one raises is
    reported and left out."""
    _ = REVISION.n  # read for the dependency: one is added, taken away or asks for a repaint
    found = []
    for each in TITLES.values():
        try:
            text = str(each.text(panel) or "")
        except Exception as error:
            _report(error, f"panel title {each.key}", each.owner)
            continue
        if text:
            found.append(text)
    return found


def title_tooltips(panel: Any) -> list[str]:
    """The lines the plugins add to *panel*'s title tooltip."""
    found: list[str] = []
    for each in TITLES.values():
        if each.tooltip is None:
            continue
        try:
            found.extend(str(line) for line in each.tooltip(panel) or [])
        except Exception as error:
            _report(error, f"panel title {each.key}", each.owner)
    return found


# -- sorting by what a plugin knows -----------------------------------------------------------


@dataclass(frozen=True)
class PanelSort:
    """An order a panel can be sorted in (Alt+B, a column's title): *key(entry)*
    gives each entry's value, None sorting last and names breaking ties."""

    mode: str
    #: Its line in the Alt+B box, in the user's language: the plugin translates.
    caption: str
    key: Callable[[Any], Any]
    #: The plugin column whose title sorts by it, or "".
    column: str = ""
    owner: str = ""


#: The plugins' orders, by mode.
SORTS: dict[str, PanelSort] = {}

#: What every plugin's mode begins with (``Host.own``): a panel keeps such a
#: mode while its plugin is not loaded -- listed by name meanwhile -- so the
#: order is back with the plugin.
PLUGIN_PREFIX = "plugin_"


def register_sort(mode: str, caption: str, key: Callable[[Any], Any], *, column: str = "",
                  owner: str = "") -> PanelSort:
    """An order added; ``ValueError`` for a mode in use or one of Navigator's."""
    from navigator.widgets.manager.panel.helpers import SORT_MODES

    if mode in SORTS or mode in SORT_MODES or not mode:
        raise ValueError(f"there is a sort mode called {mode!r} already")
    SORTS[mode] = PanelSort(mode, caption, key, column, owner)
    _changed()
    return SORTS[mode]


def unregister_sort(mode: str) -> None:
    """Take back the order *mode*, if there is one."""
    if SORTS.pop(mode, None) is not None:
        _changed()


def known_sort(mode: str) -> bool:
    """Whether a panel may be sorted by *mode*: one of Navigator's, a plugin's,
    or a plugin's not loaded now (``plugin_…``), kept for when it is."""
    from navigator.widgets.manager.panel.helpers import SORT_MODES

    return mode in SORT_MODES or mode in SORTS or mode.startswith(PLUGIN_PREFIX)


def sorts_for_column(column: str) -> tuple[str, ...]:
    """The plugin orders a click on *column*'s title steps through."""
    return tuple(sort.mode for sort in SORTS.values() if sort.column == column)


def sort_value(sort: PanelSort, entry: Any) -> tuple[bool, Any]:
    """*entry*'s value under *sort*, as a key that puts None last; what the
    plugin raises is reported and counts as None."""
    try:
        value = sort.key(entry)
    except Exception as error:
        _report(error, f"panel sort {sort.mode}", sort.owner)
        value = None
    return (value is None, value if value is not None else 0)


# -- what a plugin knows of each entry ------------------------------------------------------------


@dataclass(frozen=True)
class Annotator:
    """``annotate(location, entries)``, run on the thread that read the
    directory, after the read: it puts what it knows into ``entry.extra``
    (a dict, made when first needed) for its columns and orders to read."""

    key: str
    annotate: Callable[[Any, list[Any]], None]
    owner: str = ""
    #: The columns and orders (their keys) its data is for: when given, it
    #: runs only for a panel showing one of the columns or sorted by one of
    #: the orders -- an annotator that opens each file (a picture's EXIF)
    #: costs nothing where nobody looks.  Empty: it always runs.
    needs: tuple[str, ...] = ()

    def wanted(self, columns: frozenset[str] | set[str] | None, sort: str | None) -> bool:
        """Whether a panel showing *columns*, sorted by *sort*, wants this
        annotator's data; None for either means not known, so wanted."""
        if not self.needs or columns is None:
            return True
        for need in self.needs:
            if need == sort:
                return True
            column = COLUMNS.get(need)
            if column is not None and column_shown(column, columns):
                return True
        return False


def wants_columns() -> bool:
    """Whether an annotator runs only for some columns or orders: a panel then
    reads again when its columns change, so a column just ticked gets its data."""
    return any(each.needs for each in ANNOTATORS.values())


#: The plugins' annotators, in the order registered.
ANNOTATORS: dict[str, Annotator] = {}


def register_annotator(key: str, annotate: Callable[[Any, list[Any]], None], *, owner: str = "",
                       needs: tuple[str, ...] | list[str] = ()) -> Annotator:
    """An annotator added; ``ValueError`` for a key in use.  *needs*: see :attr:`Annotator.needs`."""
    if key in ANNOTATORS:
        raise ValueError(f"there is a panel annotator called {key!r} already")
    ANNOTATORS[key] = Annotator(key, annotate, owner, tuple(needs))
    _changed()
    return ANNOTATORS[key]


def unregister_annotator(key: str) -> None:
    """Take back the annotator *key*, if there is one."""
    if ANNOTATORS.pop(key, None) is not None:
        _changed()


def annotate(location: Any, entries: list[Any], *, columns: frozenset[str] | set[str] | None = None,
             sort: str | None = None) -> None:
    """Every annotator over *entries*, read at *location* -- on the reading
    thread -- that a panel showing *columns*, sorted by *sort*, wants
    (:meth:`Annotator.wanted`; None: every one).  One that raises is
    reported, and the others still run."""
    for each in list(ANNOTATORS.values()):
        if not each.wanted(columns, sort):
            continue
        try:
            each.annotate(location, entries)
        except Exception as error:
            _report(error, f"panel annotator {each.key}", each.owner)


def request_repaint() -> None:
    """Every panel painted again: what a plugin calls when data it keeps
    itself (filled on a thread of its own, as git's status is) has changed.
    From the loop."""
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
    """The decorations *panel* reserves a cell for now: none in a panel whose ``shows_marks`` is false (a Miller
    column, too narrow to give them a cell each)."""
    if not getattr(panel, "shows_marks", True):
        return []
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
