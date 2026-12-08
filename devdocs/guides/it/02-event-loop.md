<!-- source: 211bd575d6ff -->
# Il ciclo degli eventi

Tutto gira su un solo ciclo asyncio, posseduto da [`Application`](../../reference/navkit/application.md#application).
Gestori, effetti, timer e disegno vi si alternano; soltanto il lavoro su disco e in rete va nei thread.

## Avvio e arresto

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) si blocca finché non viene chiamato
[`exit(result)`](../../reference/navkit/application.md#applicationexit) e restituisce `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) è la stessa cosa sotto forma di
coroutine, per un chiamante che ha già un ciclo.

## Un giro del ciclo

Ogni giro prende **tutti gli eventi in coda** (un lotto), li smista uno dopo l'altro, esegue gli effetti reattivi
che hanno messo in coda e poi disegna **un solo** frame. Il frame viene confrontato con il precedente, quindi si
scrivono soltanto le celle cambiate. Un incolla o un trascinamento del mouse costa un solo ridisegno, non uno per
evento.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Un widget chiede un ridisegno con [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); assegnare uno
dei suoi attributi reattivi lo fa al posto tuo.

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

## Inviare eventi

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) mette in coda un evento come se l'avesse
inviato il terminale. Entra nel lotto corrente. Da un altro thread usa invece
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## I gestori sono `async def`

Ogni metodo `on_*` viene atteso con await, quindi deve essere `async def`; un semplice `def` viene rifiutato quando
si crea la classe.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Gli hook del ciclo di vita che non possono essere attesi nel punto in cui vengono chiamati non hanno un nome `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) e
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sono metodi normali.

## Un gestore avvia il lavoro, non lo aspetta

Il ciclo disegna solo dopo che il gestore è tornato. Un gestore che attende qualcosa che verrebbe risolto da una
pressione di tasto successiva -- la risposta di una finestra di dialogo -- blocca il ciclo: la finestra di dialogo
non viene mai disegnata e il tasto non arriva mai. Avvia un lavoro del genere con
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) e ritorna.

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

`Dialog.execute()` solleva un'eccezione se viene atteso dentro un gestore, invece di restare bloccato. Un task
avviato con spawn è conservato dall'applicazione, annullato quando questa si ferma, e una sua eccezione viene
segnalata come quella di un gestore.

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

## Timer

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) attende una callback
`async` ogni *seconds* secondi; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) una
volta sola. Entrambi restituiscono un [`Repeat`](../../reference/navkit/application.md#repeat) su cui chiamare
`cancel()`. Ogni scatto viene eseguito dentro un lotto come un evento, quindi gli effetti vengono eseguiti e dopo
viene disegnato un frame.

Avvia il timer di un widget in `mounted()` e annullalo in `unmounting()`:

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

## Niente che possa attendere un disco gira sul ciclo

Un disco lento o un mount di rete morto non devono bloccare lo schermo. Lettura, scrittura ed elenco dei file vanno
in un thread; il ciclo prende soltanto la risposta. L'eccezione sono le singole chiamate di sistema economiche su un
percorso appena indicato dall'utente.

Per una piccola lettura di un widget usa
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
chiama `func(*args)` in un thread, poi `done(outcome)` sul ciclo, e risveglia l'applicazione perché la modifica
venga disegnata. Se nessuna applicazione è in esecuzione, risponde subito.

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

Il thread può toccare soltanto valori semplici, mai un attributo reattivo o un widget: passa il risultato a `done`.

Per un'operazione lunga con un riquadro di avanzamento, Navigator ha
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Esegue `func` in un
thread e apre il riquadro solo se il lavoro dura più di un attimo; il pulsante Annulla del riquadro ferma il
[`Job`](../../reference/navigator/lib/system/job.md#job), che il worker controlla.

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

Dentro un task avviato con spawn, `await asyncio.to_thread(func)` è la forma semplice quando non serve un riquadro.

## Quando qualcosa va storto

Un'eccezione da un gestore, un effetto, un timer, un task avviato con spawn o dal `render()` di un widget va a
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Per impostazione predefinita
l'applicazione si ferma e [`run()`](../../reference/navkit/application.md#applicationrun) solleva l'errore una volta
ripristinato il terminale. Ridefinisci
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) per mostrarlo e restituisci `True`
per continuare, come fa Navigator con il suo riquadro di errore.
