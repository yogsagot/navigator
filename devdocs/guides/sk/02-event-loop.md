<!-- source: 211bd575d6ff -->
# Slučka udalostí

Všetko beží na jednej slučke asyncio, ktorú vlastní [`Application`](../../reference/navkit/application.md#application).
Obsluhy, efekty, časovače aj vykresľovanie sa na nej striedajú; do vlákien ide iba práca s diskom a sieťou.

## Spustenie a zastavenie

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokuje, kým sa nezavolá
[`exit(result)`](../../reference/navkit/application.md#applicationexit), a vráti `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) je to isté ako korutina, pre volajúceho,
ktorý už slučku má.

## Jedno otočenie slučky

Každé otočenie vezme **všetky udalosti vo fronte** (dávku), postupne ich rozošle, spustí reaktívne efekty, ktoré
zaradili do fronty, a potom vykreslí **jednu** snímku. Snímka sa porovná s predchádzajúcou, takže sa zapíšu iba
zmenené bunky. Vloženie textu alebo ťahanie myšou stojí jedno prekreslenie, nie jedno na každú udalosť.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget si prekreslenie vyžiada metódou [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); priradenie
do niektorého z jeho reaktívnych atribútov to urobí za vás.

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

## Odosielanie udalostí

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) zaradí udalosť do fronty, ako keby ju poslal
terminál. Pridá sa k aktuálnej dávke. Z iného vlákna namiesto nej použite
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Obsluhy sú `async def`

Na každú metódu `on_*` sa čaká (await), preto musí byť `async def`; obyčajné `def` sa odmietne už pri vytváraní
triedy.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Háčiky životného cyklu, na ktoré sa v mieste volania nedá čakať, nemajú názov `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) a
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sú obyčajné metódy.

## Obsluha prácu spúšťa, nečaká na ňu

Slučka vykresľuje až po návrate obsluhy. Obsluha, ktorá čaká na niečo, čo by vyriešilo až neskoršie stlačenie
klávesu -- odpoveď dialógového okna --, drží slučku: dialóg sa nikdy nevykreslí a kláves nikdy nepríde. Takú prácu
spustite metódou [`spawn()`](../../reference/navkit/widget.md#widgetspawn) a vráťte sa.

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

`Dialog.execute()` vyvolá výnimku, ak sa naň čaká vnútri obsluhy, namiesto toho, aby zamrzol. Spustenú úlohu
(task) si drží aplikácia, pri zastavení ju zruší a výnimka z nej sa ohlási rovnako ako výnimka z obsluhy.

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

## Časovače

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) čaká na `async`
callback každých *seconds* sekúnd; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
raz. Obe vracajú [`Repeat`](../../reference/navkit/application.md#repeat), ktorý sa ruší metódou `cancel()`. Každý
tik beží vnútri dávky ako udalosť, takže sa po ňom spustia efekty a vykreslí sa jedna snímka.

Časovač widgetu spustite v `mounted()` a zrušte v `unmounting()`:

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

## Nič, čo môže čakať na disk, nebeží na slučke

Pomalý disk alebo nedostupné sieťové pripojenie nesmie zmraziť obrazovku. Čítanie, zápis a výpis adresárov idú do
vlákna; slučka iba preberie odpoveď. Výnimkou sú jednotlivé lacné systémové volania na ceste, ktorú používateľ
práve zadal.

Na malé čítanie widgetu použite [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` zavolá `func(*args)` vo vlákne, potom `done(outcome)` na slučke, a prebudí
aplikáciu, aby sa zmena vykreslila. Keď žiadna aplikácia nebeží, odpovie hneď.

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

Vlákno smie siahať iba na obyčajné hodnoty, nikdy na reaktívny atribút ani na widget: výsledok odovzdajte do `done`.

Na dlhú operáciu s oknom priebehu má Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Spustí `func` vo
vlákne a okno otvorí, len ak práca trvá dlhšie ako okamih; tlačidlo *Zrušiť* v okne zastaví
[`Job`](../../reference/navigator/lib/system/job.md#job), ktorý pracovné vlákno kontroluje.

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

Vnútri spustenej úlohy je `await asyncio.to_thread(func)` jednoduchý spôsob, keď okno priebehu netreba.

## Keď niečo zlyhá

Výnimka z obsluhy, efektu, časovača, spustenej úlohy alebo z metódy `render()` widgetu ide do
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Predvolene sa aplikácia zastaví
a [`run()`](../../reference/navkit/application.md#applicationrun) chybu vyvolá, keď je terminál obnovený. Prepíšte
[`report_error()`](../../reference/navkit/application.md#applicationreport_error), aby ste ju zobrazili, a vráťte
`True`, aby aplikácia pokračovala, ako to robí Navigator so svojím oknom chyby.
