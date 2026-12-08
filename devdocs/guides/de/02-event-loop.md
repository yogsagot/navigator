<!-- source: 211bd575d6ff -->
# Die Ereignisschleife

Alles läuft auf einer einzigen asyncio-Schleife, die [`Application`](../../reference/navkit/application.md#application)
gehört. Handler, Effekte, Timer und das Zeichnen kommen auf ihr abwechselnd an die Reihe; nur Arbeit mit Datenträgern
und Netzwerk geht an Threads.

## Starten und Beenden

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blockiert, bis
[`exit(result)`](../../reference/navkit/application.md#applicationexit) aufgerufen wird, und gibt `result` zurück.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) ist dasselbe als Koroutine, für einen
Aufrufer, der bereits eine Schleife hat.

## Ein Durchlauf der Schleife

Jeder Durchlauf nimmt **alle Ereignisse, die in der Warteschlange stehen** (einen Stapel), verteilt sie eines nach
dem anderen, führt die reaktiven Effekte aus, die sie eingereiht haben, und zeichnet dann **einen** Frame. Der Frame
wird mit dem letzten verglichen, sodass nur geänderte Zellen geschrieben werden. Ein Einfügen oder ein Ziehen mit der
Maus kostet ein Neuzeichnen, nicht eines pro Ereignis.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Ein Widget fordert ein Neuzeichnen mit [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) an; das
Zuweisen eines seiner reaktiven Attribute erledigt das für Sie.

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

## Ereignisse senden

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) reiht ein Ereignis ein, als hätte das Terminal
es geschickt. Es wird Teil des aktuellen Stapels. Aus einem anderen Thread verwenden Sie stattdessen
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handler sind `async def`

Jede `on_*`-Methode wird mit `await` aufgerufen und muss daher `async def` sein; ein einfaches `def` wird schon beim
Erzeugen der Klasse abgewiesen.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Lebenszyklus-Hooks, die dort, wo sie aufgerufen werden, nicht mit `await` aufgerufen werden können, haben keinen
`on_`-Namen: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) und
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sind gewöhnliche Methoden.

## Ein Handler startet Arbeit; er wartet nicht auf sie

Die Schleife zeichnet erst, wenn der Handler zurückkehrt. Ein Handler, der auf etwas wartet, das erst ein späterer
Tastendruck auflösen würde -- die Antwort eines Dialogs --, hält die Schleife fest: Der Dialog wird nie gezeichnet,
und die Taste kommt nie an. Starten Sie solche Arbeit mit [`spawn()`](../../reference/navkit/widget.md#widgetspawn)
und kehren Sie zurück.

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

`Dialog.execute()` löst eine Ausnahme aus, wenn es innerhalb eines Handlers mit `await` aufgerufen wird, statt zu
hängen. Ein gestarteter Task wird von der Anwendung festgehalten, beim Beenden abgebrochen, und eine Ausnahme aus ihm
wird wie die eines Handlers gemeldet.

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

## Timer

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ruft alle *seconds*
Sekunden einen `async`-Callback mit `await` auf; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
einmal. Beide geben ein [`Repeat`](../../reference/navkit/application.md#repeat) zurück, das sich mit `cancel()`
abbrechen lässt. Jeder Tick läuft wie ein Ereignis innerhalb eines Stapels, sodass danach die Effekte ausgeführt und
ein Frame gezeichnet wird.

Starten Sie den Timer eines Widgets in `mounted()` und brechen Sie ihn in `unmounting()` ab:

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

## Nichts, was auf einen Datenträger warten kann, läuft auf der Schleife

Ein langsamer Datenträger oder ein toter Netzwerk-Mount darf den Bildschirm nicht einfrieren. Lesen, Schreiben und
Auflisten gehen an einen Thread; die Schleife nimmt nur die Antwort entgegen. Einzelne billige Systemaufrufe auf
einem Pfad, den der Benutzer gerade genannt hat, sind die Ausnahme.

Für einen kleinen Lesevorgang eines Widgets verwenden Sie
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
ruft `func(*args)` in einem Thread auf, dann `done(outcome)` auf der Schleife, und weckt die Anwendung, damit die
Änderung gezeichnet wird. Läuft keine Anwendung, antwortet es sofort.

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

Der Thread darf nur einfache Werte anfassen, niemals ein reaktives Attribut oder ein Widget: Übergeben Sie das
Ergebnis an `done`.

Für eine lange Operation mit Fortschrittsfenster hat Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Es führt `func` in einem
Thread aus und öffnet das Fenster nur, wenn die Arbeit länger als einen Moment dauert; die Schaltfläche Abbrechen des
Fensters stoppt den [`Job`](../../reference/navigator/lib/system/job.md#job), den der Worker prüft.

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

Innerhalb eines gestarteten Tasks ist `await asyncio.to_thread(func)` die einfache Form, wenn kein Fenster gewünscht
ist.

## Wenn etwas fehlschlägt

Eine Ausnahme aus einem Handler, einem Effekt, einem Timer, einem gestarteten Task oder aus `render()` eines Widgets
geht an [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Standardmäßig hält die
Anwendung an, und [`run()`](../../reference/navkit/application.md#applicationrun) löst den Fehler aus, sobald das
Terminal wiederhergestellt ist. Überschreiben Sie
[`report_error()`](../../reference/navkit/application.md#applicationreport_error), um ihn anzuzeigen, und geben Sie
`True` zurück, um weiterzumachen, so wie Navigator es mit seinem Fehlerfenster tut.
