"""The layer windows live on: their z-order, and which one is active.

Turbo Vision's ``TDeskTop``, less the background: **a desktop paints
nothing**, so whatever is behind it -- in Navigator, the console -- shows
between the windows, and a click on bare background falls through to it,
because nothing here claims one.

**The z-order is the order of the children**, which navkit already paints
forwards and hit-tests backwards; bringing a window forward is
:meth:`~navkit.widget.Widget.raise_child`, a reorder and never a re-add, so
the window stays mounted and keeps its keyboard.  :attr:`active_window`
exists because the children list is not reactive -- it is the top window,
and the one thing every window's ``:active`` state reads.

**The focus travels with the activation, in the same call.**  Each window
remembers what had the keyboard when it went to the back and gets it again
when it comes forward.  Done here rather than from an effect for the reason
``toggle_console`` gives: an effect runs after the whole batch, and a key
arriving in the same batch as the click would be routed by a focus that had
not moved yet.

**Tile and Cascade are DOS Navigator's own arithmetic**, ported from
``TDesktop.Tile`` and ``TDesktop.Cascade`` in ``DNAPP.PAS`` rather than
invented: they arrange every ``tileable`` window (all of them unless one
opts out -- a deliberate departure from ``ofTileable``'s opt-in), count
the bottom one first, and leave the z-order alone.

A desktop never holds a modal.  A modal is overlaid on the application's
root, which is a level above this, so no window can be raised past one.
"""

from __future__ import annotations

import math
from typing import Any

from navkit.commands import Command
from navkit.events import Event
from navkit.hooks import HOOKS
from navkit.i18n import tr
from navkit.reactive import effect, reactive, untracked
from navkit.widget import Widget

from navml.commands import (
    CascadeWindows,
    CloseAllWindows,
    CloseWindow,
    NextWindow,
    PreviousWindow,
    SelectWindow,
    SizeMoveWindow,
    TileWindows,
    WindowManager,
    ZoomWindow,
)
from navml import hooks as _hooks  # noqa: F401 -- declares window.opened / window.closed
from navml.widgets.window import Window


class OpenedEvent(Event):
    """A window was opened on a desktop.

    Whoever can hide the desktop listens for it, so that a window opened while
    the desktop is out of sight is brought into view by being opened -- not by
    every command that opens one remembering to.
    """


class EmptiedEvent(Event):
    """The last window on a desktop was closed."""


