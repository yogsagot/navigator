<!-- source: 211bd575d6ff -->
# Atburðalykkjan

Allt keyrir á einni asyncio-lykkju sem [`Application`](../../reference/navkit/application.md#application) á.
Meðhöndlarar, áhrifaföll (effects), tímastillar og teikning skiptast öll á um hana; aðeins vinna með disk og net fer í þræði.

## Ræsing og stöðvun

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bíður þar til kallað er á
[`exit(result)`](../../reference/navkit/application.md#applicationexit) og skilar `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) er það sama sem coroutine, fyrir kallanda
sem hefur þegar lykkju.

## Ein umferð lykkjunnar

Hver umferð tekur **alla atburði sem bíða í biðröð** (runu), sendir þá áfram hvern á eftir öðrum, keyrir hvarfgjörnu
áhrifaföllin sem þeir settu í biðröð, og teiknar svo **einn** ramma. Ramminn er borinn saman við þann síðasta,
svo aðeins breyttir reitir eru skrifaðir. Líming eða músardráttur kostar eina endurteikningu, ekki eina á hvern
atburð.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Viðmótshluti biður um endurteikningu með [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); að gefa
einni af hvarfgjörnum eigindum hans gildi gerir það fyrir þig.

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

## Að senda atburði

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) setur atburð í biðröð eins og útstöðin hefði
sent hann. Hann bætist í núverandi runu. Úr öðrum þræði skaltu nota
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) í staðinn.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Meðhöndlarar eru `async def`

Beðið er eftir (await) hverri `on_*`-aðferð, svo hún verður að vera `async def`; venjulegu `def` er hafnað þegar
klasinn er búinn til.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Lífsferilskrókar sem ekki er hægt að bíða eftir þar sem kallað er á þá hafa ekkert `on_`-nafn:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) og
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) eru venjulegar aðferðir.

## Meðhöndlari setur vinnu af stað; hann bíður ekki eftir henni

Lykkjan teiknar aðeins eftir að meðhöndlarinn skilar. Meðhöndlari sem bíður eftir einhverju sem síðari lyklaásláttur
myndi leysa -- svari svarglugga -- heldur lykkjunni föstu: svarglugginn er aldrei teiknaður og lykillinn berst aldrei.
Settu slíka vinnu af stað með [`spawn()`](../../reference/navkit/widget.md#widgetspawn) og skilaðu.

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

`Dialog.execute()` kastar villu ef beðið er eftir henni inni í meðhöndlara, í stað þess að hanga. Forritið heldur
utan um verk (task) sem `spawn()` hóf, hættir við það þegar forritið stöðvast, og undantekning úr því er tilkynnt eins
og undantekning úr meðhöndlara.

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

## Tímastillar

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) bíður eftir
`async`-svarfalli (callback) á *seconds* sekúndna fresti;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) einu sinni. Bæði skila
[`Repeat`](../../reference/navkit/application.md#repeat) sem má kalla `cancel()` á. Hvert tif keyrir inni í runu eins og
atburður, svo áhrifaföllin eru keyrð og einn rammi teiknaður á eftir.

Ræstu tímastilli viðmótshluta í `mounted()` og hættu við hann í `unmounting()`:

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

## Ekkert sem getur beðið eftir diski keyrir á lykkjunni

Hægur diskur eða dautt nettengt drif má ekki frysta skjáinn. Lestur, skrif og listun fara í þráð; lykkjan tekur
aðeins við svarinu. Stök ódýr kerfisköll á slóð sem notandinn var að nefna eru undantekningin.

Fyrir lítinn lestur viðmótshluta skaltu nota
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
kallar á `func(*args)` í þræði, svo á `done(outcome)` á lykkjunni, og vekur forritið svo breytingin sé teiknuð. Þegar
ekkert forrit keyrir svarar hún strax.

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

Þráðurinn má aðeins snerta venjuleg gildi, aldrei hvarfgjarna eigind eða viðmótshluta: afhentu `done` niðurstöðuna.

Fyrir langa aðgerð með framvindukassa hefur Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Hún keyrir `func` í þræði
og opnar kassann aðeins ef vinnan tekur lengri tíma en andartak; hnappurinn *Hætta við* í kassanum stöðvar
[`Job`](../../reference/navigator/lib/system/job.md#job), sem vinnuþráðurinn athugar.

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

Inni í verki sem `spawn()` hóf er `await asyncio.to_thread(func)` einfalda formið þegar enginn kassi er óskaður.

## Þegar eitthvað bregst

Undantekning úr meðhöndlara, áhrifafalli, tímastilli, verki sem `spawn()` hóf eða `render()` viðmótshluta fer til
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Sjálfgefið stöðvast forritið og
[`run()`](../../reference/navkit/application.md#applicationrun) kastar villunni þegar útstöðin hefur verið sett í fyrra
horf. Yfirskrifaðu [`report_error()`](../../reference/navkit/application.md#applicationreport_error) til að sýna hana
og skilaðu `True` til að halda áfram, eins og Navigator gerir með villukassa sínum.
