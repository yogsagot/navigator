<!-- source: 211bd575d6ff -->
# Hendelsesløkken

Alt kjører på én asyncio-løkke, som eies av [`Application`](../../reference/navkit/application.md#application).
Behandlere, effekter, tidtakere og tegning bytter på å bruke den; bare disk- og nettverksarbeid går til tråder.

## Start og stopp

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokkerer til
[`exit(result)`](../../reference/navkit/application.md#applicationexit) kalles, og returnerer `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) er det samme som en korutine, for en
kaller som allerede har en løkke.

## Én runde i løkken

Hver runde tar **alle hendelser som står i kø** (en bunt), sender dem videre én etter én, kjører de reaktive
effektene de satte i kø, og tegner deretter **ett** bilde (frame). Bildet sammenlignes med det forrige, så bare
endrede celler skrives. En innliming eller et museslep koster én omtegning, ikke én per hendelse.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

En widget ber om å bli tegnet på nytt med [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); å
tilordne et av dens reaktive attributter gjør det for deg.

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

## Å poste hendelser

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) setter en hendelse i kø som om terminalen
hadde sendt den. Den blir med i den gjeldende bunten. Fra en annen tråd bruker du
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) i stedet.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Behandlere er `async def`

Hver `on_*`-metode blir ventet på (awaited), så den må være `async def`; en vanlig `def` avvises når klassen
opprettes.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Livssykluskroker som ikke kan ventes på der de kalles, har ikke noe `on_`-navn:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) og
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) er vanlige metoder.

## En behandler starter arbeid; den venter ikke på det

Løkken tegner først når behandleren har returnert. En behandler som venter på noe et senere tastetrykk skal avgjøre --
svaret fra en dialogboks -- holder løkken fast: dialogboksen blir aldri tegnet, og tasten kommer aldri. Start
slikt arbeid med [`spawn()`](../../reference/navkit/widget.md#widgetspawn) og returner.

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

`Dialog.execute()` kaster et unntak hvis den ventes på inne i en behandler, i stedet for å henge. En oppgave startet
med `spawn()` holdes av programmet, avbrytes når det stopper, og et unntak fra den rapporteres som et unntak fra en
behandler.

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

## Tidtakere

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) venter på et
`async`-tilbakekall (callback) hvert *seconds* sekund; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
én gang. Begge returnerer en [`Repeat`](../../reference/navkit/application.md#repeat) som kan `cancel()`-es. Hvert
tikk kjører inne i en bunt som en hendelse, så effektene tømmes og ett bilde tegnes etter det.

Start en widgets tidtaker i `mounted()` og avbryt den i `unmounting()`:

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

## Ingenting som kan vente på en disk, kjører på løkken

En treg disk eller en død nettverksmontering må ikke fryse skjermen. Lesing, skriving og listing går til en tråd;
løkken tar bare imot svaret. Enkle, billige systemkall på en sti brukeren nettopp har oppgitt, er unntaket.

Til en widgets små lesinger bruker du [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` kaller `func(*args)` på en tråd, deretter `done(outcome)` på løkken, og vekker
programmet så endringen blir tegnet. Når ingen applikasjon kjører, svarer den med en gang.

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

Tråden kan bare røre vanlige verdier, aldri et reaktivt attributt eller en widget: gi resultatet til `done`.

Til en lang operasjon med en fremdriftsboks har Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Den kjører `func` på en
tråd og åpner boksen bare hvis arbeidet tar lenger enn et øyeblikk; boksens *Avbryt* stopper
[`Job`](../../reference/navigator/lib/system/job.md#job), som arbeideren sjekker.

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

Inne i en oppgave startet med `spawn()` er `await asyncio.to_thread(func)` den enkle formen når ingen boks trengs.

## Når noe feiler

Et unntak fra en behandler, en effekt, en tidtaker, en oppgave startet med `spawn()` eller en widgets `render()` går
til [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Som standard stopper programmet, og
[`run()`](../../reference/navkit/application.md#applicationrun) kaster feilen når terminalen er gjenopprettet.
Overstyr [`report_error()`](../../reference/navkit/application.md#applicationreport_error) for å vise den og returner
`True` for å fortsette, slik Navigator gjør med sin feilboks.
