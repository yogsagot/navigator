<!-- source: 211bd575d6ff -->
# Wakalar sikli

Hemme zat [`Application`](../../reference/navkit/application.md#application)-yň eýeçiligindäki bir asyncio siklinde
işleýär. Işleýjiler, effektler, taýmerler we çyzmak onda nobata işleýär; diňe disk we tor işi akymlara gidýär.

## Başlamak we togtatmak

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun)
[`exit(result)`](../../reference/navkit/application.md#applicationexit) çagyrylýança garaşýar we `result`-y gaýtarýar.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) şol bir zat, ýöne korutina görnüşinde:
eýýäm sikli bolan çagyryjy üçin.

## Sikliň bir aýlawy

Her aýlaw **nobatdaky ähli wakalary** (toplumy) alýar, olary birin-birin ýaýradýar, olaryň nobata goýan reaktiw
effektlerini işledýär we soňra **bir** kadr çyzýar. Kadr öňküsi bilen deňeşdirilýär, şonuň üçin diňe üýtgän
öýjükler ýazylýar. Goýmak ýa-da syçany süýräp çekmek her waka üçin däl-de, bir gezek täzeden çyzmaga düşýär.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widjet [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) bilen täzeden çyzmagy soraýar; onuň reaktiw
atributlarynyň birine baha bermek muny siziň üçin edýär.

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

## Wakalary ibermek

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) wakany terminal iberen ýaly nobata goýýar. Ol
häzirki topluma goşulýar. Başga akymdan munuň ýerine
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) ulanyň.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Işleýjiler `async def`

Her `on_*` metody garaşylýar (await), şonuň üçin ol `async def` bolmaly; ýönekeý `def` klas döredilende ret edilýär.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Çagyrylýan ýerinde garaşylyp bilinmeýän ýaşaýyş sikli ilgeklerinde `on_` ady ýok:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) we
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ýönekeý metodlardyr.

## Işleýji işi başlaýar; oňa garaşmaýar

Sikl diňe işleýji gaýdyp gelenden soň çyzýar. Soňky düwme basyşy bilen çözüljek bir zada -- dialog penjiresiniň
jogabyna -- garaşýan işleýji sikli saklaýar: dialog penjiresi hiç haçan çyzylmaýar we düwme hiç haçan gelmeýär.
Şeýle işi [`spawn()`](../../reference/navkit/widget.md#widgetspawn) bilen başlaň we gaýdyp geliň.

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

`Dialog.execute()` işleýjiniň içinde garaşylsa, asylyp galmagyň ýerine kadadan çykma döredýär. Başlanan ýumuşy
programma saklaýar, programma duranda ony ýatyrýar, ondan çykan kadadan çykma bolsa işleýjiniňki ýaly habar
berilýär.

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

## Taýmerler

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) `async` yzyna
çagyryşa (callback) her *seconds* sekuntda garaşýar; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
bir gezek. Ikisi hem `cancel()` üçin [`Repeat`](../../reference/navkit/application.md#repeat) gaýtarýar. Her urgy
waka ýaly toplumyň içinde işleýär, şonuň üçin ondan soň effektler işledilýär we bir kadr çyzylýar.

Widjetiň taýmerini `mounted()` içinde başlaň we `unmounting()` içinde ýatyryň:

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

## Diske garaşyp biljek hiç zat siklde işlemeýär

Haýal disk ýa-da jogap bermeýän tor montažy ekrany doňdurmaly däl. Okamak, ýazmak we sanawy almak akyma gidýär;
sikl diňe jogaby alýar. Ulanyjynyň ýaňy atlandyran ýoluna edilýän ýekeje arzan ulgam çagyryşlary kadadan
çykmadyr.

Widjetiň kiçi okamagy üçin [`navml.background.Background`](../../reference/navml/background.md#background) ulanyň:
`run(widget, func, *args, done=...)` `func(*args)`-y akymda çagyrýar, soňra siklde `done(outcome)`-y çagyrýar we
üýtgeşmäniň çyzylmagy üçin programmany oýarýar. Hiç bir programma işlemeýän bolsa, ol derrew jogap berýär.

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

Akym diňe ýönekeý bahalara degip biler, hiç haçan reaktiw atributa ýa-da widjete däl: netijäni `done`-a beriň.

Progres penjiresi bilen uzak amal üçin Navigator-da
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) bar. Ol `func`-y akymda
işledýär we penjiräni diňe iş bir salymdan uzaga çekse açýar; penjiräniň *Bes et* düwmesi işçi akymyň barlaýan
[`Job`](../../reference/navigator/lib/system/job.md#job)-yny togtadýar.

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

Başlanan ýumuşyň içinde, penjire gerek bolmasa, `await asyncio.to_thread(func)` ýönekeý görnüşdir.

## Bir zat şowsuz bolanda

Işleýjiden, effektden, taýmerden, başlanan ýumuşdan ýa-da widjetiň `render()`-inden çykan kadadan çykma
[`Application.fail()`](../../reference/navkit/application.md#applicationfail)-e gidýär. Adatça programma durýar we
[`run()`](../../reference/navkit/application.md#applicationrun) terminal öňki ýagdaýyna getirilenden soň ýalňyşlygy
döredýär. Ony görkezmek we dowam etmek üçin `True` gaýtarmak maksady bilen
[`report_error()`](../../reference/navkit/application.md#applicationreport_error)-y täzeden kesgitläň, Navigator öz
ýalňyşlyk penjiresi bilen şeýle edýär.
