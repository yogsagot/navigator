<!-- source: 211bd575d6ff -->
# El bucle d'esdeveniments

Tot s'executa en un sol bucle asyncio, propietat d'[`Application`](../../reference/navkit/application.md#application).
Els gestors, els efectes, els temporitzadors i el pintat s'hi tornen; només la feina de disc i de xarxa va a fils.

## Arrencar i aturar

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) es bloca fins que es crida
[`exit(result)`](../../reference/navkit/application.md#applicationexit), i retorna `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) és el mateix en forma de corutina, per a
qui la crida i ja té un bucle.

## Una volta del bucle

Cada volta agafa **tots els esdeveniments que hi ha a la cua** (un lot), els despatxa l'un rere l'altre, executa els
efectes reactius que han posat a la cua i després pinta **un sol** fotograma. El fotograma es compara amb l'anterior,
de manera que només s'escriuen les cel·les que han canviat. Un enganxament o un arrossegament amb el ratolí costa un
sol repintat, no un per esdeveniment.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Un giny demana un repintat amb [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); assignar un dels
seus atributs reactius ho fa per vós.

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

## Enviar esdeveniments

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) posa un esdeveniment a la cua com si l'hagués
enviat el terminal. S'afegeix al lot actual. Des d'un altre fil, feu servir
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Els gestors són `async def`

Cada mètode `on_*` s'espera amb `await`, de manera que ha de ser `async def`; un `def` normal es rebutja en crear la
classe.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Els ganxos del cicle de vida que no es poden esperar allà on es criden no tenen nom `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) i
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) són mètodes normals.

## Un gestor engega la feina; no l'espera

El bucle només pinta quan el gestor ha retornat. Un gestor que espera una cosa que resoldria una pulsació de tecla
posterior (la resposta d'un diàleg) reté el bucle: el diàleg no es pinta mai i la tecla no arriba mai. Engegueu
aquesta feina amb [`spawn()`](../../reference/navkit/widget.md#widgetspawn) i retorneu.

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

`Dialog.execute()` llança una excepció si s'espera dins d'un gestor, en lloc de penjar-se. L'aplicació conserva la
tasca engegada, la cancel·la quan s'atura, i una excepció que en surti s'informa igual que la d'un gestor.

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

## Temporitzadors

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) espera una funció de
retorn (callback) `async` cada *seconds* segons; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
ho fa una sola vegada. Totes dues retornen un [`Repeat`](../../reference/navkit/application.md#repeat) per fer-ne
`cancel()`. Cada tic s'executa dins d'un lot com un esdeveniment, de manera que després s'executen els efectes i es
pinta un fotograma.

Engegueu el temporitzador d'un giny a `mounted()` i cancel·leu-lo a `unmounting()`:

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

## Res que pugui esperar un disc s'executa al bucle

Un disc lent o un muntatge de xarxa mort no han de congelar la pantalla. La lectura, l'escriptura i el llistat van a
un fil; el bucle només en recull la resposta. L'excepció són les crides al sistema senzilles i barates sobre un camí
que l'usuari acaba d'indicar.

Per a una lectura petita d'un giny, feu servir
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
crida `func(*args)` en un fil, després `done(outcome)` al bucle, i desperta l'aplicació perquè el canvi es pinti.
Si no hi ha cap aplicació en marxa, respon immediatament.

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

El fil només pot tocar valors simples, mai un atribut reactiu ni un giny: passeu el resultat a `done`.

Per a una operació llarga amb un quadre de progrés, Navigator té
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Executa `func` en un
fil i només obre el quadre si la feina triga més d'un moment; el botó *Cancel·la* del quadre atura el
[`Job`](../../reference/navigator/lib/system/job.md#job), que el treballador va comprovant.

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

Dins d'una tasca engegada, `await asyncio.to_thread(func)` és la forma senzilla quan no es vol cap quadre.

## Quan alguna cosa falla

Una excepció d'un gestor, un efecte, un temporitzador, una tasca engegada o el `render()` d'un giny va a
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Per defecte l'aplicació s'atura i
[`run()`](../../reference/navkit/application.md#applicationrun) torna a llançar l'error un cop el terminal s'ha
restaurat. Sobreescriviu [`report_error()`](../../reference/navkit/application.md#applicationreport_error) per
mostrar-lo i retorneu `True` per continuar, com fa Navigator amb el seu quadre d'error.
