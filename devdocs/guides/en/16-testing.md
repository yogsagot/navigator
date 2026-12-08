# Testing

Navigator's tests run the real application headless: a fake terminal records what would be painted, and events are
posted to the loop instead of typed. Everything here is in [`navigator.testing`](../../reference/navigator/testing.md),
which `tests/conftest.py` re-exports and plugins import directly.

## Running the tests

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` exits 0 whatever the result: read the summary line.

## A headless Navigator

Build `Navigator` with a [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) and hand it to
[`run_app()`](../../reference/navigator/testing.md#run_app) with a list of actions. `run_app` starts the loop, applies the
actions in order, then exits the application and returns.

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

Inside Navigator's own suite the autouse fixtures in `tests/conftest.py` already do what `Sandbox` does (an empty
`:memory:` database, default settings, XDG directories under `tmp_path`, no hook subscribers), so a test there only
builds the app:

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## Actions

Each action is one of:

| Action | What `run_app` does |
|---|---|
| an `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | posts it, then waits until it is handled and painted |
| a callable taking the app | calls it on the loop, then waits the same way |
| an [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | waits until `predicate(app)` holds; fails the test after the timeout |

Keys are named as in key tables: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. A typed
character needs its text: `KeyEvent("n", "n")`.

Events posted from one callable land in one batch, which is how "one frame per batch" is tested. An exception in an
action fails the test with that exception. `run_app` returns what `app.exit(result)` was given.

## Waiting for work on a thread

`run_app` waits for posted events, not for work an event only started: a file read, a copy, a dialog a handler
spawned. Wait on the result with `Until`, never with a guessed number of empty steps.

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle): every task `spawn` started has ended. Not for a dialog left open,
  which never ends by itself.
- [`LISTED`](../../reference/navigator/testing.md#listed): every panel's listing has landed. Use it after moving a panel,
  re-sorting it or filling it with a search.
- `app.modal` is the dialog on top, or None.

## Driving the loop yourself

For a longer conversation with the app, run `run_async()` in your own coroutine and wait with
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
and [`handled()`](../../reference/navigator/testing.md#handled):

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

`handled(app)` waits until every posted event is handled and painted: what to wait for when a key is meant to change
nothing you can see.

## Testing a widget or a model directly

Without a running loop, nothing drains the queue of reactive effects. A test that changes a widget's model directly
calls [`settle()`](../../reference/navigator/testing.md#settle) between acting and asserting, as the loop would between
batches:

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

A widget's effects start in `mounted()`, so it has to be in a live tree first: make it the root of an `Application`
on a fake terminal.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

Tests going through `run_app` never need `settle()`. To call one async handler directly, `awaited(coro)` runs it to
completion.

## Frames or renders

`FakeTerminal.frames` gets one entry per flush that wrote something; `FakeTerminal.painted` is all of them joined. A
widget's own render count is the number of paint passes. A pass that changes no cell writes nothing, so the two
differ: assert on the one you mean.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

`FakeTerminal` also records what an application asks of a terminal: `bells`, `clipboard`, `notifications`, `title`.

## The database in tests

Every test gets an empty `:memory:` database (the `_fresh_database` fixture; `Sandbox` does the same). Models are used
as in the application, through their class:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nothing a test writes reaches `~/.local/state/navigator/navigator.db`; only `main()` opens a file.

## Flushing out races

Two environment variables make thread timing hostile, so a test that counts on luck fails every time instead of once
in a hundred runs:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` delays everything sent to a thread pool (`asyncio.to_thread`, `Background`) and
  every thread of navkit's, navml's or Navigator's. Run it after writing a test that opens, reads, saves or lists
  anything.
- `NAVIGATOR_SLOW_SCANS=1` adds the panels' directory scans. A test that fails only with it needs a `LISTED`.

## On a real terminal

What a fake terminal cannot show (raw mode, the escape codes actually sent, `SIGWINCH`) is tested by running
`python -m navigator` on a pty. `tests/test_pty_end_to_end.py` does it and is skipped unless asked for:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

The pattern: fork on a pty, set its size, write key bytes, read what comes back and feed it to `pyte`.

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

Give the child its own `--database` and `--config`, and an environment whose `HOME` and `XDG_*` point into a temporary
directory, so it touches nothing of yours.
