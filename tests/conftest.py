"""Shared test helpers.

The application takes over a real tty, which a test cannot provide, so tests
run it against :class:`FakeTerminal` and post events directly with
``Application.post_event``.
"""

from __future__ import annotations

import asyncio
import faulthandler
import time
from pathlib import Path

import pytest

from navkit.application import Application
from navkit.capabilities import FULL, TerminalInfo
from navkit.events import Event
from navkit.reactive import SCHEDULER, flush_effects
from navkit.screen import Surface
from navkit.style import Style
from navkit.widget import Widget

ROOT = Path(__file__).resolve().parent.parent


class FakeTerminal:
    """A terminal that records what would have been written.

    ``frames`` holds one entry per flush, so its length is the number of
    repaints the application actually performed.
    """

    def __init__(
        self, width: int = 40, height: int = 10, info: TerminalInfo | None = None
    ):
        # Full capability by default, so a test asserting on painted escapes
        # sees what the styles say and not what the environment running the
        # suite allows.  Pass a TerminalInfo to assert on the downgrade.
        self.info = info or FULL
        self.size = (width, height)
        self.is_tty = False
        self.input_fd = -1
        self.frames: list[str] = []
        self.started = False
        self.stopped = False
        self.title: str | None = None
        #: How many times the bell was rung.
        self.bells = 0
        #: What was copied, as ``(text, primary)``, and which reads were asked for.
        self.clipboard: list[tuple[str, bool]] = []
        self.clipboard_queries: list[bool] = []
        #: Desktop notifications asked for, as ``(title, body, kind)``.
        self.notifications: list[tuple[str, str, str | None]] = []
        #: Between suspend() and resume(), and what was written raw meanwhile.
        self.suspended = False
        self.relayed: list[bytes] = []
        self._pending: list[str] = []

    def start(self) -> None:
        self.started = True

    def stop(self) -> None:
        self.stopped = True

    def suspend(self) -> None:
        self.suspended = True

    def resume(self) -> None:
        self.suspended = False

    def write_bytes(self, data: bytes) -> None:
        self.relayed.append(data)

    def set_title(self, title: str) -> None:
        self.title = title

    def bell(self) -> None:
        self.bells += 1

    def set_clipboard(self, text: str, *, primary: bool = False) -> None:
        self.clipboard.append((text, primary))

    def notify(self, title: str, body: str, *, kind: str | None = None) -> bool:
        self.notifications.append((title, body, kind))
        return True

    def query_clipboard(self, *, primary: bool = False) -> None:
        self.clipboard_queries.append(primary)

    def read(self, size: int = 0) -> bytes:
        return b""

    def write(self, text: str) -> None:
        if text:
            self._pending.append(text)

    def flush(self) -> None:
        if self._pending:
            self.frames.append("".join(self._pending))
            self._pending = []

    @property
    def painted(self) -> str:
        """Everything painted so far, as one string."""
        return "".join(self.frames)


class RecordingWidget(Widget):
    """A widget that fills its area and remembers the events it received."""

    def __init__(self, fill: str = ".", **kwargs):
        super().__init__(**kwargs)
        self.fill_char = fill
        self.keys: list[str] = []
        self.mice: list[tuple[int, int]] = []
        self.doubles: list[tuple[int, int]] = []
        self.renders = 0
        self.handles = True

    def render(self, surface: Surface) -> None:
        self.renders += 1
        # From 0, 0: the surface already covers exactly this widget.
        surface.fill(0, 0, self.width, self.height, self.fill_char, self.style)

    async def on_key(self, event) -> bool:
        self.keys.append(event.name)
        self.invalidate()
        return self.handles

    async def on_mouse_click(self, event) -> bool:
        self.mice.append((event.x, event.y))
        self.invalidate()
        return self.handles

    async def on_double_click(self, event) -> bool:
        # Separate from `mice': a double-click is delivered *as well as* the
        # press that completed it, so a test wants to see the two apart.
        self.doubles.append((event.x, event.y))
        self.invalidate()
        return self.handles


