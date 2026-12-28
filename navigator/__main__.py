"""Navigator -- a recreation of DOS Navigator for POSIX terminals.

The application entry point: ``python -m navigator``.  What is left here is the
command line, the terminal it hands to navkit, and the application hooks that
hold the keys meaning the same thing wherever the focus is.

Everything it paints lives in :mod:`navigator.widgets`, one module per screen,
and the sheet those screens resolve against in :mod:`navigator.lib.appearance.scheme`.  The
split is not tidiness: this module is what the command runs, so it is already
in ``sys.modules`` as ``__main__`` and importing a widget *from* it would build
a second copy of everything in it.  A widget a document names has to be
importable by its own name, which is what ``manager.nml`` will need.
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import configparser
import os
import sqlite3
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, Sequence

from navkit.application import Application
from navkit.capabilities import VGA_PALETTE, TerminalInfo, depth_named
from navkit.commands import Command
from navkit.database import DATABASE
from navkit.events import Event, KeyEvent, MouseClickEvent, PasteEvent
from navkit.glyphs import tier_named
from navkit.hooks import HOOKS
from navkit.i18n import tr, tr_n
from navkit.process import MARKER
from navkit.reactive import effect
from navkit.stylesheet import Stylesheet
from navkit.terminal import Terminal, is_a_tty
from navkit.tooltip import ShowTooltip

from navigator import __version__
from navigator.lib.drives import Location
from navigator.lib.config import keybindings, language
from navigator.lib.config.associations import seed_all as seed_associations
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.commands import AsciiTable, Help, OpenSmartpad, PlayMacro, Quit, RecordMacro, Refresh, ScreenGrab
from navigator.commands import ShowUserScreen, ToggleConsole, ToggleTimerLine
from navigator.lib.system.subshell import CommandFinished, CompletionsReady, HistoryChosen, HistoryReady, PickChosen
from navigator.lib.system.title import window_title
from navigator.lib.plugins import Plugins
from navml.widgets.menu.commands import OpenMenu, ShowContextMenu
from navigator.lib.appearance import scheme as scheme_module
from navigator.lib.appearance.scheme import (
    DEFAULT_THEME, default_scheme, theme_names, theme_path, user_scheme,
)
from navigator.lib.config.file_history import remember_windows, save_edit_bounds
from navigator.lib.file_ops.clip import CLIP
from navigator.lib.system.background import BACKGROUND
from navigator.lib.system import bundle, dirwatch, errorlog
from navigator.settings import COLOR_DEPTHS, MARK_LOOKS, SETTINGS, cache_dir, config_path, database_path
from navigator.widgets.manager.commands import HideLeft, HideRight
from navigator.widgets.manager.manager import Manager
from navigator.widgets.shell.commands import (
    CommandLineEnd,
    HangUp,
    NavyLink,
    CommandLineHome,
    CompleteCommandLine,
    EditHistory,
    ExecuteCommandLine,
    ExecuteCommandLineInWindow,
    QuickRun,
    Game,
    HistoryList,
    FuzzyHistory,
    NewManager,
    OpenCommandPalette,
    OpenCalendar,
    ViewHistory,
)
from navigator.widgets.shell.console.console import WHEEL_LINES
from navigator.widgets.shell.shell import Shell


#: The saved desktop *Restart now* leaves for the Navigator it starts.
RESTART_DESKTOP = "restart"
#: In the environment of a Navigator *Restart now* started: take that desktop back.
RESTARTED = "NAVIGATOR_RESTARTED"


class Navigator(Application):
    """The file manager application."""

    def __init__(
        self, left: Path, right: Path, scheme: Stylesheet | None = None, *,
        given: bool = False, theme: str = DEFAULT_THEME, on_error: str | None = None,
        edit: tuple[Path, ...] | list[Path] = (),
        **kwargs
    ):
        """*given*: *left* and *right* came from the command line, so a desktop
        restored at the start puts its first file manager there.  *theme*
        names the theme *scheme* was loaded from, which Options > Colors
        loads again under the palette it edits.  *on_error* is
        ``--on-error``'s word, winning over System Setup's for the session.
        *edit* are ``--edit``'s files, opened once the desktop is up."""
        scheme = scheme or default_scheme()
        #: ``--edit``: DN's command-line files, each ``EditFile(On, ...)``.
        self._edit_at_start = [Path(path) for path in edit]
        #: A side given on the command line as a place on another drive: it
        #: opens on the disk, and goes there once the shell has connected.
        self._remote_start: dict[str, Location] = {}
        for side, place in (("left", left), ("right", right)):
            if isinstance(place, Location) and not place.is_local:
                self._remote_start[side] = place
        if isinstance(left, Location):
            left = left.local if left.is_local else Path.cwd()
        if isinstance(right, Location):
            right = right.local if right.is_local else left
        self._on_error = on_error
        #: Whether the error box is up: a failure while it is ends Navigator.
        self._error_shown = False
        self._watchdog: errorlog.Watchdog | None = None
        #: The last failure written to ``errors.log``, so the one *Quit*
        #: stops on is not written twice.
        self._last_logged: BaseException | None = None
        #: The steps of :meth:`on_stop` that failed, each logged: ``main()``
        #: says how many once the terminal is the shell's again.
        self.shutdown_failures = 0
        #: The plugins found and registered by ``main()`` (``--no-plugins``:
        #: none); started in :meth:`on_start`, stopped first in :meth:`on_stop`.
        self.plugins = Plugins()
        #: Options > Plugins' *Restart now* asked for: :func:`main` starts
        #: Navigator again once this one is down (:meth:`restart`).
        self.restart_requested = False
        self._given = (left, right) if given else None
        #: The directory Navigator started in, DOS's current one at the start.
        self._start = left
        #: When a key, a click or a paste last came: *Inactivity hour exit*.
        self._last_input = 0.0
        #: Whether the pointer was in the top right corner at the last look.
        self._in_corner = False
        kwargs.setdefault("title", window_title(Path(left).absolute()))
        self.shell = Shell(left, right, scheme)
        self.shell.theme = theme
        super().__init__(root=self.shell, **kwargs)
        # The panels' Ctrl+C/Ctrl+X clip is no widget's: its changes ask for
        # a frame through here.
        CLIP.listener = self.invalidate
        # And so do the operations in the background, for the bar's mark.
        BACKGROUND.listener = self.invalidate

    @property
    def manager(self) -> Manager:
        """The file manager window, whether or not it is still open."""
        return self.shell.manager

    def use_color_depth(self, name: str) -> None:
        """Send the terminal *name*'s colour depth from the next frame, which
        is painted whole -- Interface Setup's *Colours*, changed.  Weighed as
        at the start, so ``NAVKIT_COLORS`` still wins and a plain terminal
        stays monochrome; ``auto`` is detection's answer again."""
        terminal = self.terminal
        depth = TerminalInfo.detect(is_tty=terminal.is_tty, colors=depth_named(name)).colors
        self.use_terminal_info(replace(terminal.info, colors=depth))

    def use_glyphs(self, name: str) -> None:
        """Draw with *name*'s characters from the next frame on, which is
        painted whole: Interface Setup's *Glyphs*, changed.  Decided the same
        way as at start, so ``NAVKIT_GLYPHS`` still wins and ``auto`` gives
        back what was detected.  Frames, marks, arrows and the panel's icon
        gutter are drawn at paint time, and a caption bound to the tier
        follows ``info_revision``."""
        terminal = self.terminal
        tier = TerminalInfo.detect(is_tty=terminal.is_tty, glyphs=tier_named(name)).glyphs
        self.use_terminal_info(replace(terminal.info, glyphs=tier))

    async def on_start(self) -> None:
        # Hooks fire from threads too (a connection made on one): the loop is
        # told so they are handed to it, and a handler's failure goes to errors.log.
        HOOKS.loop = asyncio.get_running_loop()
        HOOKS.error_sink = errorlog.append
        # Started now rather than on the first command, because its prompt
        # is what the command line shows -- to somebody looking at a terminal.
        # Headless, nobody is, and the first command starts it as before.
        if self.terminal.is_tty:
            # The host's screen copied in on a thread first, then the shell.
            self.shell.console.start_seeded()
        from navigator.lib.config.file_history import load_edit_bounds

        load_edit_bounds()
        await self._restore_desktop()
        if self.manager.parent is not None:
            # The start's own file manager, not one a desktop brought back.
            self.manager.apply_left_panel()
        go_remote = getattr(self.shell, "go_remote", None)
        if go_remote is not None:
            for side, place in self._remote_start.items():
                self.shell.spawn(go_remote(getattr(self.manager, side), place))
        if self._edit_at_start:
            self.shell.spawn(self._edit_files(self._edit_at_start))
        # What a Navigator that is gone left of files fetched from other drives.
        from navigator.lib.drives import usefile

        self.shell.spawn(asyncio.to_thread(usefile.sweep))
        self._last_input = self._now()
        # System's *stall_report*: a freeze leaves its stacks in errors.log.
        self._watchdog = errorlog.start_watchdog(self, SETTINGS.system.stall_report)
        if self._watchdog is not None:
            effect(self.shell, self._follow_stall_report)
        effect(self.shell, self._follow_tooltip_delay)
        self.call_every(self.idle_check_every, self._check_idle)
        # *Communications*' *Close an idle connection after*.
        self.call_every(60.0, self.shell.reap_connections)
        # The menu bar's *ROOT* while root access is open.
        self.call_every(1.0, self.shell.follow_root)
        self.call_every(self.saver_check_every, self._check_saver)
        self._say_tmux_bidi()
        # Startup's *Auto run User Menu*: DN put ``cmUserMenu`` on the queue
        # once its desktop was in place (``RunMenu``).
        if SETTINGS.startup.auto_user_menu:
            self.shell.spawn(self.shell.user_menu())
        # Last, so a plugin finds the whole desktop -- the menu, the panels,
        # what a saved desktop brought back.  Started, not awaited: ``on_start``
        # runs before the frame loop, so awaiting here would hold the first
        # frame for as long as the slowest plugin's ``start`` -- and one that
        # waited on the loop (a dialog, a progress box) would wait for ever.
        self.shell.spawn(self._start_plugins())

    async def _start_plugins(self) -> None:
        """Every registered plugin's ``start(app)``; what failed is said in a
        toast (and is in ``errors.log``): the screen is up, so the terminal
        is no place for it."""
        known = len(self.plugins.problems)
        await self.plugins.start(self)
        for problem in self.plugins.problems[known:]:
            self.shell.toast(problem, title=tr("Error"))

    def _say_tmux_bidi(self) -> None:
        """Inside tmux, a right-to-left screen: say once that the terminal's own
        bidi is the user's to switch off.  Navigator switches it off itself
        everywhere else (``CSI 8 l``, Konsole's and mlterm's own sequences;
        ``terminal.bidi_switch``), but tmux passes none of them on, even with
        ``allow-passthrough`` -- so a terminal that reorders lines (VTE,
        Konsole, mlterm) turns Navigator's laid-out Hebrew and Arabic round
        again, with nothing on screen to say why."""
        from navkit.capabilities import BIDI_APP

        info = self.terminal.info
        if self.terminal.is_tty and info.multiplexer == "tmux" and info.bidi == BIDI_APP and self.rtl:
            self.shell.toast(
                tr("Inside tmux Navigator cannot turn off the terminal's own right-to-left handling. "
                   "If Hebrew or Arabic reads backwards, turn it off in the terminal's settings."),
                title=tr("Right-to-left text"), seconds=12.0,
            )

    async def _edit_files(self, paths: list[Path]) -> None:
        """``--edit``: DN's files named on its command line, each ``EditFile(On,
        ...)`` once its desktop was up (``DNUTIL.PAS:733``) -- an editor window
        each, in order, so the last named is on top; a new name is an empty
        text saving creates.  With *Internal editor* off, one ``$EDITOR`` on
        the console with them all, a departure: ``editors.ini`` is not asked
        for a handful of files at once."""
        import shlex

        from navml.widgets.dialog.dialog import Dialog

        from navigator.lib.config.file_history import open_editor

        shell = self.shell
        if not SETTINGS.system.internal_editor:
            from navigator.widgets.editor.external import save_before_external

            if not await save_before_external(self, paths):
                return
            program = os.environ.get("EDITOR", "").strip() or "vi"
            shell.run_command(" ".join([program, *(shlex.quote(str(path)) for path in paths)]))
            return
        if shell.console_visible:
            shell.toggle_console()
        for path in paths:
            try:
                await open_editor(shell.desktop, path, new=not path.exists())
            except OSError as error:
                await Dialog(title=tr("Cannot edit file"), prompt=f"{path}: {error.strerror or error}",
                             buttons="ok").execute(self)

    def _follow_stall_report(self, _shell: Shell) -> None:
        """System Setup's *Report a stall after* in force at once: the
        watchdog's thread reads a plain number, never the setting."""
        if self._watchdog is not None:
            self._watchdog.threshold = SETTINGS.system.stall_report

    def _follow_tooltip_delay(self, _shell: Shell) -> None:
        """Interface Setup's *Tooltip delay* in force at once."""
        self.tooltip_delay = max(0, SETTINGS.interface.tooltip_delay)

    async def _restore_desktop(self) -> None:
        """Startup's *Autosave desktop*: the desktop saved on the way out last
        time, in place of the file manager this one opened with -- DN read
        ``DN.DSK`` at every start; here only while the box is ticked."""
        from navigator.lib.config import desktop_state

        # Started again by *Restart now*: the desktop it left, once.
        if os.environ.pop(RESTARTED, None) is not None:
            data = desktop_state.load(RESTART_DESKTOP)
            desktop_state.forget(RESTART_DESKTOP)
            if data and data.get("windows"):
                await self._put_desktop(desktop_state, data)
                return
        if not SETTINGS.startup.autosave_desktop:
            return
        data = desktop_state.load()
        if not data or not data.get("windows"):
            return
        await self._put_desktop(desktop_state, data)

    async def _put_desktop(self, desktop_state: Any, data: dict[str, Any]) -> None:
        desktop = self.shell.desktop
        first = list(desktop.windows())
        made = await desktop_state.restore(desktop, data, dirs=self._given, here=self._start)
        if any(isinstance(window, Manager) for window in made):
            for window in first:
                window.close()

    #: Startup's *Inactivity hour exit*: how long nothing may be typed or
    #: clicked -- DN's ``ElapsedTimeInSecs(IdleSecs) > 3600`` in ``GetEvent``.
    idle_exit_after = 3600.0
    #: How often that is looked at.
    idle_check_every = 60.0

    #: How often the screen savers' *Time* and corners are looked at.
    saver_check_every = 1.0

    async def _check_saver(self) -> None:
        """``InsertIdler``'s callers: *Time* minutes with no key or click
        (``GetEvent``), or with *Use mouse* the pointer coming into the top
        right corner (``EventError``) -- and none while it rests in the
        bottom right.  Not while a command runs on the console, which DN
        was not running to notice."""
        from navigator.lib.appearance.savers import DELAYS

        shell, savers = self.shell, SETTINGS.savers
        if shell.resting or shell.console.busy or not savers.names():
            return
        width, height = shell.width, shell.height
        pointer = self.pointer if savers.mouse else None
        corner = pointer == (width - 1, 0)
        came, self._in_corner = corner and not self._in_corner, corner
        if pointer == (width - 1, height - 1):
            return
        delay = DELAYS.get(savers.time)
        if came or (delay is not None and self._now() - self._last_input >= delay):
            self._last_input = self._now()
            self.spawn(shell.rest())

    async def on_event(self, event: Event) -> bool:
        if isinstance(event, (KeyEvent, MouseClickEvent, PasteEvent)):
            self._last_input = self._now()
        return False

    async def _check_idle(self) -> None:
        """``ExecExit`` after an idle hour, or ``$DNIDLE`` run in its place.

        Not while a command runs on the console -- DN was not running then,
        so its hour started when the program ended -- and, a departure, not
        while an editor holds a changed text: ``ExecExit`` went through
        ``Done`` without asking, and the text would be lost.
        """
        if not SETTINGS.startup.inactivity_exit:
            return
        shell = self.shell
        if shell.console.busy:
            self._last_input = self._now()
            return
        if self._now() - self._last_input <= self.idle_exit_after:
            return
        if any(window.must_ask() for window in shell.desktop.windows()):
            return
        self._last_input = self._now()
        command = os.environ.get("DNIDLE", "")
        if command:
            shell.run_command(command, typed=False)
        else:
            self.exit()

    # -- failures -------------------------------------------------------------

    @property
    def on_error(self) -> str:
        """``dialog`` or ``crash``: the flag's, else System Setup's."""
        return self._on_error or SETTINGS.system.on_error

    def log_error(self, error: BaseException) -> None:
        if error is not self._last_logged:
            self._last_logged = error
            errorlog.append(error)

    def report_error(self, error: BaseException) -> bool:
        """The error box, unless *On error* says quit -- or the box is
        already up, when a second failure means the first left things broken."""
        if self.on_error != "dialog" or self._error_shown or self.root is None:
            return False
        self._error_shown = True
        self.spawn(self._show_error(error))
        return True

    async def _show_error(self, error: BaseException) -> None:
        from navigator.widgets.shell.error_dialog import ErrorDialog

        try:
            answer = await ErrorDialog(error, errorlog.PATH).execute(self)
        except Exception as during:
            # The box itself failed: no way left to show it, so stop on it.
            self.log_error(during)
            answer = "quit"
        finally:
            self._error_shown = False
        if answer == "quit":
            self.fail(error, fatal=True)

    async def on_stop(self) -> None:
        """Every way out: each step in turn, **whatever one before it did** --
        a step that raises is logged (``errors.log``), counted in
        :attr:`shutdown_failures`, and the next still runs, so a failed
        autosave does not leave the shell, a connection or root's helper
        running."""
        for name, step in (
            ("stopping the stall watchdog", self._stop_watchdog),
            ("saving the desktop", self._autosave_desktop),
            ("recording the open viewers and editors", lambda: remember_windows(self.shell.desktop)),
            ("keeping the last editor rectangle", save_edit_bounds),
            # After the desktop is saved -- its plugin windows are kept by
            # kinds the plugin registered, which stopping takes away -- and
            # before the shell goes, so a plugin stops with its menu items
            # and windows still there.
            ("stopping the plugins", lambda: self.plugins.stop(self)),
            # The shell would otherwise outlive the terminal it was talking
            # to, and so would a command in a window of its own.
            ("stopping the console's shell", self.shell.console.stop),
            ("stopping the terminal windows", self._stop_terminal_views),
            # Auto refresh's observer: nothing is left to tell of a change.
            ("stopping the directory watcher", dirwatch.shutdown),
            ("closing the connections", self._close_sessions),
            # Every archive a panel was in, with what was fetched to open one.
            ("closing the archives", self._close_archives),
            # And root's helper, if *As root* left one open.
            ("closing root access", self._close_elevation),
        ):
            try:
                result = step()
                if asyncio.iscoroutine(result):
                    await result
            except Exception as error:
                self.shutdown_failures += 1
                errorlog.append(error, name)

    def _stop_watchdog(self) -> None:
        if self._watchdog is not None:
            self._watchdog.stop()

    def _autosave_desktop(self) -> None:
        # Startup's *Autosave desktop*: ``SaveRealDsk`` on the way out.
        from navigator.lib.config import desktop_state

        if SETTINGS.startup.autosave_desktop:
            desktop_state.save(self.shell.desktop)
        # *Restart now* keeps the desktop whatever that box says, in a slot of
        # its own: the user's saved desktop is the user's.
        if self.restart_requested:
            desktop_state.save(self.shell.desktop, RESTART_DESKTOP)

    def _stop_terminal_views(self) -> None:
        from navigator.widgets.shell.terminal_view import TerminalView

        for window in self.shell.desktop.windows():
            view = getattr(window, "view", None)
            if isinstance(view, TerminalView):
                view.stop()

    async def _close_sessions(self) -> None:
        # On a thread, as a server that stopped answering takes its time to
        # be let go of.
        from navigator.lib.drives import mounted
        from navigator.lib.drives.sessions import SESSIONS

        if mounted():
            with contextlib.suppress(asyncio.TimeoutError):
                await asyncio.wait_for(asyncio.to_thread(SESSIONS.close_all), timeout=5)

    async def _close_archives(self) -> None:
        from navigator.lib.drives import archive

        await asyncio.to_thread(archive.close_all)

    async def _close_elevation(self) -> None:
        from navigator.lib.system.elevate import ELEVATION

        await asyncio.to_thread(ELEVATION.close)

    #: Only the keys that mean the same thing wherever the focus is.
    #:
    #: The application's table is consulted before any widget's, which is
    #: what makes it the right place for exactly these and the wrong place for
    #: anything else: whatever is bound here is kept from the console, from
    #: the panels and from every dialog not yet written.  Ctrl+O is the way in
    #: and out of the console, and F10 is DOS Navigator's ``cmMenu``.
    #: **While a program holds the keyboard every one of them is disabled**
    #: (``Shell.program_has_keys``), so each falls through to it -- F10 is how
    #: ``htop`` and ``mc`` are left, and Ctrl+O is ``mc``'s own panel toggle
    #: and ``nano``'s Write Out.  DOS Navigator was not running at all while a
    #: program was, so nothing was kept back then either; the way out of a
    #: program is the program's own, or Ctrl+C.  F1
    #: is here because Help is not a panel's (``on_help``); refused with the
    #: rest while a program has the keys, so the console's child gets F1
    #: while Ctrl+O is showing it.  Ctrl+Q is not
    #: here: it is DOS Navigator's Quick view, and quitting is Alt+X.  Ctrl+F3
    #: (Manager > New) is, because it has to work with no file manager open --
    #: from the console, after the last one was closed.  Ctrl+F1 and Ctrl+F2
    #: (show/hide a side) are, because DOS Navigator's user screen took them
    #: too: from the console they bring the file manager back with that side
    #: alone.  ``Manager`` handles them first while it holds the keyboard.
    #:
    #: **Alt+X is here because a window can be closed.**  It lived on
    #: ``Manager`` once, and closing the file manager took the key with it.  It is still a desktop key rather than a global
    #: one, which is what ``Quit(desktop=True)`` and :meth:`enables` say: while
    #: a running program is over the windows it is Meta+X for the child.
    #:
    #: **Enter, Home and End are the command line's while it has text on it**,
    #: and the panel's otherwise -- ``FLPANELX.PAS`` sent ``cmExecCommandLine``
    #: from the panel's own Enter and fell back when the line was blank.  They
    #: are here because this table is asked before the panel is, and the
    #: command is disabled while the line is empty, which lets the key fall
    #: through to the list.
    #:
    #: **Tab completes while the command line has text**, by the same rule,
    #: and switches panels otherwise -- which is all it did in DOS Navigator.
    #:
    #: **Nothing here reaches past a modal**, and nothing here has to say so:
    #: navkit stands the application's table aside while one is up -- all but
    #: Shift+F11's ``ShowTooltip``, which navkit looks up there itself.
    keys = {
        "ctrl+o": ToggleConsole,
        #: DN's ``kbAltSlash``; refused while an editor has the keys, so its
        #: own Alt+/ (*CapWord*) gets them.
        "alt+/": ToggleTimerLine,
        "alt+f5": ShowUserScreen,
        "alt+shift+insert": ScreenGrab,
        "alt+f8": HistoryList,
        "alt+shift+f8": FuzzyHistory,
        #: ≡ > *Command palette*: not DN's (a departure, asked for), so a key
        #: no table and no preset uses; ESC P on a terminal without the kitty
        #: protocol, where Ctrl+Shift+P would arrive as Ctrl+P.
        "alt+shift+p": OpenCommandPalette,
        "ctrl+f3": NewManager,
        "alt+pageup": EditHistory,
        "alt+pagedown": ViewHistory,
        "ctrl+f1": HideLeft,
        "ctrl+f2": HideRight,
        "f1": Help,
        "f10": OpenMenu,
        #: The context menu of whatever holds the keyboard -- the PC's Menu
        #: key and Shift+F10.  Not DN's: it had no context menu, and its
        #: Shift+F10 was ``cmChangeMode``, *Video* (``StatusDef hcEditor`` and
        #: others), dropped as having no POSIX meaning.  A dialog binds them
        #: too, since this table stands aside for one.
        "menu": ShowContextMenu,
        "shift+f10": ShowContextMenu,
        #: Utilities > *Character table*, DN's ``kbCtrlB``.  An editor's ^B^V
        #: chord keeps Ctrl+B for itself, as DN's editor table did.
        "ctrl+b": AsciiTable,
        #: ≡ > *SmartPad (TM)*, DN's ``kbAltQ`` -- from anywhere the desktop is.
        "alt+q": OpenSmartpad,
        #: ≡ > *Game*, DN's ``kbAltF9`` -- *Navigator's game*, from anywhere.
        "alt+f9": Game,
        #: Utilities > *Navigator Link* and *Disconnect*, DN's ``kbAltF11`` and
        #: ``kbAltH``.  An editor keeps Alt+H for its block, as DN's did.
        "alt+f11": NavyLink,
        "alt+h": HangUp,
        #: Utilities > *Calendar*, TVDEMO's calendar -- a departure, so a key
        #: of its own rather than DN's: nothing in Navigator binds F12.
        "ctrl+f12": OpenCalendar,
        #: The tooltip of where the keyboard is, for a terminal that reports
        #: no resting pointer -- not DN's, which had no tooltips.  Read past a
        #: modal by navkit itself (``ShowTooltip``), unlike the rest of this table.
        "shift+f11": ShowTooltip,
        "alt+x": Quit(desktop=True),
        "enter": ExecuteCommandLine,
        #: Not DN's: the line in a window of its own, as ``&`` before it.
        "shift+enter": ExecuteCommandLineInWindow,
        "home": CommandLineHome,
        "end": CommandLineEnd,
        "tab": CompleteCommandLine,
        #: *Quick run*, DN's Ctrl+Shift+F1 .. F10 (``QuickExecExternal``):
        #: ``quickrun.ini``'s ``[F1]`` .. ``[F10]``.
        **{f"ctrl+shift+f{number}": QuickRun(number) for number in range(1, 11)},
        #: Key macros, DN's Alt+Shift+N and Alt+N (``KeyMacroses``): on a
        #: chord of DN's Ctrl+J instead, as Alt+digits are the file manager's
        #: quick directories (``navigator.lib.config.macros``).
        **{f"ctrl+j r {slot}": RecordMacro(slot) for slot in range(1, 10)},
        **{f"ctrl+j {slot}": PlayMacro(slot) for slot in range(1, 10)},
    }

    def refusal(self, command: Command) -> str:
        if self.shell.program_has_keys:
            return tr("A program in the console has the keys")
        if isinstance(command, Quit) and command.desktop and self._console_over_windows():
            return tr("The console is over the windows: Alt-X is the program's")
        if isinstance(command, ToggleTimerLine):
            if SETTINGS.interface.hide_command_line:
                return tr("The command line is hidden")
            if self.shell._editor_has_keys():
                # Refused, so the key goes on to the editor's Alt+/ (*CapWord*).
                return tr("The editor has the keys")
        return ""

    # -- key macros --------------------------------------------------------------

    @property
    def macros(self) -> Any:
        """The one :class:`~navigator.lib.config.macros.Recorder`."""
        recorder = self.__dict__.get("_macros")
        if recorder is None:
            from navigator.lib.config.macros import Recorder

            recorder = self.__dict__["_macros"] = Recorder(self)
        return recorder

    async def on_record_macro(self, event: RecordMacro) -> bool:
        """Ctrl+J R N: recording into slot N starts -- or, while one runs,
        ends, the chord that ended it left out of it."""
        recorder = self.macros
        if recorder.recording is not None:
            recorder.stop()
            self.shell.macro_mark.slot = 0
        else:
            recorder.start(event.slot)
            self.shell.macro_mark.slot = event.slot
        return True

    async def on_play_macro(self, event: PlayMacro) -> bool:
        """Ctrl+J N: slot N's keys typed again.  While recording, what is
        played is recorded, not the chord that played it, as DN recorded
        the keys its feed gave."""
        from navigator.lib.config.macros import load

        recorder = self.macros
        if recorder.playing:
            return True
        recorder.drop_chord()
        events = load(event.slot)
        if events:
            self.spawn(recorder.play(events))
        return True

    async def on_toggle_console(self, event: ToggleConsole) -> bool:
        """Ctrl+O: put the windows away to show the console, or bring them back."""
        self.shell.toggle_console()
        return True

    async def on_help(self, event: Help) -> bool:
        """F1: DN's ``cmHelp`` -- the help window (``THelpWindow``, run
        modally) on the topic the focus names.  Started, not awaited."""
        from navigator.widgets.help.help_window import HelpWindow

        self.spawn(HelpWindow(self.help_topic()).execute(self))
        return True

    def help_topic(self) -> str:
        """The topic F1 opens: DN's ``GetHelpCtx`` -- the ``help_topic`` of
        the widget with the keyboard, else of the nearest one around it that
        names one, else the contents page."""
        from navigator.lib.help import pages
        from navigator.lib.help.topics import library_topic

        widget = self.focused
        while widget is not None:
            # Its own, else the one given to its class: navml's boxes cannot
            # name a Navigator page.
            topic = getattr(widget, "help_topic", "") or library_topic(widget)
            if topic:
                return topic
            widget = widget.parent
        return pages.CONTENTS

    async def on_toggle_timer_line(self, event: ToggleTimerLine) -> bool:
        """Alt+/: the command line's Timer type on or off (DN's ``LineType``)."""
        line = self.shell.command_line
        line.timer = not line.timer
        return True

    async def on_refresh(self, event: Refresh) -> bool:
        """≡ > Refresh display: ``cmRefresh``, every cell sent again."""
        self.redraw()
        return True

    async def on_quit(self, event: Quit) -> bool:
        """Leave -- once asked, and once every editor with a changed text has been.

        ``cmQuit`` asked ``dlQueryExit`` first while *Exit confirmation* was
        ticked in Confirmations (``cfExitConfirm``), then went through every
        window's ``Valid`` as ``cmClose`` did, so one No or Cancel keeps
        Navigator running.  Asked from a task, for the reason every dialog is.
        """
        from navigator.lib.drives import archive

        desktop = self.shell.desktop
        if (SETTINGS.confirmations.exit or BACKGROUND.jobs or archive.pending()
                or any(window.must_ask() for window in desktop.windows())):
            self.spawn(self._quit_asking())
            return True
        self.exit()
        return True

    async def restart(self) -> None:
        """Options > Plugins' *Restart now*: Navigator started again, as it was
        started, with the desktop it has -- the plugins installed, removed,
        enabled or disabled since taking effect.  Quitting asks what it
        always asks (unsaved texts, work in the background) but not *Exit
        confirmation*: the user asked for this.  A No there keeps Navigator
        running, not restarted.  :func:`main` does the ``exec`` once the
        terminal is put back."""
        self.restart_requested = True
        if not await self._quit_asking(confirm=False):
            self.restart_requested = False

    async def _quit_asking(self, confirm: bool = True) -> bool:
        """Every question quitting asks, then quit; whether it did."""
        if BACKGROUND.jobs:
            # Asked whatever *Exit confirmation* says: quitting stops them.
            from navml.widgets.dialog.dialog import Dialog

            n = len(BACKGROUND.jobs)
            prompt = tr_n("{n} operation is running in the background. Stop it and quit?",
                          "{n} operations are running in the background. Stop them and quit?", n)
            if await Dialog(title=tr("Confirm"), prompt=prompt, buttons="yes-no").execute(self) is not True:
                return False
            BACKGROUND.stop_all()
        elif confirm and SETTINGS.confirmations.exit:
            from navigator.widgets.shell.exit_dialog import ExitDialog

            answer = await ExitDialog().execute(self)
            if not answer:
                return False
            if not answer["ask_again"]:
                # *Don't ask again*: Confirmations' *Exit confirmation* off,
                # and saved -- a file that cannot be written only means the
                # question comes back next time.
                SETTINGS.confirmations.exit = False
                with contextlib.suppress(OSError):
                    SETTINGS.save(section="confirmations")
        desktop = self.shell.desktop
        for window in reversed(desktop.windows()):
            if window.parent is not desktop or not window.must_ask():
                continue
            desktop.activate(window)
            if not await window.ask_to_close():
                return False
        # And every archive whose changes a rewrite could not make: written
        # now, or asked about (a departure with the staging itself).
        from navigator.lib.drives import archive
        from navigator.widgets.drives.archive_finish import finish_pending

        if not await finish_pending(self, archive.pending()):
            return False
        self.exit()
        return True

    def _console_over_windows(self) -> bool:
        """Whether a program on the console has the keys, over the windows.

        Only while a command runs: an idle console is showing output, and
        what is typed at it goes to the command line, as it would over the
        panels.
        """
        shell = self.shell
        return (
            shell.console_visible
            and shell.console.busy
            and shell.desktop.active_window is not None
        )

    async def on_completions_ready(self, event: CompletionsReady) -> bool:
        """The shell's answer to Tab: posted from the pty's reader."""
        self.shell.completions_ready(event)
        return True

    async def on_history_ready(self, event: HistoryReady) -> bool:
        """The shell's history, for Up on the console: posted from the pty's reader."""
        self.shell.history_ready(event.entries)
        return True

    async def on_history_chosen(self, event: HistoryChosen) -> bool:
        """What atuin's search chose: posted from the pty's reader."""
        self.shell.history_chosen(event.text)
        return True

    async def on_pick_chosen(self, event: PickChosen) -> bool:
        """What fzf chose on the console: posted from the pty's reader."""
        self.shell.pick_chosen(event.text)
        return True

    async def on_command_finished(self, event: CommandFinished) -> bool:
        """The command line's command is done: posted from the pty's reader."""
        self.shell.command_finished(event.status, event.cwd)
        return True

    def copy_to_clipboard(self, text: str, *, primary: bool = False) -> None:
        """Any copy but the panels' own Ctrl+C/Ctrl+X forgets the files they
        left to paste, so the next Ctrl+V pastes the text that was copied."""
        if not primary and text and text != CLIP.text:
            CLIP.clear()
        super().copy_to_clipboard(text, primary=primary)

    def clipboard_unavailable(self) -> None:
        """Say, once, that a paste had to use Navigator's own copy."""
        from navml.widgets.dialog.dialog import Dialog

        prompt = tr(
            "The desktop's clipboard could not be read, so Navigator pasted its own last copy. "
            "Install xclip or xsel (X11), or wl-clipboard (Wayland), to share the clipboard "
            "with other programs."
        )
        self.spawn(Dialog(title=tr("Clipboard"), prompt=prompt, buttons="ok").execute(self))

    async def on_paste(self, event: PasteEvent) -> bool:
        """A paste goes where typing would: the running program, or the command line.

        Under a dialog it is the dialog's, and goes to its focused line; with
        an editor holding the keyboard it is the editor's.  Onto the command
        line it goes as pasted, line breaks joined by blanks -- a departure:
        DN's Shift+Ins went through ``cmInsertName`` (a blank after, and one
        before after a word, ``CMDLINE.PAS:378-383``); a paste is often part
        of a word, a quoted string or a path, and here every paste comes this
        way, the terminal's own included.
        """
        if self.modal is not None:
            return False
        console = self.shell.console
        if console.busy:
            console.subshell.paste(event.text)
            return True
        if self.shell._editor_has_keys():
            return False  # an editor takes it, line breaks and all
        if SETTINGS.interface.hide_command_line:
            # ``ouiHideCmdline``: DN's hidden line took no keys, Shift+Ins's
            # paste among them -- nothing goes onto it.
            return True
        text = " ".join(event.text.splitlines())
        if text:
            self.shell.command_line.insert(text)
        return True

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        """The console's scrollback, and nothing else.

        This used to hold the panels' mouse too -- hit-testing both of them,
        switching the active one, moving the cursor to the clicked row and
        scrolling on the wheel.  All four went away with the widget library
        rather than being moved: ``Control.on_mouse_click`` takes the keyboard
        on a press, which *is* switching now that the active panel is the
        focused one, and ``ListViewer`` owns the row click and the wheel.
        Routing by position is what puts them in the right panel.

        What is left genuinely needs the desktop: a wheel over the console
        scrolls its history, and the console is not a list.
        """
        if self.modal is not None:
            return False
        console = self.shell.console
        if not self.shell.console_visible or not event.is_wheel:
            return False
        if console.tracks_mouse:
            # The program turned the mouse on: the wheel is its to scroll.
            return False
        if console.busy and console.screen.alternate:
            # A full-screen program's alternate screen keeps no history to
            # scroll.  (Turning the wheel into arrow keys there, as xterm's
            # *alternateScroll* does, is not done.)
            return False
        if not console.contains(event.x, event.y):
            return False
        console.scroll_lines(-WHEEL_LINES if event.button == "wheel_up" else WHEEL_LINES)
        return True


