<!-- source: 211bd575d6ff -->
# Smyčka událostí

Všechno běží v jedné smyčce asyncio, kterou vlastní [`Application`](../../reference/navkit/application.md#application).
Obsluhy, efekty, časovače i vykreslování se v ní střídají; do vláken jde jen práce s diskem a sítí.

## Spuštění a ukončení

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokuje, dokud se nezavolá
[`exit(result)`](../../reference/navkit/application.md#applicationexit), a vrátí `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) dělá totéž jako korutina, pro volajícího,
který už smyčku má.

## Jedna otáčka smyčky

Každá otáčka vezme **všechny události ve frontě** (dávku), rozešle je jednu po druhé, spustí reaktivní efekty, které
naplánovaly, a pak vykreslí **jeden** snímek. Snímek se porovná s předchozím, takže se zapíší jen změněné buňky.
Vložení ze schránky nebo tažení myší stojí jedno překreslení, ne jedno za každou událost.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget si o překreslení řekne metodou [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); přiřazení
do některého z jeho reaktivních atributů to udělá za vás.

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

## Odesílání událostí

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) zařadí událost do fronty, jako by ji poslal
terminál. Připojí se k aktuální dávce. Z jiného vlákna použijte místo toho
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Obsluhy jsou `async def`

Na každou metodu `on_*` se čeká (await), proto musí být `async def`; obyčejné `def` je odmítnuto už při vytvoření
třídy.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Háčky životního cyklu, na které nelze tam, kde se volají, čekat, nemají jméno `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) a
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) jsou obyčejné metody.

## Obsluha práci spouští, nečeká na ni

Smyčka vykresluje až po návratu z obsluhy. Obsluha, která čeká na něco, co by vyřešil až pozdější stisk klávesy
(odpověď dialogového okna), drží smyčku: dialogové okno se nikdy nevykreslí a klávesa nikdy nedorazí. Takovou práci
spusťte metodou [`spawn()`](../../reference/navkit/widget.md#widgetspawn) a vraťte se.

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

`Dialog.execute()` vyvolá výjimku, když se na něj čeká uvnitř obsluhy, místo aby se zasekl. Spuštěnou úlohu si
aplikace drží, zruší ji při ukončení a výjimka z ní se hlásí stejně jako výjimka z obsluhy.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) čeká na `async`
callback každých *seconds* sekund; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
jednou. Obě vracejí [`Repeat`](../../reference/navkit/application.md#repeat), který lze zrušit metodou `cancel()`.
Každý tik běží uvnitř dávky jako událost, takže se po něm spustí efekty a vykreslí jeden snímek.

Časovač widgetu spusťte v `mounted()` a zrušte v `unmounting()`:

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

## Nic, co může čekat na disk, neběží ve smyčce

Pomalý disk nebo mrtvé síťové připojení nesmí zmrazit obrazovku. Čtení, zápis i výpis adresářů jdou do vlákna;
smyčka jen převezme odpověď. Výjimkou jsou jednotlivá levná systémová volání na cestě, kterou uživatel právě zadal.

Pro malé čtení widgetu použijte [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` zavolá `func(*args)` ve vlákně, pak `done(outcome)` ve smyčce a probudí
aplikaci, aby se změna vykreslila. Když žádná aplikace neběží, odpoví hned.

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

Vlákno smí sahat jen na obyčejné hodnoty, nikdy na reaktivní atribut ani na widget: výsledek předejte do `done`.

Pro dlouhou operaci s oknem průběhu má Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Spustí `func` ve vlákně a
okno otevře, jen když práce trvá déle než okamžik; tlačítko Storno v okně zastaví
[`Job`](../../reference/navigator/lib/system/job.md#job), který pracovní vlákno kontroluje.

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

Uvnitř spuštěné úlohy je `await asyncio.to_thread(func)` jednoduchou formou, když okno průběhu není potřeba.

## Když něco selže

Výjimka z obsluhy, efektu, časovače, spuštěné úlohy nebo z metody `render()` widgetu jde do
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Ve výchozím stavu se aplikace zastaví a
[`run()`](../../reference/navkit/application.md#applicationrun) chybu vyvolá, jakmile je terminál obnoven. Přepište
[`report_error()`](../../reference/navkit/application.md#applicationreport_error), aby ji zobrazila, a vraťte `True`,
chcete-li pokračovat, jak to Navigator dělá se svým oknem chyby.