class Until:
    """A ``run_app`` action that waits until ``predicate(app)`` holds.

    For work that runs on a thread -- a file read, a search -- whose end is
    not a fixed number of steps away.  Fails the test if *timeout* passes
    first, rather than letting the next action act too soon.
    """

    def __init__(self, predicate, timeout: float = 2.0) -> None:
        self.predicate = predicate
        self.timeout = timeout


# Until everything ``spawn`` started has ended: a save, a copy, any command whose
# work goes to a thread.  Its file can be on disk while the task is still running,
# and what follows the write -- the text marked unchanged, the bell -- lands only
# once the task is done, so a fixed number of steps waits long enough only on a
# fast machine.  Not for work left waiting on a dialog, which never ends by itself.
IDLE = Until(lambda app: not app._tasks)


def _listed(app) -> bool:
    """No panel has a read in flight: every directory moved to, re-read or
    re-sorted is listed.  A local listing normally lands within ``SCAN_GRACE``
    in the step that asked for it; on a loaded machine it lands later."""
    from navigator.widgets.manager.panel.panel import Panel

    # An effect may yet ask for a read -- a search's result shown, a sort
    # changed -- so nothing queued counts as nothing in flight.
    if app.busy or SCHEDULER.pending:
        return False
    stack = [app.root]
    while stack:
        widget = stack.pop()
        if isinstance(widget, Panel) and widget._pending is not None:
            return False
        stack.extend(widget.children)
    return True


# Until every panel's directory read has landed (``NAVIGATOR_SLOW_SCANS`` finds
# the tests that need it).
LISTED = Until(_listed)


def run_app(
    app: Application,
    actions=(),
    *,
    settle: float = 0.02,
    timeout: float | None = None,
):
    """Run *app* until it exits, applying *actions* once the loop is live.

    Each action is either an :class:`~navkit.events.Event` to post, an
    :class:`Until` to wait on, or a callable taking the application.  The
    application is asked to exit after the last action unless it already
    stopped on its own.

    *timeout* is how long a stuck loop is given before the test fails: five
    seconds over what the driver spends by design -- a *settle* after every
    step, and each :class:`Until`'s own wait -- unless given.  It was a flat
    five once, and two hundred keys' settles were four of them: a loaded
    machine took the fifth and the test failed with nothing wrong.
    """
    actions = list(actions)
    if timeout is None:
        waits = sum(action.timeout if isinstance(action, Until) else settle for action in actions)
        timeout = 5.0 + settle + waits

    waited_out: list[Until] = []
    failed: list[BaseException] = []

    async def drive() -> None:
        # An action that raises would otherwise end this task unnoticed and
        # leave the application running into the timeout, hiding the error.
        try:
            await actions_then_exit()
        except Exception as error:
            failed.append(error)
            app.exit()

    async def actions_then_exit() -> None:
        await asyncio.sleep(settle)
        for action in actions:
            if isinstance(action, Until):
                loop = asyncio.get_running_loop()
                deadline = loop.time() + action.timeout
                while not action.predicate(app):
                    if loop.time() > deadline:
                        action.step = actions.index(action)
                        waited_out.append(action)
                        app.exit()
                        return
                    await asyncio.sleep(0.005)
                continue
            if isinstance(action, Event):
                app.post_event(action)
            else:
                action(app)
            await asyncio.sleep(settle)
            # What was posted handled and painted before the next step looks:
            # on a loaded machine the sleep alone can end with it still queued.
            loop = asyncio.get_running_loop()
            deadline = loop.time() + 2.0
            while app.is_running and app.busy and loop.time() < deadline:
                await asyncio.sleep(0.002)
        if app.is_running:
            app.exit()

    async def main():
        driver = asyncio.ensure_future(drive())
        try:
            return await app.run_async()
        finally:
            driver.cancel()

    # A loop blocked on its own thread past the deadline is cancelled only once
    # it lets go, wherever it next waits -- so the traceback says nothing.
    # Every thread's stack at the deadline, into the test's captured stderr, does.
    faulthandler.dump_traceback_later(timeout)
    try:
        result = asyncio.run(asyncio.wait_for(main(), timeout))
    finally:
        faulthandler.cancel_dump_traceback_later()
    if failed:
        raise failed[0]
    if waited_out:
        # Which wait: a test has several, and the line alone does not say.
        late = waited_out[0]
        code = getattr(late.predicate, "__code__", None)
        where = f"{getattr(late.predicate, '__name__', late.predicate)} at line {code.co_firstlineno}" if code else ""
        raise AssertionError(f"Until: still waiting after {late.timeout}s (step {getattr(late, 'step', '?')}: {where})")
    return result


