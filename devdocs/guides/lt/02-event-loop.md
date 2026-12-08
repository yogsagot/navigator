<!-- source: 211bd575d6ff -->
# Įvykių ciklas

Viskas vyksta viename asyncio cikle, kurį valdo [`Application`](../../reference/navkit/application.md#application).
Apdorojimo funkcijos, efektai, laikmačiai ir piešimas jame vykdomi paeiliui; tik darbas su disku ir tinklu
perduodamas gijoms.

## Paleidimas ir sustabdymas

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokuoja, kol iškviečiamas
[`exit(result)`](../../reference/navkit/application.md#applicationexit), ir grąžina `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) yra tas pats kaip korutina, skirta
kviečiančiajam kodui, kuris jau turi ciklą.

## Vienas ciklo ratas

Kiekvienas ratas paima **visus eilėje laukiančius įvykius** (paketą), perduoda juos vieną po kito, paleidžia jų
į eilę įtrauktus reaktyviuosius efektus ir tada nupiešia **vieną** kadrą. Kadras palyginamas su ankstesniu, todėl
išvedami tik pasikeitę langeliai. Įklijavimas ar pelės tempimas kainuoja vieną perpiešimą, o ne po vieną kiekvienam
įvykiui.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Valdiklis prašo perpiešimo metodu [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); priskyrus
reikšmę vienam iš jo reaktyviųjų atributų, tai padaroma už jus.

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

## Įvykių siuntimas

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) įtraukia įvykį į eilę taip, lyg jį būtų
atsiuntęs terminalas. Jis prisijungia prie dabartinio paketo. Iš kitos gijos vietoj jo naudokite
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Apdorojimo funkcijos yra `async def`

Kiekvienas `on_*` metodas yra laukiamas (awaited), todėl jis turi būti `async def`; paprastas `def` atmetamas
kuriant klasę.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Gyvavimo ciklo kabliukai, kurių negalima laukti ten, kur jie kviečiami, neturi `on_` pavadinimo:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ir
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) yra paprasti metodai.

## Apdorojimo funkcija darbą pradeda, bet jo nelaukia

Ciklas piešia tik tada, kai apdorojimo funkcija grįžta. Apdorojimo funkcija, kuri laukia to, ką išspręstų vėlesnis
klavišo paspaudimas -- dialogo lango atsakymo, -- sulaiko ciklą: dialogo langas niekada nenupiešiamas, o klavišas
niekada neateina. Tokį darbą pradėkite su [`spawn()`](../../reference/navkit/widget.md#widgetspawn) ir grįžkite.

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

`Dialog.execute()`, užuot pakibęs, iškelia išimtį, jei jo laukiama apdorojimo funkcijos viduje. Paleistą užduotį
saugo programa, ji atšaukiama programai sustojus, o jos išimtis pranešama taip pat, kaip apdorojimo funkcijos.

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

## Laikmačiai

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) kas *seconds* sekundžių
laukia `async` atgalinio iškvietimo funkcijos (callback);
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) -- vieną kartą. Abu grąžina
[`Repeat`](../../reference/navkit/application.md#repeat), kurį galima atšaukti `cancel()`. Kiekvienas tikšėjimas
vykdomas paketo viduje kaip įvykis, todėl po jo efektai išvykdomi ir nupiešiamas vienas kadras.

Valdiklio laikmatį paleiskite `mounted()` ir atšaukite `unmounting()`:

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

## Niekas, kas gali laukti disko, nevykdoma cikle

Lėtas diskas ar nebeveikiantis tinklo prijungimas neturi užšaldyti ekrano. Skaitymas, rašymas ir katalogų sąrašai
perduodami gijai; ciklas tik priima atsakymą. Išimtis -- pavieniai pigūs sisteminiai kvietimai keliui, kurį naudotojas
ką tik nurodė.

Nedideliam valdiklio skaitymui naudokite
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
iškviečia `func(*args)` gijoje, tada `done(outcome)` cikle ir pažadina programą, kad pakeitimas būtų nupieštas. Kai
jokia programa neveikia, atsako iš karto.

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

Gija gali liesti tik paprastas reikšmes, niekada reaktyviojo atributo ar valdiklio: rezultatą perduokite `done`.

Ilgai operacijai su eigos langu Navigator turi
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ji vykdo `func` gijoje ir
atidaro langą tik tada, kai darbas trunka ilgiau nei akimirką; lango mygtukas *Atšaukti* sustabdo
[`Job`](../../reference/navigator/lib/system/job.md#job), kurį darbinė gija tikrina.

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

Paleistos užduoties viduje `await asyncio.to_thread(func)` yra paprastas būdas, kai lango nereikia.

## Kai kas nors nepavyksta

Išimtis iš apdorojimo funkcijos, efekto, laikmačio, paleistos užduoties ar valdiklio `render()` perduodama
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Pagal numatymą programa sustoja, o
[`run()`](../../reference/navkit/application.md#applicationrun) iškelia klaidą, kai terminalas atkuriamas. Perrašykite
[`report_error()`](../../reference/navkit/application.md#applicationreport_error), kad ją parodytumėte, ir grąžinkite
`True`, kad darbas tęstųsi, kaip Navigator daro su savo klaidos langu.
