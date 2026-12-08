<!-- source: 211bd575d6ff -->
# Bucla de evenimente

Totul rulează pe o singură buclă asyncio, deținută de
[`Application`](../../reference/navkit/application.md#application). Handlerele, efectele, temporizatoarele și
desenarea își așteaptă rândul pe ea; doar lucrul cu discul și cu rețeaua merge pe fire de execuție (threads).

## Pornirea și oprirea

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blochează până când este apelat
[`exit(result)`](../../reference/navkit/application.md#applicationexit) și întoarce `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) este același lucru sub formă de corutină,
pentru un apelant care are deja o buclă.

## O tură a buclei

Fiecare tură ia **toate evenimentele aflate în coadă** (un lot), le distribuie unul după altul, rulează efectele
reactive pe care le-au pus în coadă și apoi desenează **un singur** cadru. Cadrul este comparat cu cel anterior,
astfel încât se scriu doar celulele modificate. O lipire sau o tragere cu mouse-ul costă o singură redesenare, nu
câte una pentru fiecare eveniment.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Un widget cere o redesenare cu [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); atribuirea unuia
dintre atributele sale reactive o face în locul dumneavoastră.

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

## Trimiterea evenimentelor

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) pune un eveniment în coadă ca și cum l-ar fi
trimis terminalul. El se alătură lotului curent. Dintr-un alt fir folosiți în schimb
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handlerele sunt `async def`

Fiecare metodă `on_*` este așteptată cu await, deci trebuie să fie `async def`; un `def` simplu este refuzat la
crearea clasei.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Hook-urile ciclului de viață care nu pot fi așteptate acolo unde sunt apelate nu au un nume `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) și
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sunt metode obișnuite.

## Un handler pornește lucrul; nu îl așteaptă

Bucla desenează doar după ce handlerul se întoarce. Un handler care așteaptă ceva ce ar rezolva o apăsare de tastă
ulterioară -- răspunsul unei casete de dialog -- ține bucla pe loc: caseta de dialog nu este desenată niciodată, iar
tasta nu sosește niciodată. Porniți un astfel de lucru cu [`spawn()`](../../reference/navkit/widget.md#widgetspawn)
și întoarceți-vă.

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

`Dialog.execute()` ridică o excepție dacă este așteptat în interiorul unui handler, în loc să se blocheze. Un task
(sarcină asyncio) pornit astfel este păstrat de aplicație, anulat când aceasta se oprește, iar o excepție din el este raportată ca
una dintr-un handler.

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

## Temporizatoare

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) așteaptă un callback
`async` la fiecare *seconds* secunde; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) o
singură dată. Ambele întorc un [`Repeat`](../../reference/navkit/application.md#repeat) pentru `cancel()`. Fiecare
tic rulează într-un lot, ca un eveniment, așa că după el efectele sunt executate și se desenează un cadru.

Porniți temporizatorul unui widget în `mounted()` și anulați-l în `unmounting()`:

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

## Nimic din ce poate aștepta după un disc nu rulează pe buclă

Un disc lent sau o montare de rețea moartă nu trebuie să înghețe ecranul. Citirea, scrierea și listarea merg pe un
fir; bucla doar preia răspunsul. Excepția o constituie apelurile de sistem simple și ieftine pe o cale pe care
utilizatorul tocmai a numit-o.

Pentru o citire mică a unui widget, folosiți
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
apelează `func(*args)` pe un fir, apoi `done(outcome)` pe buclă, și trezește aplicația ca schimbarea să fie desenată.
Fără o aplicație care rulează, răspunde imediat.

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

Firul poate atinge doar valori simple, niciodată un atribut reactiv sau un widget: dați rezultatul lui `done`.

Pentru o operație lungă cu o casetă de progres, Navigator are
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Rulează `func` pe un fir
și deschide caseta doar dacă lucrul durează mai mult de o clipă; butonul *Anulare* al casetei oprește
[`Job`](../../reference/navigator/lib/system/job.md#job)-ul, pe care workerul îl verifică.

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

Într-un task pornit cu `spawn()`, `await asyncio.to_thread(func)` este forma simplă când nu se dorește nicio casetă.

## Când ceva eșuează

O excepție dintr-un handler, un efect, un temporizator, un task pornit cu `spawn()` sau din `render()` al unui widget
ajunge la [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Implicit aplicația se oprește,
iar [`run()`](../../reference/navkit/application.md#applicationrun) ridică eroarea după ce terminalul a fost readus la
starea inițială. Suprascrieți [`report_error()`](../../reference/navkit/application.md#applicationreport_error) ca să
o afișați și întoarceți `True` pentru a continua, așa cum face Navigator cu caseta sa de eroare.
