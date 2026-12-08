<!-- source: 211bd575d6ff -->
# O bucle de eventos

Todo se executa nun só bucle asyncio, propiedade de [`Application`](../../reference/navkit/application.md#application).
Os manexadores, os efectos, os temporizadores e o pintado alternan nel; só o traballo con disco e rede vai a fíos.

## Iniciar e deter

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bloquea ata que se chama a
[`exit(result)`](../../reference/navkit/application.md#applicationexit) e devolve `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) é o mesmo como corrutina, para quen xa
ten un bucle.

## Unha volta do bucle

Cada volta colle **todos os eventos que están na cola** (un lote), despáchaos un tras outro, executa os efectos
reactivos que estes puxeron na cola e despois pinta **un** fotograma. O fotograma compárase co anterior, así que só
se escriben as celas que cambiaron. Un pegado ou un arrastre co rato custan un repintado, non un por evento.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Un widget pide un repintado con [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); asignar un dos
seus atributos reactivos faino por vostede.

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

## Enviar eventos

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) pon un evento na cola coma se o enviase o
terminal. Únese ao lote actual. Desde outro fío use no seu lugar
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Os manexadores son `async def`

Todo método `on_*` é agardado (await), así que debe ser `async def`; un `def` simple rexéitase cando se crea a
clase.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Os hooks (ganchos) do ciclo de vida que non se poden agardar alí onde se chaman non teñen nome `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) e
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) son métodos simples.

## Un manexador inicia o traballo; non o agarda

O bucle só pinta despois de que o manexador remate. Un manexador que agarda algo que resolvería unha pulsación de
tecla posterior -- a resposta dunha caixa de diálogo -- retén o bucle: a caixa de diálogo nunca se pinta e a tecla
nunca chega. Inicie ese traballo con [`spawn()`](../../reference/navkit/widget.md#widgetspawn) e remate.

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

`Dialog.execute()` lanza unha excepción se se agarda dentro dun manexador, en vez de quedar colgado. A aplicación
garda a tarefa lanzada, cancélaa cando se detén, e unha excepción saída dela infórmase igual ca a dun manexador.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) agarda un callback
`async` cada *seconds* segundos; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) unha
soa vez. Ambos devolven un [`Repeat`](../../reference/navkit/application.md#repeat) ao que chamar `cancel()`. Cada
tic execútase dentro dun lote coma un evento, así que despois del vacíase a cola de efectos e píntase un fotograma.

Inicie o temporizador dun widget en `mounted()` e cancéleo en `unmounting()`:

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

## Nada que poida agardar por un disco se executa no bucle

Un disco lento ou un punto de montaxe de rede morto non deben conxelar a pantalla. A lectura, a escritura e o
listado van a un fío; o bucle só recolle a resposta. A excepción son as chamadas ao sistema únicas e baratas sobre un
camiño que o usuario acaba de indicar.

Para unha lectura pequena dun widget, use [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` chama a `func(*args)` nun fío, despois a `done(outcome)` no bucle, e esperta a
aplicación para que se pinte o cambio. Sen ningunha aplicación en marcha responde de inmediato.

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

O fío só pode tocar valores simples, nunca un atributo reactivo nin un widget: pase o resultado a `done`.

Para unha operación longa cunha caixa de progreso, Navigator ten
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Executa `func` nun fío
e só abre a caixa se o traballo tarda máis dun momento; o botón Cancelar da caixa detén o
[`Job`](../../reference/navigator/lib/system/job.md#job), que o traballador comproba.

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

Dentro dunha tarefa lanzada, `await asyncio.to_thread(func)` é a forma simple cando non se quere ningunha caixa.

## Cando algo falla

Unha excepción dun manexador, dun efecto, dun temporizador, dunha tarefa lanzada ou do `render()` dun widget vai a
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). De forma predeterminada a aplicación
detense e [`run()`](../../reference/navkit/application.md#applicationrun) lanza o erro unha vez restaurado o
terminal. Sobrescriba [`report_error()`](../../reference/navkit/application.md#applicationreport_error) para
mostralo e devolva `True` para continuar, como fai Navigator coa súa caixa de erro.