def awaited(coro):
    """Run one awaitable to completion, for a test calling a handler directly.

    Every event handler is ``async def``, so a test that reaches past the
    event loop -- ``awaited(root.dispatch_key(KeyEvent("a")))`` -- needs a loop
    of its own.  ``asyncio.run`` rather than a pytest plugin: the project
    carries one runtime dependency and pytest alone for development, and this
    is one line.
    """
    return asyncio.run(coro)


async def wait_until(predicate, timeout: float = 2.0) -> None:
    """Inside a test's own coroutine: wait until *predicate* holds -- a box
    up, a box gone, a caption painted -- rather than sleeping a guessed time,
    which a loaded machine outlasts.  ``AssertionError`` after *timeout*."""
    end = time.monotonic() + timeout
    while not predicate():
        if time.monotonic() > end:
            raise AssertionError(f"timed out after {timeout}s waiting for {getattr(predicate, '__name__', predicate)}")
        await asyncio.sleep(0.01)


async def handled(app, timeout: float = 2.0) -> None:
    """Every event :meth:`Application.post_event` queued handled and painted
    (``Application.busy``): what to wait for when a key is meant to change
    nothing new -- a dialog staying up, a mark toggled -- so there is no state
    to wait for.  Not work an event only started: a box a handler spawns
    opens later, so wait for the box itself (:func:`wait_until`)."""
    await asyncio.sleep(0)
    await wait_until(lambda: not app.busy, timeout)


async def started(app, *panels, timeout: float = 2.0) -> None:
    """A test driving ``run_async`` itself: the application running and
    painted once, and each of *panels* done reading its directory (its rows
    there, ``scanning`` off) -- what a guessed sleep after starting the loop
    stood for, and what a test putting the cursor on a file next needs."""
    await wait_until(lambda: app.is_running and bool(getattr(app.terminal, "frames", True))
                     and all(panel.items and not panel.scanning for panel in panels), timeout)


def settle() -> None:
    """Run the effects a change has queued, as the event loop would.

    Only needed by tests that drive a widget's model directly: with no
    application running, nothing is draining the shared scheduler, so a
    deferred reaction such as rescanning a directory has not happened yet.
    """
    flush_effects()


@pytest.fixture(autouse=True)
def _english():
    """Every test speaks English with no catalogues: the language is shared."""
    from navkit import i18n

    sources = list(i18n._SOURCES)
    i18n._SOURCES.clear()
    i18n._CACHE.clear()
    i18n._PLAIN.clear()
    i18n.LOCALE.code = i18n.SOURCE
    yield
    i18n.LOCALE.code = i18n.SOURCE
    i18n._SOURCES[:] = sources
    i18n._CACHE.clear()
    i18n._PLAIN.clear()


@pytest.fixture(autouse=True)
def _nothing_remembered():
    """Programs looked up and the mount table read are looked at again in
    every test: one test's fake ``udisksctl`` is not the next one's answer."""
    from navigator.lib.system import udisks, which

    which.forget()
    udisks.forget_mounts()
    yield
    which.forget()
    udisks.forget_mounts()