def _most_equal_divisors(n: int, favor_y: bool) -> tuple[int, int]:
    """Columns and rows for *n* tiles: ``MostEqualDivisors``, favouring rows."""
    i = math.isqrt(n)
    if n % i and n % (i + 1) == 0:
        i += 1
    i = max(i, n // i)
    return (n // i, i) if favor_y else (i, n // i)


def _divider(lo: int, hi: int, num: int, pos: int) -> int:
    """Where the *pos*-th of *num* equal parts of *lo*..*hi* starts: ``DividerLoc``."""
    return (hi - lo) * pos // num + lo


class Desktop(Widget):
    """The layer windows live on."""

    emits = (OpenedEvent, EmptiedEvent)

    #: The window keys, checked against DOS Navigator's own *Window* menu
    #: (``dlgMainMenu`` in ``DN.DNR``): Size/Move Ctrl-F5, Zoom Alt-Z, Close
    #: Ctrl-F4.  Its menu gives Next and Previous as Alt-Tab and Ctrl-Tab,
    #: which a terminal cannot deliver -- the window manager takes the one, and
    #: the other arrives as a plain Tab -- so they take the keys its status
    #: lines bind ``cmNext`` and ``cmPrev`` to everywhere, F9 and Shift-F9.
    #: That leaves Ctrl-F6 for DOS Navigator's Calculator.  Alt-0 is the same
    #: menu's *List*, ``cmWindowManager``.  Tile, Cascade and Close all have no
    #: key, because the original gave them none.  Win+1 .. Win+9 bring a
    #: window forward by its number and Win+0 is the list again: an addition,
    #: and a terminal speaking the kitty protocol is the only kind that sends
    #: them, so Alt+Shift+F1 .. F9 do the same everywhere else (a VTE terminal
    #: drops Super, and keeps Alt+digit for its tabs).  Consulted after the
    #: active window's own children, because this desktop is further from the
    #: focus than they are.
    keys = {
        "ctrl+f5": SizeMoveWindow,
        "alt+z": ZoomWindow,
        "f9": NextWindow,
        "shift+f9": PreviousWindow,
        "ctrl+f4": CloseWindow,
        "alt+0": WindowManager,
        **{f"super+{n}": SelectWindow(number=n) for n in range(1, 10)},
        **{f"alt+shift+f{n}": SelectWindow(number=n) for n in range(1, 10)},
        "super+0": WindowManager,
    }

    #: The top window, which has the keyboard.  None on an empty desktop.
    active_window: Any = reactive(None)

    #: The windows on the desktop, in the order they came, for whatever
    #: shows them all -- the children list is not reactive.  Replaced
    #: whenever one opens or closes; raising one leaves it alone.
    open_windows: Any = reactive(())

    def mounted(self) -> None:
        super().mounted()
        # A desktop's size is bound by whoever placed it, so a resize reaches
        # it as a changed value rather than as a ``layout()`` call -- a markup
        # parent does not cascade.  Every window is re-fitted from here: the
        # zoomed ones fill the new size, the others are pulled back onto it.
        effect(self, Desktop._fit_windows)
        for window in self.windows():
            self._number(window)
        self._list_windows()
        if self.active_window is not None:
            self.activate(self.active_window)

    def _fit_windows(self) -> None:
        width, height = self.width, self.height
        with untracked():
            for window in self.windows():
                window.layout(width, height)

    def windows(self) -> list[Window]:
        """The windows on this desktop, bottom to top."""
        return [child for child in self.children if isinstance(child, Window)]

    def window_numbered(self, number: int) -> Window | None:
        """The window whose :attr:`~Window.number` is *number*, if one is."""
        if number < 1:
            return None
        return next((w for w in self.windows() if w.number == number), None)

    def _number(self, window: Window) -> None:
        """Give *window* the lowest number from 1 to 9 nobody holds, or none."""
        if window.number:
            return
        taken = {w.number for w in self.windows() if w is not window}
        window.number = next((n for n in range(1, 10) if n not in taken), 0)

    def _renumber(self) -> None:
        """Close the gap a closed window left: 1 .. 9 again, in the same order.

        A departure from Turbo Vision, whose ``TWindow.Number`` stays put
        until the window closes, so closing 2 of three left 1 and 3: with the
        window strip on show the gap read as a fault.  The numbered windows
        keep their order, and one that had none -- a tenth -- takes a number
        freed at the end.
        """
        numbered = sorted((w for w in self.open_windows if w.number), key=lambda w: w.number)
        rest = [w for w in self.open_windows if not w.number]
        for n, window in enumerate((*numbered, *rest), start=1):
            window.number = n if n < 10 else 0

    def _list_windows(self) -> None:
        kept = [w for w in self.open_windows if w in self.children]
        self.open_windows = (*kept, *(w for w in self.windows() if w not in kept))

    # -- opening, raising, closing -------------------------------------------

    def open(self, window: Window) -> Window:
        """Put *window* on top of the others and give it the keyboard.

        Raises :class:`OpenedEvent` once the application is running -- a
        window opened while the tree is being built has nothing to announce.
        """
        self.add(window)
        self._number(window)
        self._list_windows()
        if self.is_mounted:
            window.layout(self.width, self.height)
        self.activate(window)
        app = self.application
        if app is not None and app.is_running:
            self.spawn(self.emit(OpenedEvent()))
        HOOKS.fire("window.opened", window=window, desktop=self)
        return window

    def activate(self, window: Window) -> None:
        """Bring *window* forward and hand it back the keyboard it had."""
        app = self.application
        previous = self.active_window
        if (
            previous is not None
            and previous is not window
            and app is not None
            and previous._holds(app.focused)
        ):
            previous._saved_focus = app.focused
        self.raise_child(window)
        self.active_window = window
        if app is None or not self.is_mounted:
            return
        if app.modal is not None and not app.modal._holds(window):
            # A modal is up: the window comes forward, the keyboard stays.
            return
        saved = window._saved_focus
        if saved is window and window._holds_keyboard:
            # Held only for want of anything else: ask again, in case there is.
            saved = None
        if saved is not None and saved.is_mounted and window._holds(saved) and saved.focus():
            return
        if window._holds(app.focused):
            return
        window.take_keyboard()

    def close_window(self, window: Window) -> None:
        """Take *window* off, and give the keyboard to the one under it."""
        if window not in self.children:
            return
        self._close(window)
        HOOKS.fire("window.closed", window=window, desktop=self)

    def _close(self, window: Window) -> None:
        was_active = window is self.active_window
        self.remove(window)
        # Its number is free for the next window, and must not come back with
        # it should it be opened again over one that has taken it.
        window.number = 0
        self._list_windows()
        self._renumber()
        if not was_active:
            return
        self.active_window = None
        remaining = self.windows()
        if remaining:
            self.activate(remaining[-1])
            return
        app = self.application
        if app is not None and app.is_running:
            self.spawn(self.emit(EmptiedEvent()))

    def select_window(self, number: int) -> bool:
        """Bring window *number* forward; False when no window has it."""
        window = self.window_numbered(number)
        if window is None:
            return False
        self.activate(window)
        return True

    def next_window(self) -> None:
        """Bring the bottom window to the top: repeated, it visits them all."""
        windows = self.windows()
        if len(windows) > 1:
            self.activate(windows[0])

    def previous_window(self) -> None:
        """Send the top window to the bottom, and activate the one under it."""
        windows = self.windows()
        if len(windows) > 1:
            self.lower_child(windows[-1])
            self.activate(self.windows()[-1])

    def tileable_windows(self) -> list[Window]:
        """The windows Tile and Cascade arrange, bottom to top."""
        return [w for w in self.windows() if w.tileable and w.visible]

    def tile(self) -> None:
        """Window > Tile: share the desktop out between the tileable windows.

        More rows than columns, as DOS Navigator's ``TileColumnsFirst`` was
        never set -- two windows lie one above the other -- and the columns a
        grid cannot fill evenly, the rightmost ones, take a row more.  The
        bottom window gets the top-left tile.  A desktop too small for the
        grid is left as it was, which is all ``TileError`` ever did.
        """
        windows = self.tileable_windows()
        count = len(windows)
        if not count:
            return
        width, height = self.width, self.height
        cols, rows = _most_equal_divisors(count, favor_y=True)
        if width // cols == 0 or height // rows == 0:
            return
        left_over = count % cols
        even = (cols - left_over) * rows
        for pos, window in enumerate(windows):
            if pos < even:
                col, row, col_rows = pos // rows, pos % rows, rows
            else:
                col = (pos - even) // (rows + 1) + cols - left_over
                row, col_rows = (pos - even) % (rows + 1), rows + 1
            x = _divider(0, width, cols, col)
            y = _divider(0, height, col_rows, row)
            window.locate(
                x, y,
                _divider(0, width, cols, col + 1) - x,
                _divider(0, height, col_rows, row + 1) - y,
            )

    def cascade(self) -> None:
        """Window > Cascade: every tileable window a cell down and right of
        the one under it, **all the same size**.

        A departure from ``TDesktop.Cascade``, which kept every window's
        bottom-right corner on the desktop's, so each one lower in the stack
        was larger and, raised, covered every window above it.  Here the size
        is the desktop's less the steps the stack takes, so only the top
        window reaches the corner, and a window brought forward still leaves
        the edges of the ones above it showing.  Left alone when that size
        is below some window's minimum -- ``TileError`` was empty.
        """
        windows = self.tileable_windows()
        if not windows:
            return
        steps = len(windows) - 1
        width, height = self.width - steps, self.height - steps
        if any(w.min_width > width or w.min_height > height for w in windows):
            return
        for offset, window in enumerate(windows):
            window.locate(offset, offset, width, height)

    def close_all(self) -> None:
        """Window > Close all: close every window that has a close icon.

        ``cmClearDesktop`` broadcast ``cmClose``, which a window without one
        ignores.  Closed front to back, and the last to go raises
        :class:`EmptiedEvent` as a single close would.
        """
        windows = [w for w in reversed(self.windows()) if w.closable]
        if any(window.must_ask() for window in windows):
            self.spawn(self.close_all_asking())
            return
        for window in windows:
            window.close()

    async def close_all_asking(self) -> bool:
        """Close every closable window, asking those that must, front to back.

        A window that says no stops the rest, as a *Cancel* did in DN: the
        answer is about the whole command, not about that one window.  True
        when every one closed.
        """
        for window in [w for w in reversed(self.windows()) if w.closable]:
            if window.parent is not self:
                continue
            self.activate(window)
            if not await window.close_asking():
                return False
        return True

    # -- commands ------------------------------------------------------------

    def refusal(self, command: Command) -> str:
        """Every window command needs a window, and two need its consent.

        Tile and Cascade need a window that is tileable, and Close all one that
        is closable, wherever it is in the stack.
        """
        if isinstance(command, (TileWindows, CascadeWindows)):
            return "" if self.tileable_windows() else tr("No window can be arranged")
        if isinstance(command, CloseAllWindows):
            return "" if any(window.closable for window in self.windows()) else tr("No window can be closed")
        if isinstance(command, SelectWindow):
            if self.window_numbered(command.number) is not None:
                return ""
            return tr("No window is numbered {number}").format(number=command.number)
        window = self.active_window
        if window is None:
            return tr("No window is open")
        if isinstance(command, ZoomWindow):
            return "" if window.zoomable else tr("This window cannot be zoomed")
        if isinstance(command, CloseWindow):
            return "" if window.closable else tr("This window cannot be closed")
        return ""

    async def on_size_move_window(self, event: SizeMoveWindow) -> bool:
        """Start moving or resizing the active window from the keyboard."""
        self.active_window.begin_move()
        return True

    async def on_zoom_window(self, event: ZoomWindow) -> bool:
        """Zoom the active window, or put it back."""
        self.active_window.toggle_zoom()
        return True

    async def on_next_window(self, event: NextWindow) -> bool:
        """Bring the next window forward."""
        self.next_window()
        return True

    async def on_select_window(self, event: SelectWindow) -> bool:
        """Bring forward the window with the event's number; whether there is one."""
        return self.select_window(event.number)

    async def on_previous_window(self, event: PreviousWindow) -> bool:
        """Bring the previous window forward."""
        self.previous_window()
        return True

    async def on_tile_windows(self, event: TileWindows) -> bool:
        """Tile the windows."""
        self.tile()
        return True

    async def on_cascade_windows(self, event: CascadeWindows) -> bool:
        """Cascade the windows."""
        self.cascade()
        return True

    async def on_close_all_windows(self, event: CloseAllWindows) -> bool:
        """Close every window."""
        self.close_all()
        return True

    async def on_window_manager(self, event: WindowManager) -> bool:
        """Open the window list (:meth:`window_manager`), started rather than awaited."""
        # Started, not awaited: a handler that waits for a dialog holds the
        # loop that would paint it.
        self.spawn(self.window_manager())
        return True

    async def window_manager(self) -> None:
        """Alt+0: *Windows Manager*, and the window chosen in it comes forward.

        Activated only once the dialog is down, so the keyboard goes to the
        window rather than staying with the modal.  With no window worth
        listing nothing opens, as in ``COLORS.PAS``.
        """
        from navml.widgets.window_manager import WindowManagerDialog

        dialog = WindowManagerDialog(desktop=self)
        if not dialog.windows.items:
            return
        chosen = await dialog.execute(self.application)
        if chosen is not None and chosen in self.windows():
            self.activate(chosen)

    async def on_close_window(self, event: CloseWindow) -> bool:
        """Ask the active window to close."""
        self.active_window.request_close()
        return True