class PrintVersion(argparse.Action):
    """``--version``, printed verbatim.

    argparse's own ``version`` action runs the string through the help
    formatter, which word-wraps it to the terminal -- and the banner is mostly
    one long path, so on a narrow window it comes back broken across lines and
    cannot be copied out of a bug report.  Printing it directly is the whole
    of the difference.
    """

    def __init__(self, option_strings, dest, help=None):
        super().__init__(option_strings, dest, nargs=0, help=help)

    def __call__(self, parser, namespace, values, option_string=None):
        print(version_banner())
        parser.exit()


def version_banner() -> str:
    """What ``--version`` prints: the version, and *which copy* is running.

    The second half is the useful half.  Navigator can be installed three ways
    at once -- a system package under ``/usr/lib``, a pipx or ``pip --user``
    copy under ``~/.local``, and a checkout -- and ``~/.local/bin`` comes
    before ``/usr/bin`` on nearly every PATH, so the one that runs is often not
    the one that was just installed.  Printing the path turns that from a
    mystery into a glance, which is why ``pip --version`` has done it for
    years and why the format here follows it.

    The version itself prefers the distribution metadata over ``__version__``:
    they differ exactly when a checkout has been edited since it was
    installed, and metadata is absent precisely in the case where the source
    tree is the honest answer.
    """
    # Imported here: importlib.metadata is a hundredth of a second of every
    # start, for a flag that is seldom given.
    from importlib import metadata

    try:
        version = metadata.version("navigator-fm")
    except metadata.PackageNotFoundError:
        version = __version__
    here = Path(__file__).resolve().parent
    python = ".".join(str(n) for n in sys.version_info[:3])
    image = f", AppImage {bundle.APPIMAGE}" if bundle.APPIMAGE is not None else ""
    return f"nav {version} from {here} (python {python}{image})"


