"""What a plugin may show beside the editor's text: panes.

A departure, as the split preview that first had this place was: DOS
Navigator's editor window held its text and nothing else.  A **pane** is a
widget an ``EditWindow`` puts right of its text, a divider between them that
the mouse drags (a double click splits them evenly), up to the frame's column
-- one pane at a time, the window's :attr:`~EditWindow.pane` naming it and
:attr:`~EditWindow.pane_width` its width, both kept in the edit history and
on a saved desktop.

Registered here (``Host.register_editor_pane``, or :func:`register_pane`)
with:

- ``make(window)``: the widget, made the first time the window shows it and
  kept while the window lives (it reads ``window.editor``; ``window.pane ==
  name`` says whether it is shown);
- ``refusal(editor)``: why the pane cannot be shown beside *editor*'s text
  now, translated, or "" when it can -- the toggle's greyed reason, and the
  pane put away when a Save as gives the text a name it does not take;
- *replaces*: an older name a saved record may carry for it (the split
  preview's ``preview`` switch from before panes).

The window's toggle is :meth:`EditWindow.toggle_pane`; the command that calls
it is the registrant's own.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True, eq=False)
class EditorPane:
    """One kind of pane (see the module's documentation)."""

    name: str
    make: Callable[[Any], Any]
    refusal: Callable[[Any], str]
    replaces: str = ""
    owner: str = ""


#: The panes registered, by name.
PANES: dict[str, EditorPane] = {}


def register_pane(name: str, make: Callable[[Any], Any], *, refusal: Callable[[Any], str] | None = None,
                  replaces: str = "", owner: str = "") -> EditorPane:
    """*name* a pane an editor window can show (see the module's documentation)."""
    if name in PANES:
        taken = PANES[name].owner
        raise ValueError(f"an editor pane {name!r} is registered already" + (f" by {taken}" if taken else ""))
    found = PANES[name] = EditorPane(name, make, refusal or (lambda editor: ""), replaces, owner)
    return found


def unregister_pane(name: str) -> None:
    """*name* no longer a pane a window offers; a window showing it keeps it."""
    PANES.pop(name, None)


def pane_named(name: str | None) -> EditorPane | None:
    """The pane called *name* -- or the one that *replaces* that name -- or None."""
    if not name:
        return None
    found = PANES.get(name)
    if found is not None:
        return found
    return next((pane for pane in PANES.values() if pane.replaces == name), None)


def refusal(name: str, editor: Any) -> str:
    """Why pane *name* cannot be shown beside *editor*'s text now, or "" when
    it can -- its own answer; "" for a pane not there, which is never shown."""
    from navkit.hooks import HOOKS

    pane = pane_named(name)
    if pane is None:
        return ""  # nothing to show, and nothing to say: no command asks for it
    try:
        return pane.refusal(editor) or ""
    except Exception as error:
        HOOKS.report(error, f"editor pane {pane.name} ({pane.owner or 'Navigator'}): refusal")
        return pane.owner or "?"


__all__ = ["EditorPane", "PANES", "pane_named", "refusal", "register_pane", "unregister_pane"]
