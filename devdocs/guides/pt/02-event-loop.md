<!-- source: 211bd575d6ff -->
# O loop de eventos

Tudo roda em um único loop asyncio, que pertence à [`Application`](../../reference/navkit/application.md#application).
Tratadores, efeitos, timers e o desenho se revezam nele; só o trabalho de disco e de rede vai para threads.

## Iniciar e parar

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bloqueia até que
[`exit(result)`](../../reference/navkit/application.md#applicationexit) seja chamado e retorna `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) é o mesmo na forma de corrotina, para quem
chama e já tem um loop.

## Uma volta do loop

Cada volta pega **todos os eventos que estão na fila** (um lote), despacha-os um após o outro, executa os efeitos
reativos que eles enfileiraram e então desenha **um** quadro. O quadro é comparado com o anterior, de modo que só as
células alteradas são escritas. Uma colagem ou um arrasto do mouse custa um redesenho, não um por evento.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Um widget pede um redesenho com [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); atribuir um dos
seus atributos reativos faz isso por você.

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

## Enviando eventos

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) enfileira um evento como se o terminal o tivesse
enviado. Ele entra no lote atual. De outra thread, use
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) em vez disso.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Os tratadores são `async def`

Todo método `on_*` é aguardado com await, por isso precisa ser `async def`; um `def` comum é recusado quando a classe
é criada.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Os hooks do ciclo de vida que não podem ser aguardados onde são chamados não têm nome `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) e
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) são métodos comuns.

## Um tratador inicia o trabalho; ele não espera por ele

O loop só desenha depois que o tratador retorna. Um tratador que aguarda algo que só um pressionamento de tecla
posterior resolveria -- a resposta de um diálogo -- prende o loop: o diálogo nunca é desenhado e a tecla nunca chega.
Inicie esse trabalho com [`spawn()`](../../reference/navkit/widget.md#widgetspawn) e retorne.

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

`Dialog.execute()` lança uma exceção se for aguardado dentro de um tratador, em vez de travar. Uma tarefa iniciada
com spawn fica guardada pela aplicação, é cancelada quando ela para, e uma exceção vinda dela é relatada como a de um
tratador.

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

## Timers

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) aguarda um callback
`async` a cada *seconds* segundos; [`call_later()`](../../reference/navkit/application.md#applicationcall_later), uma
vez só. Ambos retornam um [`Repeat`](../../reference/navkit/application.md#repeat) para `cancel()`. Cada tique roda
dentro de um lote como um evento, de modo que os efeitos são executados e um quadro é desenhado depois dele.

Inicie o timer de um widget em `mounted()` e cancele-o em `unmounting()`:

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

## Nada que possa esperar por um disco roda no loop

Um disco lento ou uma montagem de rede morta não pode congelar a tela. Leitura, escrita e listagem vão para uma
thread; o loop só recebe a resposta. Chamadas de sistema isoladas e baratas sobre um caminho que o usuário acabou de
indicar são a exceção.

Para uma leitura pequena de um widget, use
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
chama `func(*args)` em uma thread, depois `done(outcome)` no loop, e acorda a aplicação para que a mudança seja
desenhada. Sem nenhuma aplicação rodando, ele responde na hora.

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

A thread pode mexer apenas em valores simples, nunca em um atributo reativo ou em um widget: entregue o resultado a
`done`.

Para uma operação longa com uma caixa de progresso, o Navigator tem
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ele executa `func` em uma
thread e só abre a caixa se o trabalho levar mais do que um instante; o botão *Cancelar* da caixa interrompe o
[`Job`](../../reference/navigator/lib/system/job.md#job), que o worker verifica.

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

Dentro de uma tarefa iniciada com spawn, `await asyncio.to_thread(func)` é a forma simples quando não se quer caixa.

## Quando algo falha

Uma exceção de um tratador, de um efeito, de um timer, de uma tarefa iniciada com spawn ou do `render()` de um widget
vai para [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Por padrão, a aplicação para e
[`run()`](../../reference/navkit/application.md#applicationrun) lança o erro assim que o terminal é restaurado.
Sobrescreva [`report_error()`](../../reference/navkit/application.md#applicationreport_error) para mostrá-lo e retorne
`True` para continuar, como o Navigator faz com sua caixa de erro.
