<!-- source: 211bd575d6ff -->
# Petlja događaja

Sve se izvodi na jednoj asyncio petlji, koja pripada [`Application`](../../reference/navkit/application.md#application).
Rukovatelji, efekti, mjerači vremena i iscrtavanje izmjenjuju se na njoj; samo rad s diskom i mrežom ide u niti.

## Pokretanje i zaustavljanje

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokira dok se ne pozove
[`exit(result)`](../../reference/navkit/application.md#applicationexit) i vraća `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) je isto kao korutina, za pozivatelja koji
već ima petlju.

## Jedan krug petlje

Svaki krug uzima **sve događaje koji čekaju u redu** (skupinu, batch), raspoređuje ih jedan za drugim, izvodi
reaktivne efekte koje su stavili u red, a zatim iscrtava **jedan** okvir (frame). Okvir se uspoređuje s prethodnim,
pa se zapisuju samo promijenjene ćelije. Lijepljenje ili povlačenje mišem stoji jedno ponovno iscrtavanje, a ne po
jedno za svaki događaj.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget traži ponovno iscrtavanje pozivom [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate);
dodjela nekom od njegovih reaktivnih atributa to čini umjesto vas.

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

## Slanje događaja

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) stavlja događaj u red kao da ga je poslao
terminal. Pridružuje se trenutnoj skupini. Iz druge niti koristite
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Rukovatelji su `async def`

Na svaku se metodu `on_*` čeka (await), pa mora biti `async def`; obični `def` odbija se već pri stvaranju klase.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Kuke životnog ciklusa na koje se ne može čekati ondje gdje se pozivaju nemaju naziv `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) i
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) obične su metode.

## Rukovatelj pokreće posao; ne čeka ga

Petlja iscrtava tek kad se rukovatelj vrati. Rukovatelj koji čeka nešto što bi razriješio kasniji pritisak tipke --
odgovor dijaloškog okvira -- drži petlju: dijaloški okvir nikad se ne iscrta, a tipka nikad ne stigne. Takav posao
pokrenite pomoću [`spawn()`](../../reference/navkit/widget.md#widgetspawn) i vratite se.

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

`Dialog.execute()` baca iznimku ako se na nj čeka unutar rukovatelja, umjesto da zaglavi. Pokrenuti zadatak čuva
aplikacija, otkazuje se kad se ona zaustavi, a iznimka iz njega prijavljuje se kao i iznimka rukovatelja.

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

## Mjerači vremena

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) čeka `async` povratni
poziv (callback) svakih *seconds* sekundi; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
jednom. Oba vraćaju [`Repeat`](../../reference/navkit/application.md#repeat) za `cancel()`. Svaki otkucaj izvodi se
unutar skupine kao i događaj, pa se nakon njega izvode efekti i iscrtava jedan okvir.

Mjerač vremena widgeta pokrenite u `mounted()`, a otkažite u `unmounting()`:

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

## Ništa što može čekati na disk ne izvodi se na petlji

Spor disk ili mrtvo mrežno montiranje ne smiju zamrznuti zaslon. Čitanje, pisanje i ispisivanje sadržaja idu u nit;
petlja samo preuzima odgovor. Iznimka su pojedinačni jeftini sistemski pozivi nad putanjom koju je korisnik upravo
naveo.

Za malo čitanje widgeta koristite [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` poziva `func(*args)` u niti, zatim `done(outcome)` na petlji, i budi aplikaciju
kako bi se promjena iscrtala. Kad nijedna aplikacija nije pokrenuta, odgovara odmah.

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

Nit smije dirati samo obične vrijednosti, nikad reaktivni atribut ni widget: rezultat predajte metodi `done`.

Za dugu operaciju s okvirom napretka Navigator ima
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ona izvodi `func` u niti i
otvara okvir samo ako posao potraje dulje od trenutka; gumb *Odustani* u okviru zaustavlja
[`Job`](../../reference/navigator/lib/system/job.md#job), što radnik provjerava.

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

Unutar pokrenutog zadatka `await asyncio.to_thread(func)` je jednostavan oblik kad okvir nije potreban.

## Kad nešto pođe po zlu

Iznimka iz rukovatelja, efekta, mjerača vremena, pokrenutog zadatka ili metode `render()` nekog widgeta ide u
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Prema zadanim postavkama aplikacija se
zaustavlja, a [`run()`](../../reference/navkit/application.md#applicationrun) baca tu pogrešku nakon što se terminal
vrati u prijašnje stanje. Nadjačajte [`report_error()`](../../reference/navkit/application.md#applicationreport_error)
kako biste je prikazali i vratite `True` da biste nastavili, kao što Navigator čini svojim okvirom s pogreškom.
