<!-- source: 211bd575d6ff -->
# Händelseloopen

Allt körs i en enda asyncio-loop, som ägs av [`Application`](../../reference/navkit/application.md#application).
Hanterare, effekter, timrar och ritning turas om i den; bara arbete mot disk och nätverk går till trådar.

## Start och stopp

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blockerar tills
[`exit(result)`](../../reference/navkit/application.md#applicationexit) anropas och returnerar `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) är detsamma som en korutin, för en
anropare som redan har en loop.

## Ett varv i loopen

Varje varv tar **alla händelser som står i kö** (en omgång, batch), skickar dem vidare en efter en, kör de reaktiva
effekter som de köade och ritar sedan **en** bildruta. Bildrutan jämförs med den förra, så bara ändrade celler
skrivs. En inklistring eller ett musdrag kostar en omritning, inte en per händelse.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

En widget ber om omritning med [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); att tilldela ett
av dess reaktiva attribut gör det åt dig.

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

## Att skicka händelser

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) köar en händelse som om terminalen hade skickat
den. Den hamnar i den aktuella omgången. Från en annan tråd använder du
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) i stället.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Hanterare är `async def`

Varje `on_*`-metod inväntas med await, så den måste vara `async def`; en vanlig `def` vägras redan när klassen
skapas.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Livscykelkrokar som inte kan inväntas där de anropas har inget `on_`-namn:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) och
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) är vanliga metoder.

## En hanterare startar arbete; den väntar inte på det

Loopen ritar först när hanteraren har returnerat. En hanterare som väntar på något som en senare tangenttryckning
skulle avgöra -- en dialogrutas svar -- håller fast loopen: dialogrutan ritas aldrig och tangenten kommer aldrig
fram. Starta sådant arbete med [`spawn()`](../../reference/navkit/widget.md#widgetspawn) och returnera.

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

`Dialog.execute()` kastar ett undantag om den inväntas inuti en hanterare, i stället för att hänga sig. En startad
uppgift (task) hålls av programmet, avbryts när det stoppar, och ett undantag från den rapporteras som en
hanterares.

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

## Timrar

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) inväntar ett
`async`-återanrop (callback) var *seconds*:e sekund;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) en gång. Båda returnerar en
[`Repeat`](../../reference/navkit/application.md#repeat) att anropa `cancel()` på. Varje tick körs i en omgång som en
händelse, så effekterna körs och en bildruta ritas efter den.

Starta en widgets timer i `mounted()` och avbryt den i `unmounting()`:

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

## Inget som kan vänta på en disk körs i loopen

En långsam disk eller en död nätverksmontering får inte frysa skärmen. Läsning, skrivning och listning går till en
tråd; loopen tar bara emot svaret. Enstaka billiga systemanrop på en sökväg som användaren just angett är
undantaget.

För en widgets lilla läsning använder du
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
anropar `func(*args)` i en tråd, sedan `done(outcome)` i loopen, och väcker programmet så att ändringen ritas. Utan
något program igång svarar den direkt.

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

Tråden får bara röra vanliga värden, aldrig ett reaktivt attribut eller en widget: lämna resultatet till `done`.

För en lång åtgärd med en förloppsruta har Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Den kör `func` i en tråd
och öppnar rutan bara om arbetet tar längre tid än ett ögonblick; rutans Avbryt stoppar
[`Job`](../../reference/navigator/lib/system/job.md#job), som arbetaren kontrollerar.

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

Inuti en startad uppgift är `await asyncio.to_thread(func)` den enkla formen när ingen ruta behövs.

## När något går fel

Ett undantag från en hanterare, en effekt, en timer, en startad uppgift eller en widgets `render()` går till
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Som standard stoppar programmet och
[`run()`](../../reference/navkit/application.md#applicationrun) kastar felet när terminalen har återställts.
Överskugga [`report_error()`](../../reference/navkit/application.md#applicationreport_error) för att visa det och
returnera `True` för att fortsätta, som Navigator gör med sin felruta.