def load_keybindings() -> None:
    """``keybindings.ini`` beside ``navigator.ini``: written with every
    default when missing, then read over the key tables.  A line that will
    not do is a warning before the screen is taken, and keeps its default."""
    try:
        keybindings.seed(Navigator)
    except OSError as error:
        print(f"nav: {keybindings.path()}: {error.strerror or error}", file=sys.stderr)
    for warning in keybindings.load(Navigator):
        print(f"nav: {warning}", file=sys.stderr)


def load_settings(path: Path | None = None) -> None:
    """Read the settings file into :data:`SETTINGS`, writing the defaults first if it is missing.

    Here rather than in :class:`Navigator`, so an application built by a test
    never touches the disk.  Every complaint goes to stderr before the screen
    is taken, and none of them stops Navigator starting: a setting it cannot
    read keeps its default, and a file it cannot write is simply not written.
    """
    path = path if path is not None else config_path()
    try:
        if not path.exists():
            SETTINGS.save(path)
        for warning in SETTINGS.load(path):
            print(f"nav: {warning}", file=sys.stderr)
    except (OSError, configparser.Error) as error:
        print(f"nav: {path}: {error}; using the default settings", file=sys.stderr)
        SETTINGS.reset()
        SETTINGS.path = path


def clear_histories() -> None:
    """``ClearHistories``: every unpinned entry gone -- each input line's
    list, the commands, the directories, the files viewed and edited --
    and a plugin's own lists (``history.cleared``: the projects plugin's
    projects opened).  What is pinned stays, as DN kept an entry flagged ``'+'``."""
    import navigator.lib.plugins.hooks  # noqa: F401 -- declares history.cleared
    from navigator.models.edit_record import EditRecord
    from navigator.models.view_record import ViewRecord
    from navml.models.history_entry import HistoryEntry

    with DATABASE.transaction():
        for model in (HistoryEntry, ViewRecord, EditRecord):
            model.delete_where(pinned=False)
    HOOKS.fire("history.cleared", lists=["inputs", "viewed", "edited"])


