<!-- source: 211bd575d6ff -->
# Cikli i ngjarjeve

Gjithçka ekzekutohet në një cikël të vetëm asyncio, që e zotëron
[`Application`](../../reference/navkit/application.md#application). Trajtuesit, efektet, kohëmatësit dhe vizatimi
e kanë radhën në të; vetëm puna me diskun dhe rrjetin shkon në fije ekzekutimi (threads).

## Nisja dhe ndalimi

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bllokon derisa të thirret
[`exit(result)`](../../reference/navkit/application.md#applicationexit) dhe kthen `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) është e njëjta gjë si korutinë, për një
thirrës që ka tashmë një cikël.

## Një rrotullim i ciklit

Çdo rrotullim merr **çdo ngjarje që është në radhë** (një paketë), i shpërndan njëra pas tjetrës, ekzekuton efektet
reaktive që ato vunë në radhë, dhe pastaj vizaton **një** kuadër. Kuadri krahasohet me të fundit, kështu që
shkruhen vetëm qelizat e ndryshuara. Një ngjitje ose një tërheqje me miun kushton një rivizatim, jo një për çdo
ngjarje.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Një widget kërkon një rivizatim me [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); caktimi i
një prej atributeve të tij reaktive e bën këtë për ju.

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

## Dërgimi i ngjarjeve

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) vë në radhë një ngjarje sikur ta kishte
dërguar terminali. Ajo i bashkohet paketës aktuale. Nga një fije tjetër përdorni në vend të saj
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Trajtuesit janë `async def`

Çdo metodë `on_*` pritet me await, prandaj duhet të jetë `async def`; një `def` i thjeshtë refuzohet kur krijohet
klasa.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Hook-et e ciklit të jetës që nuk mund të priten me await aty ku thirren nuk kanë emër `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) dhe
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) janë metoda të zakonshme.

## Një trajtues e nis punën; nuk e pret atë

Cikli vizaton vetëm pasi trajtuesi kthehet. Një trajtues që pret me await diçka që do ta zgjidhte një shtypje e
mëvonshme tasti -- përgjigjen e një dialogu -- e mban ciklin peng: dialogu nuk vizatohet kurrë dhe tasti nuk
mbërrin kurrë. Nisni një punë të tillë me [`spawn()`](../../reference/navkit/widget.md#widgetspawn) dhe kthehuni.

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

`Dialog.execute()` ngre një përjashtim nëse pritet me await brenda një trajtuesi, në vend që të ngecë. Një detyrë e
nisur me spawn mbahet nga aplikacioni, anulohet kur ai ndalon, dhe një përjashtim prej saj raportohet si ai i një
trajtuesi.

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

## Kohëmatësit

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) pret me await një
funksion kthimi (callback) `async` çdo *seconds* sekonda;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) një herë. Të dyja kthejnë një
[`Repeat`](../../reference/navkit/application.md#repeat) për `cancel()`. Çdo tik ekzekutohet brenda një pakete si një
ngjarje, kështu që efektet ekzekutohen dhe pas tij vizatohet një kuadër.

Nisni kohëmatësin e një widget-i në `mounted()` dhe anulojeni në `unmounting()`:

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

## Asgjë që mund të presë një disk nuk ekzekutohet në cikël

Një disk i ngadaltë ose një montim rrjeti i vdekur nuk duhet ta ngrijë ekranin. Leximi, shkrimi dhe listimi shkojnë
në një fije; cikli merr vetëm përgjigjen. Përjashtim bëjnë thirrjet e vetme e të lira të sistemit (syscalls) mbi
një shteg që përdoruesi sapo e emërtoi.

Për një lexim të vogël të një widget-i, përdorni
[`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` thërret `func(*args)` në një fije, pastaj `done(outcome)` në cikël, dhe e zgjon
aplikacionin që ndryshimi të vizatohet. Kur nuk po ekzekutohet asnjë aplikacion, përgjigjet menjëherë.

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

Fija mund të prekë vetëm vlera të thjeshta, kurrë një atribut reaktiv ose një widget: jepjani rezultatin `done`.

Për një veprim të gjatë me një kuti progresi, Navigator ka
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ai ekzekuton `func` në
një fije dhe e hap kutinë vetëm nëse puna zgjat më shumë se një çast; butoni *Anulo* i kutisë ndalon
[`Job`](../../reference/navigator/lib/system/job.md#job)-in, të cilin punëtori e kontrollon.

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

Brenda një detyre të nisur me spawn, `await asyncio.to_thread(func)` është forma e thjeshtë kur nuk duhet kuti.

## Kur diçka dështon

Një përjashtim nga një trajtues, një efekt, një kohëmatës, një detyrë e nisur me spawn ose nga `render()` i një
widget-i shkon te [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Si parazgjedhje
aplikacioni ndalon dhe [`run()`](../../reference/navkit/application.md#applicationrun) e ngre gabimin sapo terminali
të jetë rikthyer. Mbishkruani [`report_error()`](../../reference/navkit/application.md#applicationreport_error) për
ta shfaqur dhe ktheni `True` për të vazhduar, siç bën Navigator me kutinë e tij të gabimeve.
