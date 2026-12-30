"""Driving Navigator in a test: a terminal that records, actions run once the
loop is live, waits that fail instead of hanging -- and, for a plugin's own
tests, a sandbox and the plugin loaded the way Navigator loads it.

Navigator's own suite imports these (``tests/conftest.py``); a plugin's tests
import them from here, with whatever test runner they use::

    from pathlib import Path

    from navigator.testing import Sandbox, Until, plugin_app, run_app

    PACKAGE = Path(__file__).resolve().parent.parent / "navigator_plugin_hello"

    def test_the_menu_item(tmp_path):
        with Sandbox(tmp_path):
            app = plugin_app(PACKAGE)
            run_app(app, [Until(lambda a: a.plugins.get("hello").state == "started"), ...])

Nothing here needs pytest.  The application takes over a real tty, which a
test cannot provide, so it runs against :class:`FakeTerminal` and is driven
with ``Application.post_event``.
"""

from __future__ import annotations

import asyncio
import faulthandler
import os
import sys
import time
from pathlib import Path
from typing import Any

from navkit.application import Application
from navkit.capabilities import FULL, TerminalInfo
from navkit.events import Event
from navkit.reactive import SCHEDULER, flush_effects

__all__ = ["FakeTerminal", "IDLE", "LISTED", "Sandbox", "Until", "awaited", "handled", "plugin_app", "run_app",
           "settle", "started", "wait_until"]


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
        """Record that the application started the terminal."""
        self.started = True

    def stop(self) -> None:
        """Record that the application stopped the terminal."""
        self.stopped = True

    def suspend(self) -> None:
        """Record that the terminal was handed to a child program."""
        self.suspended = True

    def resume(self) -> None:
        """Record that the terminal came back from a child program."""
        self.suspended = False

    def write_bytes(self, data: bytes) -> None:
        """Keep *data*, written raw, in ``relayed``."""
        self.relayed.append(data)

    def set_title(self, title: str) -> None:
        """Keep the window title asked for in ``title``."""
        self.title = title

    def bell(self) -> None:
        """Count a bell in ``bells``."""
        self.bells += 1

    def set_clipboard(self, text: str, *, primary: bool = False) -> None:
        """Keep what was copied in ``clipboard``, as ``(text, primary)``."""
        self.clipboard.append((text, primary))

    def notify(self, title: str, body: str, *, kind: str | None = None) -> bool:
        """Keep the notification in ``notifications``; always shown."""
        self.notifications.append((title, body, kind))
        return True

    def query_clipboard(self, *, primary: bool = False) -> None:
        """Keep the clipboard read asked for in ``clipboard_queries``."""
        self.clipboard_queries.append(primary)

    def read(self, size: int = 0) -> bytes:
        """Nothing: no key ever arrives this way."""
        return b""

    def write(self, text: str) -> None:
        """Hold *text* until the next :meth:`flush`."""
        if text:
            self._pending.append(text)

    def flush(self) -> None:
        """Make what was written since the last flush one entry of ``frames``."""
        if self._pending:
            self.frames.append("".join(self._pending))
            self._pending = []

    @property
    def painted(self) -> str:
        """Everything painted so far, as one string."""
        return "".join(self.frames)


class Until:
    """A ``run_app`` action that waits until ``predicate(app)`` holds.

    For work that runs on a thread -- a file read, a search -- whose end is
    not a fixed number of steps away.  Fails the test if *timeout* passes
    first, rather than letting the next action act too soon.
    """

    def __init__(self, predicate, timeout: float = 2.0) -> None:
        self.predicate = predicate
        self.timeout = timeout
        #: Which of the actions it was, once it timed out (said in the failure).
        self.step: int | None = None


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
        for place, action in enumerate(actions):
            if isinstance(action, Until):
                loop = asyncio.get_running_loop()
                deadline = loop.time() + action.timeout
                while not action.predicate(app):
                    if loop.time() > deadline:
                        # Its place, never actions.index(): IDLE and LISTED are one object
                        # used many times, and index() names the first of them.
                        action.step = place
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