def load_plugins(disabled: bool = False, dev_folders: Sequence[Path] = ()) -> Any:
    """The plugins found and registered (``navigator.lib.plugins``): none
    with *disabled* (``--no-plugins``) or ``[plugins] enabled`` off;
    *dev_folders* (``--plugin-dev``) searched after ``plugins/``.  What
    went wrong is said on the terminal -- the screen is not up yet -- and
    written to ``errors.log``; Navigator starts either way."""
    from navigator.lib.plugins import Plugins, configured

    enabled, left_out = configured(SETTINGS.extras.get("plugins", {}))
    if disabled or not enabled:
        return Plugins()
    from navigator.lib.plugins import store

    problems = []
    try:
        installed = store.active()
    except store.StoreError as error:
        installed, problems = [], [f"plugins: {error}"]
    # The installed ones' entry points, kept between starts (``plugins.installed``).
    plugins = Plugins.discover(folders=list(dev_folders), disabled=left_out,
                               cache=cache_dir() / "plugins.json", store=installed)
    plugins.problems[:0] = problems
    plugins.register()
    for problem in plugins.problems:
        print(f"nav: {problem}", file=sys.stderr)
    return plugins


def apply_plugin_removals(database: Path | None = None) -> None:
    """``nav plugin remove`` (or Options > Plugins) since the last start:
    done now, before any plugin is imported (``store.apply_pending``)."""
    from navigator.lib.config import keybindings
    from navigator.lib.plugins import store

    places = store.Places(SETTINGS.path or config_path(), keybindings.path(),
                          database if database is not None else database_path())
    try:
        said = store.apply_pending(places)
    except OSError as error:
        said = [f"plugins: {error}"]
    for line in said:
        print(f"nav: {line}", file=sys.stderr)
    # What a purge took out of navigator.ini, gone from this session too.
    if any(line.startswith(places.settings.name + ":") for line in said) and places.settings.exists():
        SETTINGS.load(places.settings)


