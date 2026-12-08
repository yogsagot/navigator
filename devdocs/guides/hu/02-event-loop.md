<!-- source: 211bd575d6ff -->
# Az eseményhurok

Minden egyetlen asyncio-hurkon fut, amelyet az [`Application`](../../reference/navkit/application.md#application)
birtokol. A kezelők, az effektek, az időzítők és a rajzolás felváltva futnak rajta; csak a lemez- és hálózati munka
kerül szálakra.

## Indítás és leállítás

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

A [`run()`](../../reference/navkit/application.md#applicationrun) addig blokkol, amíg meg nem hívják az
[`exit(result)`](../../reference/navkit/application.md#applicationexit) metódust, és a `result` értéket adja vissza.
A [`run_async()`](../../reference/navkit/application.md#applicationrun_async) ugyanez korutinként, olyan hívónak,
amelynek már van hurka.

## A hurok egy köre

Minden kör **az összes sorban álló eseményt** felveszi (ez egy köteg), egymás után kiosztja őket, lefuttatja az
általuk sorba állított reaktív effekteket, majd **egyetlen** képkockát rajzol. A képkockát az előzőhöz hasonlítja,
így csak a megváltozott cellák íródnak ki. Egy beillesztés vagy egy egérrel húzás egyetlen újrarajzolásba kerül,
nem eseményenként egybe.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Egy widget az [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) hívásával kér újrarajzolást; ha
valamelyik reaktív attribútumának értéket ad, ez magától megtörténik.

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

## Események küldése

A [`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) úgy állít sorba egy eseményt, mintha a
terminál küldte volna. Az esemény a jelenlegi köteghez csatlakozik. Másik szálból ehelyett a
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) metódust használja.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## A kezelők `async def` függvények

Minden `on_*` metódusra várakozás (await) történik, ezért `async def` kell legyen; egy sima `def` már az osztály
létrehozásakor elutasításra kerül.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Azok az életciklus-hookok, amelyekre a hívás helyén nem lehet várni, nem kapnak `on_` nevet: a
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) és az
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sima metódusok.

## A kezelő elindítja a munkát, de nem várja meg

A hurok csak akkor rajzol, amikor a kezelő visszatért. Az a kezelő, amely olyasmire vár, amit egy későbbi
billentyűleütés oldana meg -- egy párbeszédablak válaszára --, feltartja a hurkot: a párbeszédablak sosem rajzolódik
ki, és a billentyű sosem érkezik meg. Az ilyen munkát a [`spawn()`](../../reference/navkit/widget.md#widgetspawn)
hívással indítsa el, és térjen vissza.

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

A `Dialog.execute()` kivételt dob, ha egy kezelőn belül várnak rá, ahelyett hogy lefagyna. Az elindított feladatot
az alkalmazás megőrzi, leálláskor megszakítja, és a belőle származó kivételt ugyanúgy jelenti, mint egy kezelőét.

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

## Időzítők

A [`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) *seconds*
másodpercenként meghív és bevár egy `async` visszahívást (callback); a
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) egyszer. Mindkettő egy
[`Repeat`](../../reference/navkit/application.md#repeat) objektumot ad vissza, amelyet a `cancel()` állít le. Minden
ütem egy eseményhez hasonlóan egy kötegen belül fut, így utána az effektek lefutnak, és egy képkocka rajzolódik ki.

Egy widget időzítőjét a `mounted()` metódusban indítsa el, és az `unmounting()` metódusban állítsa le:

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

## Ami a lemezre várhat, az nem fut a hurkon

Egy lassú lemez vagy egy elérhetetlen hálózati csatolás nem fagyaszthatja le a képernyőt. Az olvasás, az írás és a
listázás szálra kerül; a hurok csak a választ veszi át. Kivételt képeznek az egyetlen, olcsó rendszerhívások egy
olyan útvonalon, amelyet a felhasználó épp most adott meg.

Egy widget kisebb olvasásához használja a
[`navml.background.Background`](../../reference/navml/background.md#background) osztályt: a
`run(widget, func, *args, done=...)` egy szálon meghívja a `func(*args)` függvényt, majd a hurkon a
`done(outcome)` függvényt, és felébreszti az alkalmazást, hogy a változás kirajzolódjon. Ha nem fut alkalmazás,
azonnal válaszol.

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

A szál csak sima értékekhez nyúlhat, soha nem reaktív attribútumhoz vagy widgethez: az eredményt adja át a
`done`-nak.

Folyamatjelző ablakkal kísért hosszú művelethez a Navigatornak ott van a
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ez a `func` függvényt
egy szálon futtatja, és az ablakot csak akkor nyitja meg, ha a munka egy pillanatnál tovább tart; az ablak
*Mégse* gombja leállítja a [`Job`](../../reference/navigator/lib/system/job.md#job) objektumot, amelyet a
munkavégző szál ellenőriz.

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

Egy elindított feladaton belül az `await asyncio.to_thread(func)` az egyszerű forma, ha nem kell ablak.

## Ha valami meghiúsul

Egy kezelőből, effektből, időzítőből, elindított feladatból vagy egy widget `render()` metódusából származó kivétel
az [`Application.fail()`](../../reference/navkit/application.md#applicationfail) metódushoz kerül. Alapértelmezés
szerint az alkalmazás leáll, és a [`run()`](../../reference/navkit/application.md#applicationrun) a terminál
visszaállítása után kiváltja a hibát. Írja felül a
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) metódust, hogy megjelenítse, és
adjon vissza `True` értéket a folytatáshoz, ahogy a Navigator teszi a hibaablakával.
