"""File View History and File Edit History: what a viewer or editor is left as.

DOS Navigator remembered, per file, the window a viewer or an editor was closed
in and how it was left -- the position, the mode, the switches -- and put it all
back the next time that file was opened, from F3/F4 or from the *File View
History* (Alt+PgDn) and *File Edit History* (Alt+PgUp) lists
(``HISTRIES.PAS``, ``TDNApplication.ViewFile``/``EditFile`` in
``DNUTIL.PAS``).  The records are the ``ViewRecord`` and ``EditRecord`` models;
the windows say what goes in one and what comes out (``remember_history``,
``recall_history``), and this module holds what the two have in common: the
window's rectangle, and opening one.

Both are gated, as they were, on Options > Configuration > Interface's
*Track viewing history* and *Track editing history* (``ouiTrackViewers``,
``ouiTrackEditors``): off, nothing is written, nothing is restored, and the
lists say to turn the option on.

A record is written when a window opens on a file that has none -- so the file
is listed straight away, as ``StoreViewInfo(W)`` did after ``Init`` -- and
again when it closes, by any route: Esc, the close icon, Close all, and Alt+X,
whose ``cmQuit`` went through every window's ``Valid`` the way ``cmClose`` did.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navkit.i18n import tr

from navigator.settings import SETTINGS

#: ``MinWinSize``: a rectangle smaller than this, once scaled, is not used.
MIN_WIDTH, MIN_HEIGHT = 16, 6

#: DN's ``TempBounds`` and ``LastEditDeskSize``: the last rectangle an editor
#: window that was neither SmartPad nor modal had (``TEditWindow.ChangeBounds``,
#: ``MICROED.PAS:483``), :func:`window_values`' shape, or None before any.  A
#: plain value the windows write as they move; kept in the ``window_bounds``
#: table between runs (:func:`load_edit_bounds`, :func:`save_edit_bounds`), as DN
#: kept it in its configuration.
LAST_EDIT: dict[str, Any] | None = None


def remember_edit_bounds(window: Any) -> None:
    """``ChangeBounds``: *window*'s rectangle is the next new editor's."""
    global LAST_EDIT
    LAST_EDIT = window_values(window)


def place_last_edit(window: Any, bounds: dict[str, Any] | None) -> None:
    """*Store editor position*: a new editor where the last one was, scaled to the
    desktop (``AdjustToDesktopSize``) -- ``EditFile``'s ``R := TempBounds``; with
    none yet it stays as it opened, the whole desktop.  *bounds* is
    :data:`LAST_EDIT` as it was before *window* opened: mounting, the window
    records its own first rectangle there."""
    from types import SimpleNamespace

    if bounds is not None:
        place_window(window, SimpleNamespace(**bounds))


def load_edit_bounds() -> None:
    """The last editor rectangle, back from the database at the start."""
    from navigator.models.window_bounds import WindowBounds

    global LAST_EDIT
    row = WindowBounds.get(kind="editor")
    LAST_EDIT = None if row is None else {
        name: getattr(row, name)
        for name in ("zoomed", "x", "y", "width", "height", "desk_width", "desk_height")
    }


def save_edit_bounds() -> None:
    """The last editor rectangle, into the database on the way out."""
    from navigator.models.window_bounds import WindowBounds

    if LAST_EDIT is not None:
        WindowBounds.upsert(kind="editor", **LAST_EDIT)


def window_values(window: Any) -> dict[str, Any]:
    """The record's window columns: ``fOrigin``, ``fSize`` and ``fDeskSize``.

    A zoomed window is recorded as zoomed with the rectangle a zoom set aside,
    so that coming back zoomed still has somewhere to unzoom to.
    """
    desktop = window.parent
    rectangle = (window.x, window.y, window.width, window.height)
    if window.zoomed:
        rectangle = window._restore or (0, 0, 0, 0)
    x, y, width, height = rectangle
    return {
        "zoomed": bool(window.zoomed),
        "x": x,
        "y": y,
        "width": width,
        "height": height,
        "desk_width": desktop.width if desktop is not None else 0,
        "desk_height": desktop.height if desktop is not None else 0,
    }


def scaled(record: Any, width: int, height: int) -> tuple[int, int, int, int] | None:
    """``AdjustToDesktopSize``: the recorded rectangle on a desktop *width* x *height*.

    Scaled by how the desktop has changed size since, or ``None`` where what
    is left would be off the desktop or smaller than a window may be -- for
    which DN took the whole desktop.
    """
    if record.width <= 0 or record.height <= 0:
        return None
    ax, ay = record.x, record.y
    bx, by = record.x + record.width, record.y + record.height
    old_w = record.desk_width or width
    old_h = record.desk_height or height
    if (old_w, old_h) != (width, height):
        kx, ky = width / old_w, height / old_h
        ax, bx = int(ax * kx), int(bx * kx)
        ay, by = int(ay * ky), int(by * ky)
    if (
        ax >= width or bx < 0 or ay >= height or by < 0
        or bx - ax < MIN_WIDTH or by - ay < MIN_HEIGHT
    ):
        return None
    return ax, ay, bx - ax, by - ay


def place_window(window: Any, record: Any) -> None:
    """Put *window*, already on its desktop, where *record* says it was."""
    desktop = window.parent
    if desktop is None:
        return
    rectangle = scaled(record, desktop.width, desktop.height)
    if record.zoomed:
        # Zoomed first: zooming sets aside the rectangle the window has now,
        # which is not the one recorded to unzoom to.
        if not window.zoomed:
            window.toggle_zoom()
        window._restore = rectangle
        return
    if rectangle is None:
        if not window.zoomed:
            window.toggle_zoom()
        return
    window.locate(*rectangle)
    window.layout(desktop.width, desktop.height)


async def open_viewer(desktop: Any, path: Path | str, mode: str | None = None) -> Any:
    """A viewer on *path*, opened on *desktop* and put back as it was left.

    *mode* is File > View > As Text / As Hex's: asked for, it wins over the
    record's.  The file is opened on a thread -- a file on a dead mount, or
    one of ``/proc``'s read whole, does not stop the screen -- under *Reading
    file* if it takes a while.  None if that was cancelled.  Raises
    ``OSError`` before anything is opened.
    """
    from navigator.lib.system.progress import SLOW_PROGRESS_DELAY, run_with_progress
    from navigator.lib.viewer import ViewSource
    from navigator.widgets.editor.loading import FileJob, progress_box, refresh_box
    from navigator.widgets.viewer.file_window import FileWindow

    job = FileJob()
    source = await run_with_progress(
        desktop.application, lambda: ViewSource(path), job,
        lambda: progress_box(job, tr("Reading file")), refresh_box(job),
        delay=SLOW_PROGRESS_DELAY,
    )
    if job.stopped:
        source.close()
        return None
    window = FileWindow(path, mode=mode, source=source)
    desktop.open(window)
    window.recall_history(keep_mode=mode is not None)
    return window


#: The files an editor is being opened on, per desktop: pressed twice while a
#: large file is still being read, F4 opens it once.
_opening: set[tuple[int, str]] = set()


async def open_editor(desktop: Any, path: Path | str, *, new: bool = False, as_root: bool = False) -> Any:
    """An editor on *path*, opened on *desktop* and put back as it was left.

    The file is read on a thread, under *Reading file* if it takes a while
    (``navigator.widgets.editor.loading``).  Returns the window, or None if
    the read was cancelled, the file would not fit in memory -- said already
    -- or the same file is already being opened.  Raises ``OSError`` before
    anything is opened.  *as_root* reads it through the root helper (F2 then
    asks again, as a save refused permission does).
    """
    from navigator.widgets.editor.edit_window import EditWindow
    from navigator.widgets.editor.loading import load_document

    key = (id(desktop), str(path))
    if key in _opening:
        return None
    _opening.add(key)
    try:
        document = await load_document(desktop.application, path, new=new, as_root=as_root)
    finally:
        _opening.discard(key)
    if document is None:
        return None
    # Opened and focused in the same step that follows the read: nothing the
    # user did meanwhile is undone by a window jumping up later.
    window = EditWindow(path, document=document, new=new)
    last = LAST_EDIT
    desktop.open(window)
    if SETTINGS.interface.store_editor_position and not window.smartpad:
        place_last_edit(window, last)
    window.recall_history()
    return window


def remember_windows(desktop: Any) -> None:
    """Record every viewer and editor still open: Alt+X's ``Valid(cmQuit)``.

    A project's window (File > Projects) records its project too -- every
    tab's place, the shown one's as it is now: its record is otherwise
    written only when a tab opens, closes or moves, and quitting left every
    place since then behind."""
    for window in desktop.windows():
        remember = getattr(window, "remember_history", None)
        if remember is not None:
            remember()
        project = getattr(window, "remember_project", None)
        if project is not None:
            project()
