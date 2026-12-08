"""The pages plugins add to Options > Settings (``navigator-plugins`` skill).

Here rather than in ``settings_dialog``: that module is a component's
hand-written half, whose generated ``.pyi`` carries its class alone -- a
function beside it would be invisible to a type checker -- and a plugin should
not have to import the dialog to say it has a page.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class AddedPage:
    """A page a plugin adds after Navigator's: ``make()`` builds it each time
    the dialog opens -- a widget with a ``title`` (its tab's caption) and an
    ``accept()`` answering its sections' values, as a
    :class:`~navigator.widgets.setup.settings_page.SettingsPage` does -- and
    *sections* are the ``navigator.ini`` sections it answers for, one (``accept()``
    gives its values) or several (``accept()`` gives them by section name)."""

    id: str
    make: Callable[[], Any]
    sections: tuple[str, ...]
    owner: str = ""


#: The plugins' pages, by id, in the order added.
ADDED_PAGES: dict[str, AddedPage] = {}


def register_page(id: str, make: Callable[[], Any], sections: tuple[str, ...] | list[str], *,
                  owner: str = "") -> AddedPage:
    """A page for Options > Settings (:class:`AddedPage`), opened by
    ``Shell.settings(tab=id)`` too.  ``ValueError`` for an id in use or no
    sections.  Taken back by :func:`unregister_page`."""
    if id in _dialog_module().PAGES or id in ADDED_PAGES or not id.isidentifier():
        raise ValueError(f"{id!r} cannot be a settings page's id")
    if not sections:
        raise ValueError(f"settings page {id!r} answers for no section")
    ADDED_PAGES[id] = AddedPage(id, make, tuple(sections), owner)
    return ADDED_PAGES[id]


def unregister_page(id: str) -> None:
    """Take the page *id* off the dialog's pages; nothing when no page has it."""
    ADDED_PAGES.pop(id, None)


def all_sections() -> tuple[str, ...]:
    """Every section the dialog answers for -- Navigator's pages' and the
    plugins' pages' -- which is what its OK may save."""
    sections = _dialog_module().SECTIONS
    return tuple(dict.fromkeys([*sections, *(name for page in ADDED_PAGES.values() for name in page.sections)]))


def _dialog_module() -> Any:
    """``settings_dialog``'s module, imported when first asked (it imports
    this one) and typed ``Any``: its generated stub carries the dialog class
    alone, not ``PAGES`` and ``SECTIONS`` beside it."""
    import importlib

    return importlib.import_module("navigator.widgets.setup.settings_dialog.settings_dialog")


def report(error: BaseException, page: AddedPage, what: str) -> None:
    """What a plugin's page raised, reported (``errors.log``)."""
    from navkit.hooks import HOOKS

    HOOKS.report(error, f"settings page {page.id} of {page.owner or 'unnamed'}: {what}")
