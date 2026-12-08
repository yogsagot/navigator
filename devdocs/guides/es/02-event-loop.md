<!-- source: 211bd575d6ff -->
# El bucle de eventos

Todo se ejecuta en un único bucle de asyncio, propiedad de
[`Application`](../../reference/navkit/application.md#application). Los manejadores, los efectos, los temporizadores
y el pintado se turnan en él; solo el trabajo de disco y de red va a hilos.

## Arranque y parada

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) se bloquea hasta que se llama a
[`exit(result)`](../../reference/navkit/application.md#applicationexit) y devuelve `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) hace lo mismo como corrutina, para quien
ya tiene un bucle.

## Una vuelta del bucle

Cada vuelta toma **todos los eventos en cola** (un lote), los despacha uno tras otro, ejecuta los efectos reactivos
que estos pusieron en cola y luego pinta **un** fotograma. El fotograma se compara con el anterior, así que solo se
escriben las celdas que cambiaron. Un pegado o un arrastre del ratón cuestan un repintado, no uno por evento.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Un widget pide un repintado con [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); asignar uno de
sus atributos reactivos lo hace por usted.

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

## Publicar eventos

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) pone un evento en cola como si lo hubiera
enviado el terminal. Se suma al lote actual. Desde otro hilo, use en su lugar
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Los manejadores son `async def`

Todo método `on_*` se espera con await, así que debe ser `async def`; un `def` normal se rechaza al crear la clase.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Los hooks del ciclo de vida que no pueden esperarse donde se llaman no tienen nombre `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) y
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) son métodos normales.

## Un manejador inicia el trabajo; no lo espera

El bucle solo pinta cuando el manejador ha retornado. Un manejador que espera algo que resolvería una pulsación de
tecla posterior (la respuesta de un cuadro de diálogo) retiene el bucle: el diálogo nunca se pinta y la tecla nunca
llega. Inicie ese trabajo con [`spawn()`](../../reference/navkit/widget.md#widgetspawn) y retorne.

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

`Dialog.execute()` lanza una excepción si se espera dentro de un manejador, en lugar de quedarse colgado. La
aplicación conserva la tarea lanzada, la cancela cuando se detiene, y una excepción de la tarea se notifica igual
que la de un manejador.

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

## Temporizadores

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) espera un callback
`async` cada *seconds* segundos; [`call_later()`](../../reference/navkit/application.md#applicationcall_later), una
sola vez. Ambos devuelven un [`Repeat`](../../reference/navkit/application.md#repeat) al que llamar con `cancel()`.
Cada tic se ejecuta dentro de un lote, como un evento, así que después se vacían los efectos y se pinta un
fotograma.

Inicie el temporizador de un widget en `mounted()` y cancélelo en `unmounting()`:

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

## Nada que pueda esperar a un disco se ejecuta en el bucle

Un disco lento o un montaje de red caído no deben congelar la pantalla. Leer, escribir y listar van a un hilo; el
bucle solo recoge la respuesta. Las llamadas al sistema sueltas y baratas sobre una ruta que el usuario acaba de
indicar son la excepción.

Para una lectura pequeña de un widget, use [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` llama a `func(*args)` en un hilo, luego a `done(outcome)` en el bucle, y
despierta la aplicación para que el cambio se pinte. Si no hay ninguna aplicación en marcha, responde en el acto.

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

El hilo solo puede tocar valores simples, nunca un atributo reactivo ni un widget: pase el resultado a `done`.

Para una operación larga con un cuadro de progreso, Navigator tiene
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ejecuta `func` en un
hilo y abre el cuadro solo si el trabajo dura más de un momento; el botón *Cancelar* del cuadro detiene el
[`Job`](../../reference/navigator/lib/system/job.md#job), que el hilo de trabajo comprueba.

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

Dentro de una tarea lanzada, `await asyncio.to_thread(func)` es la forma sencilla cuando no hace falta un cuadro.

## Cuando algo falla

Una excepción de un manejador, un efecto, un temporizador, una tarea lanzada o el `render()` de un widget va a
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Por defecto, la aplicación se detiene y
[`run()`](../../reference/navkit/application.md#applicationrun) relanza el error una vez restaurado el terminal.
Sobrescriba [`report_error()`](../../reference/navkit/application.md#applicationreport_error) para mostrarlo y
devuelva `True` para continuar, como hace Navigator con su cuadro de error.