@pytest.fixture(scope="session")
def _first_find_answers():
    """Find File's and Replace in files' remembered answers as the session
    started, taken before any test has typed into either."""
    import copy

    from navigator.widgets.manager.find_file_dialog import find_file_dialog

    return {name: copy.deepcopy(getattr(find_file_dialog, name)) for name in ("_session", "_replace_session")}


@pytest.fixture(autouse=True)
def _nothing_on_the_clip(monkeypatch, _first_find_answers):
    """No test inherits another's Ctrl+C/Ctrl+X clip (a panel shows a line for
    it, which takes a row from every listing) nor its last Find File answers."""
    import copy

    from navigator.lib.file_ops.clip import CLIP
    from navigator.widgets.manager.find_file_dialog import find_file_dialog

    for name, value in _first_find_answers.items():
        monkeypatch.setattr(find_file_dialog, name, copy.deepcopy(value))
    CLIP.clear()
    yield
    CLIP.clear()


@pytest.fixture(autouse=True)
def _no_hook_subscribers():
    """No test's subscriber, loop or error sink is left to the next."""
    from navkit.hooks import HOOKS

    HOOKS.clear()
    yield
    HOOKS.clear()


@pytest.fixture(autouse=True)
def _plugin_registries():
    """Nothing a test registers -- a plugin's command, keys, section, window
    kind, scheme, reader, column... -- outlives it, and no plugin module it
    imported is found by the next (``navigator-plugins`` skill).  Each registry
    is put back as it was, in place: other modules hold the same objects."""
    import copy
    import sys

    from navkit import commands
    from navml.widgets.menu.context_menu import context_menu
    from navigator import settings
    from navigator.lib.appearance import filetypes, panel_extras, scheme
    from navigator.lib.config import associations, bookmarks, desktop_state, keybindings, usermenu
    from navigator.lib.drives import archive, location, sessions
    from navigator.lib.help import pages
    from navigator.lib.viewer import registry
    from navigator.widgets.drives.link_manager import link_manager
    from navigator.widgets.setup import added_pages

    held = [
        commands.EXTENSIONS, commands._ADDED, desktop_state.KINDS, scheme.PLUGIN_SHEETS, scheme.SHEET_PROBLEMS,
        pages.ROOTS, pages.TITLES, sessions.SCHEMES, sessions.PROTOCOLS, sessions.EXTRA_HINT, sessions.LINK_ENTRIES,
        location.AS_WRITTEN, archive.READERS, archive.READ_ONLY_KINDS, filetypes._archive_extras,
        associations.LAYERS, registry.VIEWERS, registry.MARKUP_FORMATS, panel_extras.COLUMNS,
        panel_extras.DECORATIONS, panel_extras.SORTS, panel_extras.ANNOTATORS, context_menu.CONTRIBUTIONS, bookmarks.PLACE_PROVIDERS, usermenu.LAYERS,
        added_pages.ADDED_PAGES, link_manager.FAMILIES,
    ]
    # A level deeper where a registry holds containers of its own (``_ADDED``, ``LAYERS``).
    kept = [copy.deepcopy(each) if each is commands._ADDED or each is associations.LAYERS else copy.copy(each)
            for each in held]
    sections, tables = settings.SECTIONS, keybindings.TABLES
    paths = list(sys.path)
    yield
    for each, was in zip(held, kept):
        if isinstance(each, dict):
            each.clear()
            each.update(was)
        elif isinstance(each, list):
            each[:] = was
        else:
            each.clear()
            each.update(was)
    for cls in settings.SECTIONS:
        if cls not in sections and hasattr(settings.SETTINGS, cls.name):
            delattr(settings.SETTINGS, cls.name)
    settings.SECTIONS, keybindings.TABLES = sections, tables
    filetypes._reindex_archives()
    associations.layer_revision += 1
    panel_extras._changed()
    # A test's plugins: the directories the loader put on ``sys.path``, and what was imported from them.
    added = [entry for entry in sys.path if entry not in paths]
    sys.path[:] = [entry for entry in sys.path if entry not in added]
    for name, module in list(sys.modules.items()):
        where = getattr(module, "__file__", None) or ""
        if any(where.startswith(entry.rstrip("/") + "/") for entry in added):
            del sys.modules[name]