# -- a plugin's tests ----------------------------------------------------------------------------------


class Sandbox:
    """What a plugin's test needs so that it touches nothing of the user's:
    every XDG directory under *base* (``navigator.ini``, the store, the
    caches, the Trash), the default settings, an empty in-memory database,
    English, no hook subscriber, an empty Undo -- put back as they were on
    the way out.  A context manager::

        with Sandbox(tmp_path):
            ...

    It is what Navigator's own suite does around every test (``tests/conftest.py``),
    for a test runner of the plugin's choosing."""

    XDG = ("CONFIG", "DATA", "CACHE", "STATE")

    def __init__(self, base: Path) -> None:
        self.base = Path(base)
        self._environment: dict[str, str | None] = {}
        self._path: list[str] = []

    def __enter__(self) -> Sandbox:
        from navkit import i18n
        from navkit.database import DATABASE
        from navkit.hooks import HOOKS
        from navigator.lib.file_ops.undo import UNDO
        from navigator.settings import SETTINGS

        for name in (*(f"XDG_{each}_HOME" for each in self.XDG), "XDG_DATA_DIRS"):
            self._environment[name] = os.environ.get(name)
            os.environ[name] = str(self.base / name.lower().removeprefix("xdg_").removesuffix("_home"))
        self._path = list(sys.path)
        i18n.LOCALE.code = i18n.SOURCE
        i18n._CACHE.clear()
        i18n._PLAIN.clear()
        HOOKS.clear()
        UNDO.clear()
        SETTINGS.reset()
        SETTINGS.path = None
        # A failure fails the test rather than opening a box nobody answers;
        # what this machine has mounted is no test's business.
        SETTINGS.system.on_error = "crash"
        SETTINGS.system.desktop_vfs = "off"
        DATABASE.open()
        return self

    def __exit__(self, *exc: Any) -> None:
        from navkit.database import DATABASE
        from navkit.hooks import HOOKS
        from navigator.lib.file_ops.undo import UNDO
        from navigator.settings import SETTINGS

        DATABASE.close()
        HOOKS.clear()
        UNDO.clear()
        SETTINGS.reset()
        added = [entry for entry in sys.path if entry not in self._path]
        sys.path[:] = [entry for entry in sys.path if entry not in added]
        for name, module in list(sys.modules.items()):
            where = getattr(module, "__file__", None) or ""
            if any(where.startswith(entry.rstrip("/") + "/") for entry in added):
                del sys.modules[name]
        for name, value in self._environment.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value


def plugin_app(package: Path, *, size: tuple[int, int] = (100, 30), directory: Path | None = None,
               strict: bool = True) -> Any:
    """A ``Navigator`` on a :class:`FakeTerminal` of *size*, with the plugin
    whose package is *package* (the directory holding its ``plugin.toml``)
    found and registered by Navigator's own loader -- started, and stopped,
    by :func:`run_app` as Navigator does.  Its panels open on *directory*
    (else the package's parent).  With *strict*, a
    plugin that did not register is ``AssertionError`` with the loader's
    reason.  Use it inside a :class:`Sandbox`."""
    from navigator.__main__ import Navigator
    from navigator.lib.plugins import Plugins

    package = Path(package).resolve()
    found = Plugins.discover(folder=package.parent, entry_points=[])
    found.items = [record for record in found.items if record.source == str(package)]
    if not found.items:
        raise AssertionError(f"{package} is not a plugin package: no plugin.toml there")
    found.register()
    record = found.items[0]
    if strict and record.state != "registered":
        raise AssertionError(f"plugin {record.name} did not register: {record.state}: {record.error}")
    place = directory or package.parent
    width, height = size
    app = Navigator(place, place, terminal=FakeTerminal(width, height))
    app.plugins = found
    return app
