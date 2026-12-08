# The event loop

Everything runs on one asyncio loop, owned by [`Application`](../../reference/navkit/application.md#application).
Handlers, effects, timers and painting all take turns on it; only disk and network work goes to threads.

## Starting and stopping

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blocks until
[`exit(result)`](../../reference/navkit/application.md#applicationexit) is called and returns `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) is the same as a coroutine, for a caller
that already has a loop.

## One turn of the loop

Each turn takes **every event that is queued** (a batch), dispatches them one after another, runs the reactive
effects they queued, and then paints **one** frame. The frame is diffed against the last one, so only changed cells
are written. A paste or a mouse drag costs one repaint, not one per event.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

A widget asks for a repaint with [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); assigning one of
its reactive attributes does it for you.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.keys_seen = 0
        self.renders = 0

    def render(self, surface):
        self.renders += 1
        surface.draw_text(0, 0, str(self.keys_seen), self.style)

    async def on_key(self, event):
        self.keys_seen += 1
        self.invalidate()  # a plain attribute changed, so say so
        return True


def burst(app):
    for _ in range(5):  # posted together: one batch
        app.post_event(KeyEvent("a", "a"))


counter = Counter()
run_app(Application(counter, terminal=FakeTerminal()), [burst])
assert counter.keys_seen == 5
assert counter.renders == 2  # the first frame, then one for the whole batch
```

## Posting events

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) queues an event as if the terminal had sent it.
It joins the current batch. From another thread use
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) instead.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handlers are `async def`

Every `on_*` method is awaited, so it must be `async def`; a plain `def` is refused when the class is created.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Lifecycle hooks that cannot be awaited where they are called have no `on_` name:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) and
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) are plain methods.

## A handler starts work; it does not wait for it

The loop paints only after the handler returns. A handler that awaits something a later key press would resolve --
a dialog's answer -- holds the loop: the dialog is never painted and the key never arrives. Start such work with
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) and return.

```python
class Panel(Widget):
    async def on_key(self, event):
        if event.matches("f8"):
            self.spawn(self._erase())  # returns at once; the dialog opens in the next frame
            return True
        return False

    async def _erase(self):
        if await ConfirmDialog().execute(self.application):  # fine: not inside a handler
            ...
```

`Dialog.execute()` raises if it is awaited inside a handler, instead of hanging. A spawned task is kept by the
application, cancelled when it stops, and an exception from it is reported like a handler's.

<!-- test -->
```python
import asyncio

from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, Until, run_app


class Slow(Widget):
    status: str = reactive("idle")

    def render(self, surface):
        surface.draw_text(0, 0, self.status, self.style)

    async def on_key(self, event):
        self.status = "working"
        self.spawn(self._work())
        return True

    async def _work(self):
        await asyncio.sleep(0.05)
        self.status = "done"  # a reactive write: the next frame shows it


widget = Slow()
terminal = FakeTerminal()
run_app(Application(widget, terminal=terminal),
        [KeyEvent("x", "x"), Until(lambda app: widget.status == "done")])
assert "working" in terminal.frames[1]  # painted while the task was still asleep
```

## Timers

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) awaits an `async`
callback every *seconds*; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) once. Both
return a [`Repeat`](../../reference/navkit/application.md#repeat) to `cancel()`. Each tick runs inside a batch like an
event, so effects are flushed and one frame is painted after it.

Start a widget's timer in `mounted()` and cancel it in `unmounting()`:

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, Until, run_app


class Ticker(Widget):
    ticks: int = reactive(0)

    def mounted(self):
        self._repeat = self.application.call_every(0.01, self._tick)

    def unmounting(self):
        self._repeat.cancel()

    async def _tick(self):
        self.ticks += 1

    def render(self, surface):
        surface.draw_text(0, 0, f"{self.ticks} ticks", self.style)


ticker = Ticker()
run_app(Application(ticker, terminal=FakeTerminal()), [Until(lambda app: ticker.ticks >= 3)])
```

## Nothing that can wait on a disk runs on the loop

A slow disk or a dead network mount must not freeze the screen. Reading, writing and listing go to a thread; the
loop only takes the answer. Single cheap syscalls on a path the user just named are the exception.

For a widget's small read, use [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` calls `func(*args)` on a thread, then `done(outcome)` on the loop, and wakes the
application so the change is painted. With no application running it answers at once.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navkit.reactive import reactive
from navkit.widget import Widget
from navml.background import Background
from navigator.testing import FakeTerminal, Until, run_app

READS = Background("preview", workers=2)


class Preview(Widget):
    text: str = reactive("")

    def __init__(self, path, **kwargs):
        super().__init__(**kwargs)
        self.path = path

    def load(self):  # from a handler, an effect or mounted()
        READS.run(self, Path.read_text, self.path, done=self._arrived)

    def _arrived(self, outcome):  # on the loop
        try:
            self.text = outcome.result()
        except OSError as error:
            self.text = str(error)

    def render(self, surface):
        surface.draw_text(0, 0, self.text or "Reading...", self.style)


Path("notes.txt").write_text("first line")
preview = Preview(Path("notes.txt"))
run_app(Application(preview, terminal=FakeTerminal()),
        [lambda app: preview.load(), Until(lambda app: preview.text)])
assert preview.text == "first line"
```

The thread may touch plain values only, never a reactive attribute or a widget: hand the result to `done`.

For a long operation with a progress box, Navigator has
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). It runs `func` on a
thread and opens the box only if the work takes longer than a moment; the box's Cancel stops the
[`Job`](../../reference/navigator/lib/system/job.md#job), which the worker checks.

```python
from navigator.lib.system.job import Job, Stopped
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def _count_lines(self, path):  # spawned from a handler
    job = Job()
    job.position = job.total = 0  # what progress_box shows; a FileJob keeps them up to date
    job.cancellable = True

    def work():
        count = 0
        with open(path, "rb") as file:
            for count, _ in enumerate(file, 1):
                if job.stopped:
                    raise Stopped
        return count

    try:
        lines = await run_with_progress(self.application, work, job, lambda: progress_box(job, "Counting"))
    except Stopped:
        return
    ...
```

Inside a spawned task, `await asyncio.to_thread(func)` is the plain form when no box is wanted.

## When something fails

An exception from a handler, an effect, a timer, a spawned task or a widget's `render()` goes to
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). By default the application stops and
[`run()`](../../reference/navkit/application.md#applicationrun) raises the error once the terminal is restored. Override
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) to show it and return `True` to carry
on, as Navigator does with its error box.
