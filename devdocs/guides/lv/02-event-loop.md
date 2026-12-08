<!-- source: 211bd575d6ff -->
# Notikumu cikls

Viss darbojas vienā asyncio ciklā, kas pieder [`Application`](../../reference/navkit/application.md#application).
Apstrādātāji, efekti, taimeri un zīmēšana tajā izpildās pēc kārtas; tikai darbs ar disku un tīklu tiek nodots
pavedieniem.

## Palaišana un apturēšana

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bloķē, līdz tiek izsaukts
[`exit(result)`](../../reference/navkit/application.md#applicationexit), un atgriež `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) ir tas pats korutīnas veidā izsaucējam,
kuram cikls jau ir.

## Viens cikla apgrieziens

Katrā apgriezienā tiek paņemti **visi rindā esošie notikumi** (pakete), tie tiek nosūtīti cits pēc cita, tiek
izpildīti to ierindotie reaktīvie efekti, un tad tiek uzzīmēts **viens** kadrs. Kadrs tiek salīdzināts ar iepriekšējo,
tāpēc tiek izvadītas tikai mainītās šūnas. Ielīmēšana vai peles vilkšana maksā vienu pārzīmēšanu, nevis vienu katram
notikumam.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Logrīks pieprasa pārzīmēšanu ar [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); kāda tā
reaktīvā atribūta piešķiršana to izdara jūsu vietā.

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

## Notikumu sūtīšana

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ierindo notikumu tā, it kā to būtu sūtījis
terminālis. Tas pievienojas pašreizējai paketei. No cita pavediena tā vietā lietojiet
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Apstrādātāji ir `async def`

Katra `on_*` metode tiek gaidīta (await), tāpēc tai jābūt `async def`; parasts `def` tiek noraidīts jau klases
izveides brīdī.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Dzīves cikla āķiem, kurus to izsaukuma vietā nevar gaidīt, nav `on_` nosaukuma:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) un
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ir parastas metodes.

## Apstrādātājs darbu sāk, nevis to gaida

Cikls zīmē tikai pēc tam, kad apstrādātājs ir atgriezies. Apstrādātājs, kas gaida kaut ko, ko atrisinātu kāds vēlāks
taustiņa nospiedums -- dialoga atbildi --, aiztur ciklu: dialogs nekad netiek uzzīmēts, un taustiņš nekad nepienāk.
Sāciet šādu darbu ar [`spawn()`](../../reference/navkit/widget.md#widgetspawn) un atgriezieties.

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

`Dialog.execute()`, ja to gaida apstrādātājā, izraisa izņēmumu, nevis uzkaras. Palaisto uzdevumu glabā lietotne, tas
tiek atcelts, kad lietotne apstājas, un izņēmums no tā tiek ziņots tāpat kā apstrādātāja izņēmums.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) gaida `async` atzvanes
funkciju ik pēc *seconds* sekundēm; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) —
vienreiz. Abas atgriež [`Repeat`](../../reference/navkit/application.md#repeat), ko var atcelt ar `cancel()`. Katrs
tikšķis izpildās paketē tāpat kā notikums, tāpēc pēc tā tiek izpildīti efekti un uzzīmēts viens kadrs.

Logrīka taimeri palaidiet metodē `mounted()` un atceliet metodē `unmounting()`:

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

## Nekas, kas var gaidīt disku, neizpildās ciklā

Lēns disks vai miris tīkla montējums nedrīkst iesaldēt ekrānu. Lasīšana, rakstīšana un sarakstu iegūšana notiek
pavedienā; cikls tikai saņem atbildi. Izņēmums ir atsevišķi lēti sistēmizsaukumi ceļam, ko lietotājs tikko nosauca.

Logrīka nelielai nolasīšanai lietojiet [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` izsauc `func(*args)` pavedienā, tad `done(outcome)` ciklā un pamodina lietotni,
lai izmaiņa tiktu uzzīmēta. Ja neviena lietotne nedarbojas, tas atbild uzreiz.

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

Pavediens drīkst aiztikt tikai parastas vērtības, nekad reaktīvu atribūtu vai logrīku: nododiet rezultātu `done`.

Ilgai operācijai ar progresa lodziņu Navigator ir
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Tā izpilda `func`
pavedienā un atver lodziņu tikai tad, ja darbs ilgst ilgāk par mirkli; lodziņa poga *Atcelt* aptur
[`Job`](../../reference/navigator/lib/system/job.md#job), ko darba izpildītājs pārbauda.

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

Palaistā uzdevumā `await asyncio.to_thread(func)` ir vienkāršākais veids, ja lodziņš nav vajadzīgs.

## Kad kaut kas neizdodas

Izņēmums no apstrādātāja, efekta, taimera, palaista uzdevuma vai logrīka `render()` nonāk
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Pēc noklusējuma lietotne apstājas, un
[`run()`](../../reference/navkit/application.md#applicationrun) izraisa šo kļūdu, kad terminālis ir atjaunots.
Pārdefinējiet [`report_error()`](../../reference/navkit/application.md#applicationreport_error), lai to parādītu, un
atgrieziet `True`, lai turpinātu, kā Navigator to dara ar savu kļūdu lodziņu.
