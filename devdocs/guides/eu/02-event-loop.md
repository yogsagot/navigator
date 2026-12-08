<!-- source: 211bd575d6ff -->
# Gertaera-begizta

Dena asyncio begizta bakar batean exekutatzen da, [`Application`](../../reference/navkit/application.md#application)
klasearena. Kudeatzaileek, efektuek, tenporizadoreek eta margotzeak txandaka erabiltzen dute; diskoko eta sareko lana
soilik doa harietara.

## Abiaraztea eta geldiaraztea

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) metodoa blokeatuta geratzen da
[`exit(result)`](../../reference/navkit/application.md#applicationexit) deitu arte, eta `result` itzultzen du.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) gauza bera da korrutina gisa, dagoeneko
begizta bat duen deitzaile batentzat.

## Begiztaren txanda bat

Txanda bakoitzak **ilaran dagoen gertaera oro** hartzen du (sorta bat), bata bestearen atzetik banatzen ditu, haiek
ilaratutako efektu erreaktiboak exekutatzen ditu, eta ondoren fotograma **bakar bat** margotzen du. Fotograma
aurrekoarekin alderatzen da, eta aldatutako gelaxkak soilik idazten dira. Itsaste batek edo saguaren arrastatze batek
berriro margotze bakarra kostatzen du, ez bat gertaera bakoitzeko.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget batek berriro margotzea eskatzen du [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)
metodoarekin; bere atributu erreaktiboetako bati balio bat esleitzeak zure ordez egiten du.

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

## Gertaerak bidaltzea

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) metodoak gertaera bat ilaran jartzen du,
terminalak bidali izan balu bezala. Uneko sortara batzen da. Beste hari batetik, erabili
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) haren ordez.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Kudeatzaileak `async def` dira

`on_*` metodo oro await bidez itxaroten da, beraz `async def` izan behar du; `def` arrunt bat baztertu egiten da
klasea sortzean.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Deitzen diren lekuan itxaron ezin daitezkeen bizi-zikloko amuek ez dute `on_` izenik:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) eta
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) metodo arruntak dira.

## Kudeatzaile batek lana abiarazten du; ez du haren zain geratzen

Begiztak kudeatzailea itzuli ondoren soilik margotzen du. Geroagoko tekla-sakatze batek ebatziko lukeen zerbaiten
zain (await) geratzen den kudeatzaile batek -- elkarrizketa-koadro baten erantzunaren zain, adibidez -- begizta
blokeatzen du: elkarrizketa-koadroa ez da inoiz margotzen eta tekla ez da inoiz iristen. Abiarazi horrelako lana
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) bidez eta itzuli.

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

`Dialog.execute()` metodoak salbuespena jaurtitzen du kudeatzaile baten barruan itxaroten bada, blokeatuta geratu
beharrean. Aplikazioak abiarazitako ataza gordetzen du, gelditzean bertan behera uzten du, eta atazaren salbuespen
bat kudeatzaile batena bezala jakinarazten da.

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

## Tenporizadoreak

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) metodoak `async`
atzera-dei (callback) bat itxaroten du *seconds* segundoro;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) metodoak behin. Biek
[`Repeat`](../../reference/navkit/application.md#repeat) bat itzultzen dute, `cancel()` bidez bertan behera uzteko.
Tick bakoitza sorta baten barruan exekutatzen da gertaera bat bezala, beraz efektuak hustu egiten dira eta haren
ondoren fotograma bat margotzen da.

Abiarazi widget baten tenporizadorea `mounted()` metodoan eta utzi bertan behera `unmounting()` metodoan:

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

## Disko baten zain egon daitekeen ezer ez da begiztan exekutatzen

Disko motel batek edo sareko muntaketa hil batek ez du pantaila izoztu behar. Irakurtzea, idaztea eta zerrendatzea
hari batera doaz; begiztak erantzuna soilik hartzen du. Erabiltzaileak izendatu berri duen bide-izen baten gaineko
sistema-dei merke bakarrak dira salbuespena.

Widget baten irakurketa txiki baterako, erabili
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
deiak `func(*args)` deitzen du hari batean, gero `done(outcome)` begiztan, eta aplikazioa esnatzen du aldaketa
margotu dadin. Aplikaziorik exekutatzen ari ez bada, berehala erantzuten du.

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

Hariak balio arruntak soilik uki ditzake, inoiz ez atributu erreaktibo bat edo widget bat: eman emaitza `done`
funtzioari.

Aurrerapen-koadroa duen eragiketa luze baterako, Navigatorrek
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) du. `func` hari batean
exekutatzen du eta koadroa irekitzen du lanak une bat baino gehiago irauten badu soilik; koadroaren *Utzi* botoiak
[`Job`](../../reference/navigator/lib/system/job.md#job) gelditzen du, eta langileak hori egiaztatzen du.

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

Abiarazitako ataza baten barruan, `await asyncio.to_thread(func)` da forma arrunta koadrorik nahi ez denean.

## Zerbaitek huts egiten duenean

Kudeatzaile baten, efektu baten, tenporizadore baten, abiarazitako ataza baten edo widget baten `render()`
metodoaren salbuespena [`Application.fail()`](../../reference/navkit/application.md#applicationfail) metodora doa.
Lehenespenez aplikazioa gelditu egiten da eta [`run()`](../../reference/navkit/application.md#applicationrun)
metodoak errorea jaurtitzen du terminala lehengoratu ondoren. Gainidatzi
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) errorea erakusteko, eta itzuli
`True` jarraitzeko, Navigatorrek bere errore-koadroarekin egiten duen bezala.
