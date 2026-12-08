<!-- source: 211bd575d6ff -->
# Sündmustsükkel

Kõik töötab ühes asyncio tsüklis, mida omab [`Application`](../../reference/navkit/application.md#application).
Käsitlejad, efektid, taimerid ja joonistamine täidetakse selles kordamööda; lõimedesse läheb ainult ketta- ja
võrgutöö.

## Käivitamine ja peatamine

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokeerib, kuni kutsutakse
[`exit(result)`](../../reference/navkit/application.md#applicationexit), ja tagastab `result`-i.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) on sama korutiinina, kutsujale, kellel on
tsükkel juba olemas.

## Tsükli üks ring

Iga ring võtab **kõik järjekorras olevad sündmused** (paketi), saadab need üksteise järel laiali, täidab nende poolt
järjekorda pandud reaktiivsed efektid ja joonistab siis **ühe** kaadri. Kaadrit võrreldakse eelmisega, nii et
kirjutatakse ainult muutunud lahtrid. Kleepimine või hiirega lohistamine maksab ühe uuesti joonistamise, mitte ühe
sündmuse kohta.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Vidin palub uuesti joonistamist meetodiga [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); mõne
selle reaktiivse atribuudi omistamine teeb seda teie eest.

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

## Sündmuste postitamine

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) paneb sündmuse järjekorda, nagu oleks selle
saatnud terminal. See liitub käimasoleva paketiga. Teisest lõimest kasutage selle asemel
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Käsitlejad on `async def`

Iga `on_*` meetodit oodatakse (await), seega peab see olema `async def`; tavaline `def` lükatakse klassi loomisel
tagasi.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Elutsükli konksudel, mida ei saa nende kutsumise kohas oodata, pole `on_`-nime:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ja
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) on tavalised meetodid.

## Käsitleja alustab tööd, kuid ei oota seda

Tsükkel joonistab alles pärast seda, kui käsitleja on tagastanud. Käsitleja, mis ootab midagi, mille lahendaks alles
hilisem klahvivajutus -- dialoogiakna vastust --, hoiab tsüklit kinni: dialoogiakent ei joonistata kunagi ja klahv ei
jõua kunagi kohale. Alustage sellist tööd meetodiga [`spawn()`](../../reference/navkit/widget.md#widgetspawn) ja
tagastage.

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

`Dialog.execute()` tõstatab erindi, kui seda oodatakse käsitleja sees, selle asemel et jääda rippuma. Käivitatud
ülesannet hoiab rakendus, see tühistatakse rakenduse peatumisel ja selle erindist teatatakse nagu käsitleja omast.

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

## Taimerid

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ootab `async`
tagasikutset (callback) iga *seconds* sekundi järel; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
ühe korra. Mõlemad tagastavad [`Repeat`](../../reference/navkit/application.md#repeat)-i, mida saab `cancel()`-iga
tühistada. Iga tiks töötab paketi sees nagu sündmus, nii et pärast seda täidetakse efektid ja joonistatakse üks kaader.

Käivitage vidina taimer meetodis `mounted()` ja tühistage see meetodis `unmounting()`:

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

## Midagi, mis võib ketast oodata, ei tööta tsüklis

Aeglane ketas või kättesaamatu võrguketas ei tohi ekraani külmutada. Lugemine, kirjutamine ja loetlemine lähevad
lõime; tsükkel võtab ainult vastuse. Erand on üksikud odavad süsteemikutsed teel, mille kasutaja just nimetas.

Vidina väikese lugemise jaoks kasutage [`navml.background.Background`](../../reference/navml/background.md#background)-i:
`run(widget, func, *args, done=...)` kutsub lõimes `func(*args)`, siis tsüklis `done(outcome)` ja äratab rakenduse,
et muudatus joonistataks. Kui ükski rakendus ei tööta, vastab see kohe.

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

Lõim tohib puudutada ainult tavalisi väärtusi, mitte kunagi reaktiivset atribuuti ega vidinat: andke tulemus
`done`-ile.

Pika toimingu jaoks edenemisaknaga on Navigatoril
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). See käivitab `func`-i
lõimes ja avab akna ainult siis, kui töö kestab kauem kui hetke; akna nupp *Loobu* peatab
[`Job`](../../reference/navigator/lib/system/job.md#job)-i, mida töötaja kontrollib.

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

Käivitatud ülesande sees on `await asyncio.to_thread(func)` lihtne vorm, kui akent pole vaja.

## Kui midagi ebaõnnestub

Käsitleja, efekti, taimeri, käivitatud ülesande või vidina `render()`-i erind läheb meetodile
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Vaikimisi rakendus peatub ja
[`run()`](../../reference/navkit/application.md#applicationrun) tõstatab vea, kui terminal on taastatud. Kirjutage üle
[`report_error()`](../../reference/navkit/application.md#applicationreport_error), et viga näidata, ja tagastage
`True`, et jätkata, nagu Navigator teeb oma veaaknaga.
