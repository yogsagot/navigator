"""What *Settings* opens on and what OK means: every section's new values."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from navkit.reactive import bind, unbind
from navkit.widget import Widget
from navkit.events import Event
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

from navigator.settings import SETTINGS

#: Each page by its id, and the ``navigator.ini`` sections it answers for.
#: One section's page answers its values; *Editor/Viewer*'s answers two,
#: by section name, and so does *Communications*, whose *Desktop
#: integration* is ``[system] desktop_vfs`` (System Setup has no room left):
#: two pages' values for one section are merged.
PAGES: dict[str, tuple[str, ...]] = {
    "system": ("system",),
    "startup": ("startup",),
    "interface": ("interface", "appearance"),
    "confirmations": ("confirmations",),
    "savers": ("savers",),
    "country": ("country",),
    "editor_viewer": ("editor", "viewer"),
    "viewer_types": ("viewer",),
    "file_manager": ("file_manager",),
    "drive_info": ("drive_info",),
    "panel_defaults": ("panel_defaults",),
    "column_defaults": ("column_defaults",),
    "highlight_groups": ("highlight_groups",),
    "remote": ("remote", "system"),
    "tools": ("encryption", "processes", "services", "monitor"),
}

#: The dialog's width with its tabs down the left.
LEFT_WIDTH = 80

#: The dialog's height with simple tabs: their rule is a page's first row,
#: as the boxed tabs' baseline is, a row nearer the top, so a page keeps its rows.
SIMPLE_HEIGHT = 23

#: Every section the dialog answers for, in page order.
SECTIONS: tuple[str, ...] = tuple(dict.fromkeys(name for names in PAGES.values() for name in names))


@dataclass(frozen=True)
class AddedPage:
    """A page a plugin adds after Navigator's: ``make()`` builds it each time
    the dialog opens -- a widget with a ``title`` (its tab's caption) and an
    ``accept()`` answering its sections' values, as a
    :class:`~navigator.widgets.setup.settings_page.SettingsPage` does -- and
    *sections* are the ``navigator.ini`` sections it answers for, one (``accept()``
    gives its values) or several (``accept()`` gives them by section name)."""

    id: str
    make: Callable[[], Widget]
    sections: tuple[str, ...]
    owner: str = ""


#: The plugins' pages, by id, in the order added.
ADDED_PAGES: dict[str, AddedPage] = {}


def register_page(id: str, make: Callable[[], Widget], sections: tuple[str, ...] | list[str], *,
                  owner: str = "") -> AddedPage:
    """A page for Options > Settings (:class:`AddedPage`), opened by
    ``Shell.settings(tab=id)`` too.  ``ValueError`` for an id in use or no
    sections.  Taken back by :func:`unregister_page`."""
    if id in PAGES or id in ADDED_PAGES or not id.isidentifier():
        raise ValueError(f"{id!r} cannot be a settings page's id")
    if not sections:
        raise ValueError(f"settings page {id!r} answers for no section")
    ADDED_PAGES[id] = AddedPage(id, make, tuple(sections), owner)
    return ADDED_PAGES[id]


def unregister_page(id: str) -> None:
    ADDED_PAGES.pop(id, None)


def all_sections() -> tuple[str, ...]:
    """:data:`SECTIONS` and the plugins' pages' sections: what OK may save."""
    return tuple(dict.fromkeys([*SECTIONS, *(name for page in ADDED_PAGES.values() for name in page.sections)]))


def _report(error: BaseException, page: AddedPage, what: str) -> None:
    from navkit.hooks import HOOKS

    HOOKS.report(error, f"settings page {page.id} of {page.owner or 'unnamed'}: {what}")


class SettingsDialog(Dialog):
    """Every setup page, opened on the one named by *tab*."""

    def __init__(self, tab: str = "system", side: str | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        # Read as it opens: Interface's choice applies the next time.  Down
        # the left, four columns wider -- a whole 80-column screen -- so a
        # page keeps the width it was laid out in beside the column of tabs.
        self.tabs.side = side or SETTINGS.interface.settings_tabs
        # OK and Cancel a row lower than a dialog's, their shadow on the row
        # above the frame, so a page's last line keeps a blank one under it.
        self.row.pin_edges(bottom=1)
        if self.tabs.side == "left":
            self.modal_width = LEFT_WIDTH
            self._buttons_under_pages()
        elif self.tabs.side == "simple":
            self.modal_height = SIMPLE_HEIGHT
        #: The plugins' pages, after Navigator's; one that cannot be built is
        #: reported and left out.
        self._added: dict[str, Widget] = {}
        for added in list(ADDED_PAGES.values()):
            try:
                page = added.make()
            except Exception as error:
                _report(error, added, "building it")
                continue
            self._added[added.id] = page
            self.tabs.add(page)
        self.tabs.select(self.tabs.index_of(self.page(tab)))

    def _buttons_under_pages(self) -> None:
        """OK and Cancel centred under the pages rather than the whole box,
        which down the left begins past the column of tabs and its rule.  The
        column follows its captions, and so does this, through a language
        change."""
        tabs, row = self.tabs, self.row
        unbind(row, Widget.x)
        unbind(row, Widget.width)
        row.x = bind(lambda r: tabs.x + tabs.column + 1)
        row.width = bind(lambda r: max(0, tabs.x + tabs.width - r.x))

    async def show_info(self, event: Event) -> None:
        """``Dialog``'s own Help button: ``cmHelp``, asked as F1 asks it, so
        the page in front's help (``help_topic`` in the markup)."""
        app = self.application
        if app is not None:
            await app.run_command(Help(), start=self)

    def page(self, tab: str) -> Widget:
        if tab in self._added:
            return self._added[tab]
        if tab not in PAGES:
            raise KeyError(f"no settings page {tab!r}; there are {', '.join([*PAGES, *self._added])}")
        return getattr(self, tab)

    def accept(self) -> dict[str, dict[str, Any]]:
        answer: dict[str, dict[str, Any]] = {}
        pages = [(tab, sections, None) for tab, sections in PAGES.items()]
        pages += [(tab, ADDED_PAGES[tab].sections, ADDED_PAGES[tab]) for tab in self._added if tab in ADDED_PAGES]
        for tab, sections, added in pages:
            try:
                values = self.page(tab).accept()
            except Exception as error:
                if added is None:
                    raise
                # A plugin's page that cannot answer costs its own values.
                _report(error, added, "reading its values")
                continue
            for name, section in (values if len(sections) > 1 else {sections[0]: values}).items():
                answer.setdefault(name, {}).update(section)
        return answer
