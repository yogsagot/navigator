<!-- source: 211bd575d6ff -->
# Nūtykumu cikls

Vyss struoduoj vīnā asyncio ciklā, kurs pīder [`Application`](../../reference/navkit/application.md#application).
Apstruoduotuoji, efekti, taimeri i zeimēšona dora sovu kuortā vīnā i tymā pošā ciklā; tikai diska i teikla dorbs īt
iz pavadīnim.

## Palaišona i apturēšona

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bloķej, cikom nav izsaukts
[`exit(result)`](../../reference/navkit/application.md#applicationexit), i atdūd `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) ir tys pats kai korutina, saucējam, kuram
cikls jau ir.

## Vīns cikla apgrīziņs

Kotrā apgrīzīnī cikls jem **vysus nūtykumus, kas stuov rindā** (paketi), nūsyuta jūs vīnu piec ūtra, izpylda
reaktivūs efektus, kurus jī ir īlykuši rindā, i tod zeimej **vīnu** kadru. Kadru saleidzynoj ar īprīkšejū, tai ka
īraksteitys tiek tikai izmaineitys šyuņys. Īlīkšona voi peļs vylkšona moksoj vīnu puorzeimēšonu, na pa vīnai iz kotru
nūtykumu.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Lūgreiks prosa puorzeimēšonu ar [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); pīškiroj
vīnam nu juo reaktivūs atributu, i tys nūteik pats nu sevis.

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

## Nūtykumu syuteišona

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) līk nūtykumu rindā, it kai tū byutu atsyutejs
terminals. Tys pīsavīnoj tagadejai paketei. Nu cyta pavadīņa tuo vītā lītoj
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Apstruoduotuoji ir `async def`

Kotru `on_*` metodi gaida ar await, tuopēc jai juobyun `async def`; parostu `def` nūraida jau tod, kod klase tiek
radeita.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Dzeivis cikla uoķim, kurus tymā vītā, kur jūs sauc, navar gaideit ar await, nav `on_` vuorda:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) i
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ir parostys metodis.

## Apstruoduotuojs dorbu suoc, a jū nagaida

Cikls zeimej tikai piec tuo, kai apstruoduotuojs ir atsagrīzs. Apstruoduotuojs, kurs ar await gaida kū taidu, kū
atrisinuotu kaids vāluoks tausteņa nūspīdīņs -- dialoga atbiļdi --, aiztur ciklu: dialogs nikod natiek zeimēts, i
tausteņs nikod naatnuok. Taidu dorbu suoc ar [`spawn()`](../../reference/navkit/widget.md#widgetspawn) i atsagrīz.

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

`Dialog.execute()` izmat izjāmumu, ka tū gaida ar await apstruoduotuoja vydā, na īkuort. Palaistu uzdavumu tur
lītuotne, tū atceļ, kod lītuotne apstuoj, i izjāmums nu juo tiek ziņuots taipat kai apstruoduotuoja.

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

## Taimeri

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ar await gaida
`async` atzvanis funkceju (callback) ik piec *seconds*; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
vīnu reizi. Obi atdūd [`Repeat`](../../reference/navkit/application.md#repeat), kuru var `cancel()`. Kotrs taimera
tikšķis struoduoj paketē taipat kai nūtykums, tai ka piec juo efekti tiek izpildeiti i zeimēts vīns kadrs.

Lūgreika taimeri suoc `mounted()` i atceļ `unmounting()`:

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

## Nikas, kas var gaideit iz diska, nastruoduoj ciklā

Lāns disks voi nūmyrs teikla montiejums nadreikst sasaļdēt ekranu. Laseišona, raksteišona i sarokstu izveide īt iz
pavadīni; cikls tikai pajam atbiļdi. Izjāmums ir atsevišķi lāti sistemys izsaukumi iz ceļa, kuru lītuotuojs nupat
nūsauce.

Lūgreika nalelai laseišonai lītoj [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` izsauc `func(*args)` pavadīnī, tod `done(outcome)` ciklā i pamūdynoj
lītuotni, kab izmaiņa byutu zeimāta. Ka lītuotne nastruoduoj, jis atbiļd uzreiz.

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

Pavadīņs drīkst aiztikt tikai parostys vierteibys, nikod reaktivu atributu voi lūgreiku: nūdūd rezultatu `done`.

Garai operacejai ar progresa lūgu Navigator ir
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Jis palaiž `func`
pavadīnī i attaisa lūgu tikai tod, ka dorbs ilgst garuok nakai mirkli; lūga poga *Atceļt* aptur
[`Job`](../../reference/navigator/lib/system/job.md#job), kuru dorbinīks puorbauda.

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

Palaista uzdavuma vydā `await asyncio.to_thread(func)` ir vīnkuoršuo forma, kod lūgs nav vajadzeigs.

## Kod kas naizadūd

Izjāmums nu apstruoduotuoja, efekta, taimera, palaista uzdavuma voi lūgreika `render()` nūkļaun
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Piec nūklusiejuma lītuotne apstuoj, i
[`run()`](../../reference/navkit/application.md#applicationrun) izmat klaidu, kod terminals ir atjaunuots.
Puordefinej [`report_error()`](../../reference/navkit/application.md#applicationreport_error), kab tū paruodeitu, i
atdūd `True`, kab turpynuotu, kai Navigator dora ar sovu klaidys lūgu.