def open_database(path: Path | None = None) -> None:
    """Open the database every model uses, or carry on in memory.

    Beside :func:`load_settings` and for its reason: an application a test
    builds never opens a file.  A file that cannot be opened -- unwritable,
    locked, not a database -- costs this session its histories, not its start.
    """
    path = path if path is not None else database_path()
    try:
        DATABASE.open(path)
    except (OSError, sqlite3.Error) as error:
        print(f"nav: {path}: {error}; remembering nothing this session", file=sys.stderr)
        DATABASE.open()


def argument_parser() -> argparse.ArgumentParser:
    """The parser of ``nav``'s own options (not ``nav plugin``'s, which is
    :func:`navigator.lib.plugins.cli.parser`); ``tools/manpage.py`` writes
    ``nav.1`` from it, so ``--help`` and the man page say the same."""
    parser = argparse.ArgumentParser(prog="nav", description=__doc__,
                                     epilog="nav plugin {list,info,install,remove,enable,disable} ... manages "
                                            "plugins: nav plugin --help")
    parser.add_argument("left", nargs="?", help="the directory the left panel opens")
    parser.add_argument("right", nargs="?", help="the directory the right panel opens")
    parser.add_argument(
        "--version", action=PrintVersion,
        help="print the version, and which copy of Navigator is running",
    )
    parser.add_argument(
        "--theme", default=None, metavar="NAME",
        help="a colour scheme from navigator/styles/themes (default: the "
             f"settings file's, else {DEFAULT_THEME})",
    )
    parser.add_argument(
        "--list-themes", action="store_true", help="print the theme names and exit",
    )
    parser.add_argument(
        "--palette", choices=("dos", "terminal"), default=None,
        help="what a colour name in a theme means: the VGA register value DOS "
             "Navigator asked for (default), or whatever the terminal's own "
             "scheme paints for it (default: the settings file's)",
    )
    parser.add_argument(
        "--colors", choices=COLOR_DEPTHS, default=None,
        help="how many colours the terminal shows: `16' keeps to the ANSI "
             "sixteen on a terminal that would take truecolor, `mono' drops "
             "colour (default: the settings file's, else detect)",
    )
    parser.add_argument(
        "--glyphs", choices=("auto", "ascii", "unicode", "nerd"), default=None,
        help="which characters the terminal's font can draw: `ascii' for plain "
             "+-| frames, `unicode' for box drawing, `nerd' to add a Nerd Font "
             "icon beside each name (default: the settings file's, else detect)",
    )
    parser.add_argument(
        "--charset", metavar="NAME", default=None,
        help="the character set the terminal reads and sends, for one that is not "
             "UTF-8: `koi8-r', `cp866', `iso8859-2', `euc-jp'... (default: the "
             "locale's codeset, else UTF-8)",
    )
    parser.add_argument(
        "--graphics", choices=("auto", "kitty", "sixel", "none"), default=None,
        help="how F3 and the quick view draw a picture: kitty's graphics "
             "protocol, sixel, or `none' to show its bytes (default: ask the terminal)",
    )
    parser.add_argument(
        "--marks", choices=MARK_LOOKS, default=None,
        help="how check boxes and radio buttons are drawn: `dos' [X] (•), "
             "`brackets' [✓] (●), `boxes' without brackets, Nerd Font "
             "icons with --glyphs nerd (default: the settings file's)",
    )
    parser.add_argument(
        "--language", default=None, metavar="CODE",
        help="the language to speak: a catalogue's code such as `lv', `en' "
             "(default: the settings file's, else $LANG)",
    )
    parser.add_argument(
        "--reprogram-palette", action="store_true",
        help="rewrite the terminal's sixteen colour registers to the DOS "
             "palette for as long as Navigator runs -- the only thing that "
             "helps on a terminal that names no other colours",
    )
    parser.add_argument(
        "--direction", choices=("auto", "ltr", "rtl"), default=None,
        help="which way the screen reads: mirrored for a right-to-left "
             "language's catalogue, or as said (default: the settings file's, else auto)",
    )
    parser.add_argument(
        "--bidi", choices=("app", "words"), default=None,
        help="how right-to-left text is sent: laid out by Navigator (`app'), "
             "or with each word reversed for kitty to turn back (`words') "
             "(default: NAVKIT_BIDI, else detected)",
    )
    parser.add_argument(
        "--dim-modal", action=argparse.BooleanOptionalAction, default=None,
        help="paint what lies behind a dialog faint while the dialog is open "
             "(default: the settings file's, else on; experimental)",
    )
    parser.add_argument(
        "--on-error", choices=("dialog", "crash"), default=None,
        help="what an unexpected error does: show a box with its traceback, "
             "or quit printing it (default: the settings file's, else dialog); "
             "either way it is appended to errors.log beside the database",
    )
    parser.add_argument(
        "--no-plugins", action="store_true",
        help="start without any plugin (the ones named in the navigator.plugins "
             "entry points and the plugins/ directory beside navigator.ini)",
    )
    parser.add_argument(
        "--plugin-dev", metavar="DIR", type=Path, action="append", default=[],
        help="also load the plugins in DIR (each a package with a plugin.toml), "
             "for this session: a plugin being written",
    )
    parser.add_argument(
        "--config", metavar="PATH", type=Path, default=None,
        help=f"the settings file to read and save (default: {config_path()})",
    )
    parser.add_argument(
        "--database", metavar="PATH", type=Path, default=None,
        help=f"the database histories are kept in (default: {database_path()})",
    )
    parser.add_argument(
        "-e", "--edit", action="append", default=[], metavar="FILE",
        help="open FILE in the editor at the start, as F4 does (repeatable; "
             "a new name is created by saving)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """The ``nav`` command on *argv* (``sys.argv``'s by default): ``nav plugin VERB``, or Navigator itself.
    Returns the exit status."""
    arguments = sys.argv[1:] if argv is None else argv
    # Before anything is spawned: the AppImage runtime's variables are not
    # for the programs Navigator starts (navigator.lib.system.bundle).
    bundle.adopt()
    # ``nav plugin VERB ...`` -- not ``nav plugin``, a directory of that name.
    if arguments[:1] == ["plugin"]:
        from navigator.lib.plugins import cli

        if cli.wants(arguments):
            return cli.main(arguments[1:])
    parser = argument_parser()
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    edit = []
    for text in args.edit:
        if "://" in text:
            parser.error(f"--edit: {text}: only a file on this computer")
        path = Path(text).expanduser().resolve()
        if path.is_dir():
            parser.error(f"--edit: {text} is a directory")
        if not path.parent.is_dir():
            parser.error(f"--edit: no directory {path.parent}")
        edit.append(path)

    if args.list_themes:
        print("\n".join(theme_names()))
        return 0
    # Every program the console starts carries MARKER, so finding it means this
    # is a command typed inside a running Navigator; another terminal never has
    # it, which keeps this per session rather than a lock.  A departure: DN's
    # loader numbered nested copies (DNNumber) and let them run, but here one
    # would only draw itself inside the other's console.  `NAVIGATOR= nav'
    # still forces it.
    if os.environ.get(MARKER):
        print(
            "nav: Navigator is already running in this terminal; "
            "press Ctrl+O to return to it",
            file=sys.stderr,
        )
        return 1
    load_settings(args.config)
    # First, so a failure from here on -- and a hard crash, through
    # faulthandler -- leaves a record even when the screen it was on is gone.
    # Beside the database, as ``--on-error``'s help says: ``--database``'s
    # file moves it with it.
    errorlog.open_log(errorlog.default_path(args.database))
    # extensions.ini, viewers.ini, editors.ini, quickrun.ini, highlight.ini and
    # menu.ini beside it, written from their templates when missing, as
    # navigator.ini is.
    for problem in seed_associations():
        print(f"nav: {problem}", file=sys.stderr)
    # Plugins removed since the last start, with their data when asked: on
    # the files, before the key bindings and the database are read.
    if not args.no_plugins:
        apply_plugin_removals(args.database)
    load_keybindings()
    open_database(args.database)
    try:
        seed_bookmarks()
    except sqlite3.Error as error:
        print(f"nav: bookmarks: {error}", file=sys.stderr)
    # Startup's *Clear history*, as DN cleared its at the first start.
    if SETTINGS.startup.clear_history:
        try:
            clear_histories()
        except sqlite3.Error as error:
            print(f"nav: histories: {error}", file=sys.stderr)
    # A flag is this session's alone: it wins over the settings file and is
    # never written back to it.
    language.install((SETTINGS.path or config_path()).parent)
    # After the catalogues, so a plugin's are over Navigator's; before the
    # language is applied, so they are read; and before the app, so what it
    # subscribes to is there when the first window opens.
    plugins = load_plugins(disabled=args.no_plugins, dev_folders=args.plugin_dev)
    language.apply(args.language if args.language is not None else SETTINGS.interface.language)
    appearance = SETTINGS.appearance
    if args.theme is not None:
        theme = args.theme
        try:
            theme_path(theme)
        except LookupError as exc:
            parser.error(str(exc))
    else:
        theme = appearance.theme
        try:
            theme_path(theme)
        except LookupError as exc:
            print(f"nav: {SETTINGS.path}: {exc}; using {DEFAULT_THEME}", file=sys.stderr)
            theme = DEFAULT_THEME
    # The user's palette (Options > Colors) goes over the theme it was made
    # over, and only that one.
    # The parsed sheet is kept for the next start: ~11 ms of ~0.3 s.
    scheme_module.CACHE_DIR = cache_dir() / "stylesheets"
    scheme, problem = user_scheme(theme, unmarked=appearance.theme)
    if problem is not None:
        print(f"nav: {problem}; the palette is left out", file=sys.stderr)
    # A plugin's stylesheet that would not load (``scheme.register_sheet``).
    for problem in scheme_module.SHEET_PROBLEMS:
        print(f"nav: {problem}", file=sys.stderr)

    # A theme that names its colours is transcribing a palette that left the
    # VGA registers alone, so `blue' means the value that adapter held and not
    # whatever this terminal calls blue -- which is why Navigator pins by
    # default where navkit, knowing nothing of DOS, does not.  Precedence runs
    # flag, then NAVKIT_PALETTE, then the settings file, then that default;
    # `detect' weighs the environment against the file's answer, and an
    # explicit flag is applied over what it decides.
    # The terminal's charset, over the locale and NAVKIT_CHARSET: stated before
    # `detect', since the glyph tier follows from what the charset can draw.
    if args.charset is not None:
        from navkit.capabilities import charset_named

        if charset_named(args.charset) is None:
            parser.error(f"--charset: {args.charset!r} is no character set a terminal can use")
        os.environ["NAVKIT_CHARSET"] = args.charset
    info = TerminalInfo.detect(
        is_tty=is_a_tty(sys.stdin, sys.stdout),
        palette=VGA_PALETTE if appearance.palette == "dos" else None,
        glyphs=tier_named(appearance.glyphs),
        colors=depth_named(appearance.colors),
    )
    if args.palette is not None:
        info = replace(
            info, palette=VGA_PALETTE if args.palette == "dos" else None
        )
    # Same three-step precedence for the character repertoire, and the same
    # reason for spelling it out: `detect' has already weighed NAVKIT_GLYPHS
    # against what it found, so the flag is applied over that answer.
    if args.glyphs is not None and args.glyphs != "auto":
        info = replace(info, glyphs=tier_named(args.glyphs, info.glyphs))
    # And for the colour depth, over NAVKIT_COLORS.
    if args.colors is not None and args.colors != "auto":
        info = replace(info, colors=depth_named(args.colors, info.colors))
    # And how right-to-left text is sent, over NAVKIT_BIDI.
    if args.bidi is not None:
        info = replace(info, bidi=args.bidi)
    # And how a picture is drawn, over NAVKIT_GRAPHICS: named, nothing is asked.
    if args.graphics is not None and args.graphics != "auto":
        graphics = "" if args.graphics == "none" else args.graphics
        info = replace(info, graphics=graphics, probe_graphics=False)
    terminal = Terminal(info=info, reprogram_palette=args.reprogram_palette)

    left = _start_directory(args.left) if args.left else Path.cwd()
    right = _start_directory(args.right) if args.right else left
    dim_modal = appearance.dim_modal if args.dim_modal is None else args.dim_modal
    app = Navigator(left, right, scheme, terminal=terminal, dim_modal=dim_modal,
                    given=bool(args.left), theme=theme, on_error=args.on_error, edit=edit)
    app.plugins = plugins
    app.marks = appearance.marks if args.marks is None else args.marks
    app.direction = args.direction if args.direction is not None else SETTINGS.interface.direction
    app.run()
    failures = getattr(app, "shutdown_failures", 0)
    if failures:
        print(tr_n("nav: {n} clean-up step failed on the way out; see {log}",
                   "nav: {n} clean-up steps failed on the way out; see {log}",
                   failures).format(n=failures, log=errorlog.PATH),
              file=sys.stderr)
    if getattr(app, "restart_requested", False):
        restart_process()
    return 0


def restart_process() -> None:
    """Navigator again in this process, started as it was: the interpreter's
    own arguments too (``/usr/bin/nav``'s ``-sP -c ...``, which puts the
    private directory on ``sys.path``), and :data:`RESTARTED` in
    the environment, so the new one takes back the desktop this one left
    (``Navigator._restore_desktop``).  Called once the terminal is put back."""
    sys.stdout.flush()
    sys.stderr.flush()
    arguments = [sys.executable, *getattr(sys, "orig_argv", sys.argv)[1:]]
    os.execve(sys.executable, arguments, {**bundle.restore_environment(os.environ), RESTARTED: "1"})


def _start_directory(text: str) -> Any:
    """A directory given on the command line: a path made absolute, or a
    URL on another drive (``sftp://host/dir``), taken as it is."""
    from navigator.lib.drives import Location

    if "://" in text:
        location = Location.parse(text)
        if not location.is_local:
            return location
        return location.local.expanduser().resolve()
    return Path(text).expanduser().resolve()


if __name__ == "__main__":
    raise SystemExit(main())
