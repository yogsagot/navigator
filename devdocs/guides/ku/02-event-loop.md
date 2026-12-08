<!-- source: 211bd575d6ff -->
# Xeleka bûyeran

Her tişt li ser yek xeleka asyncio dixebite, ku xwediyê wê [`Application`](../../reference/navkit/application.md#application) e. Handler, bandor (effect), demjimêr û xêzkirin hemû bi dor li ser wê dixebitin; tenê karê dîskê û torê diçe threadan.

## Destpêkirin û rawestandin

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) heta ku [`exit(result)`](../../reference/navkit/application.md#applicationexit) were gazîkirin asteng dike û `result` vedigerîne. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) heman tişt e wekî coroutine, ji bo gazîkerekî ku jixwe xelekek heye.

## Dorek a xelekê

Her dor **hemû bûyerên di rêzê de** (komek) digire, wan yek li pey yekê belav dike, bandorên reaktîf ên ku wan xistine rêzê dixebitîne, û paşê **yek** çarçoveyê (frame) xêz dike. Çarçove bi ya dawîn re tê berhevkirin, ji ber vê tenê xaneyên guherî têne nivîsandin. Pêvekirinek an kişandineke mişkê yek dîsa xêzkirinê dide, ne yek ji bo her bûyerê.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widgetek bi [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) dîsa xêzkirinê dixwaze; danîna nirxekê li yek ji atrîbutên wê yên reaktîf vê ji bo te dike.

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

## Şandina bûyeran

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) bûyerekê dixe rêzê wekî ku termînalê ew şandibe. Ew tevlî koma niha dibe. Ji threadeke din li şûna wê [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) bi kar bîne.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handler `async def` in

Her metodeke `on_*` tê await kirin, ji ber vê divê `async def` be; `def`eke sade dema ku class (çîn) tê çêkirin tê redkirin.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Hookên çerxa jiyanê yên ku li cihê gazîkirina xwe nikarin werin await kirin navekî `on_` nînin: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) û [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) metodên sade ne.

## Handler karekî dide destpêkirin; li benda wî namîne

Xelek tenê piştî ku handler vedigere xêz dike. Handlerek ku li benda tiştekî ye ku dê pêlêkirineke bişkojkê ya paşê çareser bike -- bersiva diyalogekê -- xelekê radiwestîne: diyalog qet nayê xêzkirin û bişkojk qet nagihîje. Karekî wiha bi [`spawn()`](../../reference/navkit/widget.md#widgetspawn) bide destpêkirin û vegere.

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

Ger `Dialog.execute()` di hundirê handlerekê de were await kirin, li şûna ku bisekine îstîsnayekê davêje (raises). Erkek (task) ku bi spawn hatiye destpêkirin ji aliyê sepanê ve tê parastin, dema ku ew radiweste tê betalkirin, û îstîsnayeke ji wê wekî ya handlerekê tê ragihandin.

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

## Demjimêr

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) her *seconds* çirkeyan callbackeke (fonksiyona vegerê) `async` await dike; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) carekê. Her du jî [`Repeat`](../../reference/navkit/application.md#repeat)ekê vedigerînin ji bo `cancel()`. Her lêdan wekî bûyerekê di nav komekê de dixebite, ji ber vê bandor têne xebitandin û piştî wê yek çarçove tê xêzkirin.

Demjimêra widgetekê di `mounted()` de bide destpêkirin û di `unmounting()` de betal bike:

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

## Tiştê ku dikare li benda dîskê bimîne li ser xelekê naxebite

Dîskeke hêdî an mountek a torê ya mirî divê dîmenderê neqerisîne. Xwendin, nivîsandin û lîstekirin diçin threadekê; xelek tenê bersivê digire. Syscallên yekane û erzan li ser rêyekê ku bikarhêner nû navê wê daye awarte ne.

Ji bo xwendineke biçûk a widgetekê, [`navml.background.Background`](../../reference/navml/background.md#background) bi kar bîne: `run(widget, func, *args, done=...)` `func(*args)` li ser threadekê gazî dike, paşê `done(outcome)` li ser xelekê, û sepanê şiyar dike da ku guhertin were xêzkirin. Gava sepanek naxebite, ew di cih de bersiv dide.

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

Thread tenê dikare dest bide nirxên sade, qet ne atrîbuteke reaktîf an widgetek: encamê bide `done`.

Ji bo karekî dirêj bi qutiyeke pêşveçûnê, Navigator xwedî [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) e. Ew `func` li ser threadekê dixebitîne û qutiyê tenê vedike ger kar ji kêliyekê dirêjtir bikişîne; bişkojka *Betal* a qutiyê [`Job`](../../reference/navigator/lib/system/job.md#job)ê radiwestîne, ku worker wê kontrol dike.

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

Di hundirê erkeke ku bi spawn hatiye destpêkirin de, `await asyncio.to_thread(func)` forma sade ye dema ku qutiyek nayê xwestin.

## Gava tiştek têk diçe

Îstîsnayeke ji handlerekê, bandorekê, demjimêrekê, erkeke bi spawn destpêkirî an `render()`a widgetekê diçe [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Bi awayê standard sepan radiweste û [`run()`](../../reference/navkit/application.md#applicationrun) piştî ku termînal hate vegerandin xeletiyê davêje. [`report_error()`](../../reference/navkit/application.md#applicationreport_error) override bike da ku wê nîşan bidî û `True` vegerîne da ku berdewam bike, wekî ku Navigator bi qutiya xwe ya xeletiyê dike.