@pytest.fixture(autouse=True)
def _quiet_scheduler():
    """Keep one test's queued effects out of the next one."""
    SCHEDULER.clear()
    yield
    SCHEDULER.clear()


@pytest.fixture(autouse=True)
def _nothing_in_background():
    """No operation one test sent to the background is left for the next."""
    from navigator.lib.system.background import BACKGROUND

    BACKGROUND.jobs = ()
    BACKGROUND.listener = None
    yield
    BACKGROUND.jobs = ()
    BACKGROUND.listener = None


#: ``NAVIGATOR_SLOW_THREADS=0.05 pytest`` delays every piece of work sent to a
#: thread by that many seconds before it starts: anything submitted to a
#: ``ThreadPoolExecutor`` -- a ``Background`` pool's job, ``asyncio.to_thread``,
#: ``loop.run_in_executor``, the viewer's fetchers -- and every
#: ``threading.Thread`` whose target is navkit's, navml's or Navigator's own.
#: A test that waits for the result with ``Until`` still passes; one that counts
#: on a fixed number of ``lambda a: None`` steps fails every time instead of once
#: a hundred runs under load.  The race detector for the rule in CLAUDE.md's
#: *Testing*; off by default.
#:
#: The panel's directory scans (the ``nav-scan`` pools) are left out unless
#: ``NAVIGATOR_SLOW_SCANS=1`` is set too: a listing waits ``SCAN_GRACE`` on the
#: loop, so a local directory shows in the step that opened it, and a delay past
#: that grace flags every test reading a panel just moved -- races that bite only
#: on a very loaded machine, kept for a pass of their own.
SLOW_THREADS = float(__import__("os").environ.get("NAVIGATOR_SLOW_THREADS") or 0)
SLOW_SCANS = bool(__import__("os").environ.get("NAVIGATOR_SLOW_SCANS"))

#: Whose threads are delayed: a third party's -- paramiko's, a test's FTP
#: server's -- start at once, so a server a test runs is listening in time.
_OWN_MODULES = ("navkit.", "navml.", "navigator.")


@pytest.fixture(autouse=True)
def _slow_threads(monkeypatch):
    if not SLOW_THREADS:
        yield
        return
    import concurrent.futures
    import functools
    import threading

    real_submit = concurrent.futures.ThreadPoolExecutor.submit
    real_run = threading.Thread.run

    from navigator.widgets.manager.panel import panel as panel_module

    # A scan delayed by about the grace would beat it one run and miss it the
    # next: well past it, every listing misses it, and one run finds every
    # test that counts on it.
    scan_delay = max(SLOW_THREADS, 3 * panel_module.SCAN_GRACE)

    def submit(self, fn, /, *args, **kwargs):
        prefix = getattr(self, "_thread_name_prefix", "") or ""
        delay = SLOW_THREADS
        if prefix.startswith("nav-scan"):
            if not SLOW_SCANS:
                return real_submit(self, fn, *args, **kwargs)
            delay = scan_delay

        def late(*a, **k):
            time.sleep(delay)
            return fn(*a, **k)
        return real_submit(self, late, *args, **kwargs)

    def owner(target) -> str:
        if isinstance(target, functools.partial):
            target = target.func
        return getattr(target, "__module__", None) or ""

    def run(self):
        # An executor's workers run ``concurrent.futures.thread._worker``, not
        # ours: what they run is delayed once, at ``submit``.
        if owner(getattr(self, "_target", None)).startswith(_OWN_MODULES):
            time.sleep(SLOW_THREADS)
        return real_run(self)

    monkeypatch.setattr(concurrent.futures.ThreadPoolExecutor, "submit", submit)
    monkeypatch.setattr(threading.Thread, "run", run)
    yield


