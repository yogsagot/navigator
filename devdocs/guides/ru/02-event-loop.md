<!-- source: 211bd575d6ff -->
# Цикл событий

Всё выполняется в одном цикле asyncio, которым владеет
[`Application`](../../reference/navkit/application.md#application). Обработчики, эффекты, таймеры и отрисовка
выполняются в нём по очереди; в потоки уходит только работа с диском и сетью.

## Запуск и остановка

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) блокируется, пока не будет вызван
[`exit(result)`](../../reference/navkit/application.md#applicationexit), и возвращает `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) -- то же самое в виде сопрограммы, для
вызывающего кода, у которого цикл уже есть.

## Один оборот цикла

Каждый оборот забирает **все события в очереди** (пакет), обрабатывает их одно за другим, выполняет поставленные ими
в очередь реактивные эффекты и затем рисует **один** кадр. Кадр сравнивается с предыдущим, поэтому выводятся только
изменившиеся ячейки. Вставка или перетаскивание мышью обходятся в одну перерисовку, а не в одну на каждое событие.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виджет просит о перерисовке вызовом [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); присваивание
одного из его реактивных атрибутов делает это за вас.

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

## Отправка событий

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ставит событие в очередь, как если бы его
прислал терминал. Оно попадает в текущий пакет. Из другого потока вместо этого используйте
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Обработчики -- `async def`

Каждый метод `on_*` ожидается через await, поэтому он должен быть `async def`; обычный `def` отвергается уже при
создании класса.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

У хуков жизненного цикла, которые нельзя ожидать там, где они вызываются, нет имени на `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) и
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- обычные методы.

## Обработчик запускает работу, а не ждёт её

Цикл рисует только после того, как обработчик вернул управление. Обработчик, который ожидает то, что разрешится лишь
при следующем нажатии клавиши -- ответ диалога, -- держит цикл: диалог так и не нарисуется, а клавиша не придёт.
Запускайте такую работу через [`spawn()`](../../reference/navkit/widget.md#widgetspawn) и возвращайтесь.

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

`Dialog.execute()`, если его ожидают внутри обработчика, выбрасывает исключение вместо того, чтобы зависнуть.
Запущенную задачу хранит приложение, при его остановке она отменяется, а исключение из неё сообщается так же, как
исключение обработчика.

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

## Таймеры

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ожидает `async`-колбэк
каждые *seconds* секунд; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) -- один раз.
Оба возвращают [`Repeat`](../../reference/navkit/application.md#repeat), у которого есть `cancel()`. Каждый тик
выполняется внутри пакета, как событие, поэтому после него эффекты сбрасываются и рисуется один кадр.

Запускайте таймер виджета в `mounted()` и отменяйте его в `unmounting()`:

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

## Ничто, что может ждать диска, не выполняется в цикле

Медленный диск или мёртвое сетевое монтирование не должны замораживать экран. Чтение, запись и получение списков
уходят в поток; цикл только принимает ответ. Исключение -- одиночные дешёвые системные вызовы для пути, который
пользователь только что назвал.

Для небольшого чтения виджета используйте
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
вызывает `func(*args)` в потоке, затем `done(outcome)` в цикле и будит приложение, чтобы изменение было нарисовано.
Когда приложение не запущено, ответ приходит сразу.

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

Поток может касаться только обычных значений, но никогда реактивного атрибута или виджета: передайте результат в
`done`.

Для долгой операции с окном прогресса в Navigator есть
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Она выполняет `func` в
потоке и открывает окно, только если работа длится дольше мгновения; кнопка *Отмена* в окне останавливает
[`Job`](../../reference/navigator/lib/system/job.md#job), который проверяет рабочий поток.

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

Внутри запущенной задачи `await asyncio.to_thread(func)` -- простой вариант, когда окно не нужно.

## Когда что-то ломается

Исключение из обработчика, эффекта, таймера, запущенной задачи или из `render()` виджета попадает в
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). По умолчанию приложение
останавливается, а [`run()`](../../reference/navkit/application.md#applicationrun) выбрасывает ошибку, как только
терминал восстановлен. Переопределите [`report_error()`](../../reference/navkit/application.md#applicationreport_error),
чтобы показать её, и верните `True`, чтобы продолжить работу, как делает Navigator со своим окном ошибки.
