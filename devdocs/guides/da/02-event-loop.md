<!-- source: 211bd575d6ff -->
# Hændelsesløkken

Alt kører på én asyncio-løkke, som ejes af [`Application`](../../reference/navkit/application.md#application).
Handlers, effekter, timere og tegning skiftes alle til at køre på den; kun disk- og netværksarbejde går til tråde.

## Start og stop

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokerer, indtil
[`exit(result)`](../../reference/navkit/application.md#applicationexit) kaldes, og returnerer `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) er det samme som en coroutine, til en
kalder, der allerede har en løkke.

## Én omgang i løkken

Hver omgang tager **alle hændelser i køen** (en batch), afleverer dem en efter en, kører de reaktive effekter, de
satte i kø, og tegner derefter **én** frame. Frame'en sammenlignes med den forrige, så kun ændrede celler skrives. En
indsætning eller et træk med musen koster én gentegning, ikke én pr. hændelse.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

En widget beder om at blive gentegnet med [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); at
tildele en af dens reaktive attributter gør det for dig.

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

## At sende hændelser

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) sætter en hændelse i kø, som om terminalen havde
sendt den. Den kommer med i den aktuelle batch. Fra en anden tråd skal du bruge
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) i stedet.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handlers er `async def`

Hver `on_*`-metode afventes, så den skal være `async def`; en almindelig `def` afvises, når klassen oprettes.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Livscyklus-hooks, der ikke kan afventes dér, hvor de kaldes, har intet `on_`-navn:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) og
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) er almindelige metoder.

## En handler starter arbejde; den venter ikke på det

Løkken tegner først, når handleren har returneret. En handler, der afventer noget, som et senere tastetryk ville
afgøre -- en dialogboks' svar --, holder løkken fast: dialogboksen bliver aldrig tegnet, og tasten kommer aldrig
frem. Start sådant arbejde med [`spawn()`](../../reference/navkit/widget.md#widgetspawn), og returnér.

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

`Dialog.execute()` rejser en undtagelse, hvis den afventes inde i en handler, i stedet for at hænge. En startet
opgave holdes af programmet og annulleres, når det stopper, og en undtagelse fra den rapporteres som en handlers.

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

## Timere

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) afventer et
`async`-callback hvert *seconds* sekund; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
én gang. Begge returnerer en [`Repeat`](../../reference/navkit/application.md#repeat), som kan `cancel()`'es. Hvert
tik kører inde i en batch ligesom en hændelse, så effekterne tømmes, og én frame tegnes bagefter.

Start en widgets timer i `mounted()`, og annullér den i `unmounting()`:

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

## Intet, der kan vente på en disk, kører på løkken

En langsom disk eller et dødt netværksmount må ikke fryse skærmen. Læsning, skrivning og opremsning går til en tråd;
løkken tager kun imod svaret. Enkelte billige systemkald på en sti, brugeren lige har angivet, er undtagelsen.

Til en widgets lille læsning bruger du [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` kalder `func(*args)` på en tråd og derefter `done(outcome)` på løkken og vækker
programmet, så ændringen bliver tegnet. Uden et kørende program svarer den med det samme.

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

Tråden må kun røre almindelige værdier, aldrig en reaktiv attribut eller en widget: giv resultatet videre til `done`.

Til en lang operation med en statusboks har Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Den kører `func` på en
tråd og åbner kun boksen, hvis arbejdet tager mere end et øjeblik; boksens *Annuller* stopper
[`Job`](../../reference/navigator/lib/system/job.md#job)'en, som workeren kontrollerer.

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

Inde i en startet opgave er `await asyncio.to_thread(func)` den enkle form, når der ikke ønskes nogen boks.

## Når noget går galt

En undtagelse fra en handler, en effekt, en timer, en startet opgave eller en widgets `render()` går til
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Som standard stopper programmet, og
[`run()`](../../reference/navkit/application.md#applicationrun) rejser fejlen, når terminalen er gendannet. Overskriv
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) for at vise den, og returnér `True`
for at fortsætte, sådan som Navigator gør med sin fejlboks.