@pytest.fixture(autouse=True)
def _nothing_to_undo():
    """File > Undo's history is the session's: empty around every test."""
    from navigator.lib.file_ops.undo import UNDO

    UNDO.clear()
    yield
    UNDO.clear()


@pytest.fixture(autouse=True)
def _fresh_database():
    """Every test gets an empty ``:memory:`` database: the one every model uses.

    That is what keeps one test's input history out of the next one, and every
    test off the disk -- ``main()`` is the only thing that opens a file.
    """
    from navkit.database import DATABASE
    from navml.history import HISTORY, MAX_ENTRIES

    DATABASE.open()
    # Navigator sizes the shared store from its settings; put it back.
    HISTORY.limit = MAX_ENTRIES
    # The last editor rectangle is a plain module value, like DN's TempBounds.
    from navigator.lib.config import file_history

    file_history.LAST_EDIT = None
    yield
    DATABASE.close()
    HISTORY.limit = MAX_ENTRIES


@pytest.fixture(autouse=True)
def _no_zoxide(monkeypatch):
    """No test tells the real zoxide where its panels went -- that database
    is the user's -- and none inherits where another found fzf or zoxide."""
    from navigator.lib.system import fuzzy

    monkeypatch.setattr(fuzzy, "add", lambda directory: None)
    fuzzy.forget()
    yield
    fuzzy.forget()


@pytest.fixture(autouse=True)
def _no_android_sdk(monkeypatch):
    """No test finds the developer's own Android SDK (``~/Android/Sdk``): adb
    is the fake on ``PATH`` or missing.  A test of the SDK lookup puts
    ``adb.sdk_dirs`` back (``adb.SDK_DIRS``)."""
    from navigator.lib.drives import adb

    monkeypatch.setattr(adb, "sdk_dirs", lambda: [])


@pytest.fixture(autouse=True)
def _double_clicks_whatever_the_load(monkeypatch):
    """Two presses a test posts one after the other are a double click however
    long the machine takes between them.  The window is real time (0.4 s), and
    ``run_app`` settles and paints between two actions: a loaded runner
    outlasted it, and the test saw two single clicks.  An application given
    its own ``double_click`` keeps it -- the tests of a slow pair."""
    from navkit.application import Application

    real = Application.__init__

    def init(self, *args, **kwargs):
        kwargs.setdefault("double_click", 60.0)
        real(self, *args, **kwargs)

    monkeypatch.setattr(Application, "__init__", init)


@pytest.fixture(autouse=True)
def _default_keys():
    """Every test starts from the keys the code binds: ``keybindings.ini``'s
    overrides live on the classes, and would outlast the test that made them."""
    from navkit.commands import restore_keys

    restore_keys()
    yield
    restore_keys()


@pytest.fixture(autouse=True)
def _no_directory_watches():
    """Every panel a test mounted stops watching its directory: an application
    a test leaves running unmounts nothing, and each watch holds an inotify
    instance, of which a user gets 128."""
    from navigator.lib.system import dirwatch

    yield
    dirwatch.shutdown()


@pytest.fixture
def wordstar():
    """The editor's WordStar keys, as ``keybindings_wordstar.ini`` binds them
    -- DN's ^K, ^Q and ^B commands and its Ctrl diamond -- for a test that
    presses them.  ``_default_keys`` takes them away again afterwards."""
    from navigator.lib.config import keybindings
    from navigator.__main__ import Navigator

    file = keybindings.presets_dir() / "keybindings_wordstar.ini"
    assert keybindings.load(Navigator, file) == []


