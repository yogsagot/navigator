<!-- source: 211bd575d6ff -->
# Pętla zdarzeń

Wszystko działa w jednej pętli asyncio, której właścicielem jest
[`Application`](../../reference/navkit/application.md#application). Procedury obsługi, efekty, timery i rysowanie
wykonują się w niej po kolei; do wątków trafia tylko praca z dyskiem i siecią.

## Uruchamianie i zatrzymywanie

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokuje, dopóki nie zostanie wywołane
[`exit(result)`](../../reference/navkit/application.md#applicationexit), i zwraca `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) robi to samo jako korutyna, dla kodu,
który ma już własną pętlę.

## Jeden obrót pętli

Każdy obrót bierze **wszystkie zdarzenia czekające w kolejce** (partię), rozsyła je jedno po drugim, wykonuje
zakolejkowane przez nie efekty reaktywne, a potem rysuje **jedną** klatkę. Klatka jest porównywana z poprzednią, więc
wysyłane są tylko zmienione komórki. Wklejenie tekstu albo przeciąganie myszą kosztuje jedno przerysowanie, a nie
jedno na każde zdarzenie.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widżet prosi o przerysowanie przez [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); przypisanie
któregoś z jego atrybutów reaktywnych robi to samo automatycznie.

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

## Wysyłanie zdarzeń

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) dodaje zdarzenie do kolejki, tak jakby wysłał
je terminal. Trafia ono do bieżącej partii. Z innego wątku należy zamiast tego użyć
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Procedury obsługi są `async def`

Każda metoda `on_*` jest wywoływana przez `await`, więc musi być `async def`; zwykłe `def` jest odrzucane już przy
tworzeniu klasy.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Metody cyklu życia, na których nie da się wykonać `await` w miejscu wywołania, nie mają nazwy z `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) i
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) to zwykłe metody.

## Procedura obsługi rozpoczyna pracę, ale na nią nie czeka

Pętla rysuje dopiero wtedy, gdy procedura obsługi zwróci sterowanie. Procedura, która czeka (`await`) na coś, co
rozstrzygnie dopiero późniejsze naciśnięcie klawisza -- na odpowiedź okna dialogowego -- blokuje pętlę: okno nigdy
nie zostanie narysowane, a klawisz nigdy nie dotrze. Taką pracę należy uruchomić przez
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) i od razu wrócić.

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

`Dialog.execute()` zgłasza wyjątek, jeśli czeka się na nie wewnątrz procedury obsługi, zamiast się zawiesić.
Uruchomione zadanie przechowuje aplikacja, anuluje je przy zatrzymaniu, a wyjątek z niego zgłasza tak samo jak wyjątek
z procedury obsługi.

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

## Timery

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) czeka (`await`) na wywołanie
zwrotne `async` co *seconds* sekund;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) robi to raz. Obie zwracają
[`Repeat`](../../reference/navkit/application.md#repeat), który można anulować przez `cancel()`. Każde tyknięcie
wykonuje się w partii, tak jak zdarzenie, więc po nim efekty są wykonywane i rysowana jest jedna klatka.

Timer widżetu należy uruchamiać w `mounted()` i anulować w `unmounting()`:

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

## Nic, co może czekać na dysk, nie działa w pętli

Wolny dysk albo martwy zasób sieciowy nie może zamrozić ekranu. Odczyt, zapis i listowanie katalogów idą do wątku;
pętla tylko odbiera wynik. Wyjątkiem są pojedyncze tanie wywołania systemowe na ścieżce, którą użytkownik właśnie
podał.

Do małego odczytu widżetu służy [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` wywołuje `func(*args)` w wątku, potem `done(outcome)` w pętli i budzi
aplikację, aby zmiana została narysowana. Gdy żadna aplikacja nie działa, odpowiada od razu.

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

Wątek może dotykać tylko zwykłych wartości, nigdy atrybutu reaktywnego ani widżetu: wynik należy przekazać do
`done`.

Do długiej operacji z oknem postępu Navigator ma
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Uruchamia `func` w
wątku i otwiera okno tylko wtedy, gdy praca trwa dłużej niż chwilę; przycisk *Anuluj* w tym oknie zatrzymuje
[`Job`](../../reference/navigator/lib/system/job.md#job), który wątek roboczy sprawdza.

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

Wewnątrz uruchomionego zadania prostszą formą, gdy okno nie jest potrzebne, jest `await asyncio.to_thread(func)`.

## Gdy coś zawiedzie

Wyjątek z procedury obsługi, efektu, timera, uruchomionego zadania albo z `render()` widżetu trafia do
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Domyślnie aplikacja się zatrzymuje, a
[`run()`](../../reference/navkit/application.md#applicationrun) zgłasza błąd po przywróceniu terminala. Można
nadpisać [`report_error()`](../../reference/navkit/application.md#applicationreport_error), aby go pokazać, i zwrócić
`True`, aby działać dalej -- tak robi Navigator ze swoim oknem błędu.
