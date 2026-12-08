<!-- source: 211bd575d6ff -->
# De eventloop

Alles draait op één asyncio-loop, die eigendom is van
[`Application`](../../reference/navkit/application.md#application). Handlers, effecten, timers en het tekenen komen
er om de beurt op aan de orde; alleen werk met schijf en netwerk gaat naar threads.

## Starten en stoppen

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokkeert tot
[`exit(result)`](../../reference/navkit/application.md#applicationexit) wordt aangeroepen en geeft `result` terug.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) is hetzelfde als coroutine, voor een
aanroeper die al een loop heeft.

## Eén ronde van de loop

Elke ronde neemt **alle events die in de wachtrij staan** (een batch), verwerkt ze een voor een, voert de reactieve
effecten uit die ze in de wachtrij hebben gezet, en tekent dan **één** frame. Het frame wordt vergeleken met het
vorige, zodat alleen gewijzigde cellen worden geschreven. Een plakactie of het slepen met de muis kost één keer
opnieuw tekenen, niet één keer per event.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Een widget vraagt om opnieuw tekenen met [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); een
van zijn reactieve attributen toewijzen doet dat voor u.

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

## Events posten

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) zet een event in de wachtrij alsof de terminal
het had gestuurd. Het sluit aan bij de huidige batch. Gebruik vanuit een andere thread in plaats daarvan
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handlers zijn `async def`

Elke `on_*`-methode wordt ge-await, dus ze moet `async def` zijn; een gewone `def` wordt geweigerd wanneer de klasse
wordt aangemaakt.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Levenscyclus-hooks die niet ge-await kunnen worden op de plek waar ze worden aangeroepen, hebben geen `on_`-naam:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) en
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) zijn gewone methoden.

## Een handler start werk; hij wacht er niet op

De loop tekent pas nadat de handler is teruggekeerd. Een handler die wacht op iets wat een latere toetsaanslag zou
beantwoorden -- het antwoord van een dialoogvenster -- houdt de loop vast: het dialoogvenster wordt nooit getekend en
de toets komt nooit aan. Start zulk werk met [`spawn()`](../../reference/navkit/widget.md#widgetspawn) en keer terug.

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

`Dialog.execute()` werpt een exceptie op als het binnen een handler wordt ge-await, in plaats van te blijven hangen.
Een gestarte taak wordt door de applicatie bewaard en geannuleerd wanneer die stopt, en een exceptie eruit wordt
gemeld zoals die van een handler.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) await elke *seconds*
seconden een `async` callback; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) eenmaal.
Beide geven een [`Repeat`](../../reference/navkit/application.md#repeat) terug om te `cancel()`-en. Elke tik draait
binnen een batch zoals een event, dus daarna worden de effecten uitgevoerd en wordt één frame getekend.

Start de timer van een widget in `mounted()` en annuleer hem in `unmounting()`:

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

## Niets wat op een schijf kan wachten, draait op de loop

Een trage schijf of een dode netwerkkoppeling mag het scherm niet bevriezen. Lezen, schrijven en mappen opsommen
gaan naar een thread; de loop neemt alleen het antwoord aan. Losse, goedkope systeemaanroepen op een pad dat de
gebruiker net heeft genoemd, zijn de uitzondering.

Gebruik voor een kleine leesactie van een widget
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
roept `func(*args)` aan op een thread, daarna `done(outcome)` op de loop, en wekt de applicatie zodat de wijziging
wordt getekend. Als er geen applicatie draait, antwoordt het meteen.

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

De thread mag alleen gewone waarden aanraken, nooit een reactief attribuut of een widget: geef het resultaat door
aan `done`.

Voor een lange bewerking met een voortgangsvenster heeft Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Het voert `func` uit op
een thread en opent het venster alleen als het werk langer dan een ogenblik duurt; *Annuleren* in het venster stopt
de [`Job`](../../reference/navigator/lib/system/job.md#job), die de worker controleert.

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

Binnen een gestarte taak is `await asyncio.to_thread(func)` de eenvoudige vorm wanneer er geen venster nodig is.

## Als er iets misgaat

Een exceptie uit een handler, een effect, een timer, een gestarte taak of de `render()` van een widget gaat naar
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Standaard stopt de applicatie en werpt
[`run()`](../../reference/navkit/application.md#applicationrun) de fout op zodra de terminal is hersteld.
Overschrijf [`report_error()`](../../reference/navkit/application.md#applicationreport_error) om de fout te tonen, en
geef `True` terug om door te gaan, zoals Navigator doet met zijn foutvenster.