@pytest.fixture(autouse=True)
def _default_settings(monkeypatch, tmp_path):
    """Every test starts from the default settings, and none can touch ``~/.config`` or the Trash.

    ``SETTINGS`` is shared like ``HISTORY``, and a setup dialog's OK saves to
    ``config_path()`` -- which ``XDG_CONFIG_HOME`` here points into the test's
    own temporary directory.

    Panels start in the simple mode, which the panel tests were written
    against; the shipped default, *Detailed*, is tested where it is chosen.
    """
    from navigator.lib.appearance import filetypes
    from navigator.settings import SETTINGS

    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    # Nor the user's Trash (navigator.lib.file_ops.trash).
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    # Nor the machine's installed applications (*Open with*'s *Other applications*).
    monkeypatch.setenv("XDG_DATA_DIRS", str(tmp_path / "data-dirs"))
    SETTINGS.reset()
    SETTINGS.panel_defaults.view_mode = "simple"
    # A failure fails the test rather than opening a box nobody answers; the
    # box is tested where it is chosen.
    SETTINGS.system.on_error = "crash"
    # F2 writes at once, as the editor tests were written against; *Confirm
    # file save* is tested where it is chosen.
    SETTINGS.confirmations.save = False
    # Del deletes a bookmark at once, as the bookmark tests were written
    # against; *Delete bookmark*'s question is tested where it is chosen.
    SETTINGS.confirmations.delete_bookmark = False
    # Nor the desktop's gio or KIO (navigator.lib.system.desktop): what this machine has
    # mounted is no test's business; its tests switch it on.
    SETTINGS.system.desktop_vfs = "off"
    # Nor udisks2, which Disk > Volumes asks with the desktop's plumbing off
    # (navigator.lib.system.udisks); its tests give it a udisksctl.
    from navigator.lib.system import udisks

    monkeypatch.setattr(udisks, "program", lambda which=None: None)
    filetypes.use_masks(filetypes.CATEGORIES)  # *Highlight groups*' masks, put in force by a Shell
    yield
    SETTINGS.reset()
    filetypes.use_masks(filetypes.CATEGORIES)


@pytest.fixture(autouse=True)
def _outside_navigator(monkeypatch):
    """Run as if from a plain terminal, even when pytest is started in nav's console.

    Navigator marks every child it starts, and ``main()`` refuses to run under
    that mark.
    """
    from navkit.process import MARKER

    monkeypatch.delenv(MARKER, raising=False)


@pytest.fixture(autouse=True)
def _repository_root(monkeypatch):
    """Run every test from the repository root, whatever pytest was started in.

    The generator tests name the shipped components by relative path
    (``navml/widgets/dialog/button/button.nml``) and the import tests start a
    subprocess that has to find ``navml`` on its own, so a run started from
    ``tests/`` -- an IDE's default -- would otherwise fail them in bulk.
    """
    monkeypatch.chdir(ROOT)


@pytest.fixture
def terminal() -> FakeTerminal:
    return FakeTerminal()


@pytest.fixture
def blue() -> Style:
    return Style(fg=7, bg=4)

def mounted(widget, *, size=(80, 24), stylesheet=None):
    """*widget* as the root of a live application, laid out and mounted.

    Needed because a widget's effects belong in ``mounted()`` rather than in
    ``__init__`` -- ``remove()`` disposes a subtree's effects, so anything
    that can be taken out and put back has to declare them where they will be
    declared again.  A detached widget therefore has *no* effects running, and
    a test that builds one and asserts on its model is asserting on a model
    that was never computed.

    The application is real but its terminal is not, so nothing is painted
    until something asks.  The widget is returned, not the application; reach
    it with ``widget.application`` when a test needs one.
    """
    from navkit.application import Application

    application = Application(
        widget, terminal=FakeTerminal(width=size[0], height=size[1])
    )
    if stylesheet is not None:
        application.stylesheet = stylesheet
    settle()
    return widget


def key_bar_hints(app) -> list[tuple[str, str]]:
    """The key bar's hints as ``(label, caption)``: the keys widgets name
    through ``key_hints()``, in the order the bar shows them."""
    from navigator.widgets.shell.keybar.keybar import Hint

    return [(key, item.title) for key, item, _, _ in app.shell.keybar.items() if isinstance(item, Hint)]
