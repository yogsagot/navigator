<!-- source: 211bd575d6ff -->
# Цикл подій

Усе працює в одному циклі asyncio, яким володіє [`Application`](../../reference/navkit/application.md#application).
Обробники, ефекти, таймери й малювання виконуються в ньому по черзі; лише робота з диском і мережею йде в потоки.

## Запуск і зупинка

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) блокує виконання, доки не буде викликано
[`exit(result)`](../../reference/navkit/application.md#applicationexit), і повертає `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) -- те саме у вигляді співпрограми, для
коду, у якого цикл уже є.

## Один оберт циклу

Кожен оберт забирає **всі події, що стоять у черзі** (пакет), обробляє їх одну за одною, виконує реактивні ефекти,
які вони поставили в чергу, і потім малює **один** кадр. Кадр порівнюється з попереднім, тож виводяться лише змінені
клітинки. Вставлення чи перетягування мишею коштує одного перемальовування, а не по одному на кожну подію.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Віджет просить перемалювати себе викликом [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate);
присвоєння одного з його реактивних атрибутів робить це за вас.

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

## Надсилання подій

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ставить подію в чергу так, ніби її надіслав
термінал. Вона потрапляє до поточного пакета. З іншого потоку натомість використовуйте
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Обробники -- це `async def`

Кожен метод `on_*` очікується через await, тому має бути `async def`; звичайний `def` відхиляється ще під час
створення класу.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Хуки життєвого циклу, які не можна очікувати там, де їх викликають, не мають імені з `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) і
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- звичайні методи.

## Обробник запускає роботу, а не чекає на неї

Цикл малює лише після того, як обробник поверне керування. Обробник, що чекає на щось, що мало б вирішити пізніше
натискання клавіші, -- на відповідь діалогу, -- тримає цикл: діалог так і не буде намальовано, а клавіша так і не
надійде. Запустіть таку роботу через [`spawn()`](../../reference/navkit/widget.md#widgetspawn) і поверніться.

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

`Dialog.execute()` викидає виняток, якщо його очікують усередині обробника, замість того щоб зависнути. Запущене
завдання зберігає застосунок, воно скасовується, коли застосунок зупиняється, а виняток із нього повідомляється так
само, як виняток обробника.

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

## Таймери

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) очікує асинхронну
функцію зворотного виклику (`async`) кожні *seconds* секунд;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) -- один раз. Обидва повертають
[`Repeat`](../../reference/navkit/application.md#repeat), який можна скасувати через `cancel()`. Кожен тик
виконується в пакеті, як подія, тож після нього виконуються ефекти й малюється один кадр.

Запускайте таймер віджета в `mounted()` і скасовуйте в `unmounting()`:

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

## Ніщо, що може чекати на диск, не виконується в циклі

Повільний диск чи мертве мережеве монтування не повинні заморожувати екран. Читання, запис і отримання списку файлів
ідуть у потік; цикл лише приймає відповідь. Виняток -- поодинокі дешеві системні виклики на шляху, який користувач
щойно назвав.

Для невеликого читання віджета використовуйте
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
викликає `func(*args)` у потоці, потім `done(outcome)` у циклі й будить застосунок, щоб зміну було намальовано. Коли
жоден застосунок не працює, відповідь надходить одразу.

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

Потік може торкатися лише звичайних значень, ніколи реактивного атрибута чи віджета: передайте результат у `done`.

Для довгої операції з вікном поступу в Navigator є
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Вона виконує `func` у
потоці й відкриває вікно, лише якщо робота триває довше за мить; кнопка «Скасувати» у вікні зупиняє
[`Job`](../../reference/navigator/lib/system/job.md#job), який перевіряє робочий потік.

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

Усередині запущеного завдання простіша форма, коли вікно не потрібне, -- `await asyncio.to_thread(func)`.

## Коли щось ламається

Виняток з обробника, ефекту, таймера, запущеного завдання чи `render()` віджета потрапляє до
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Типово застосунок зупиняється, а
[`run()`](../../reference/navkit/application.md#applicationrun) викидає помилку, щойно термінал повернуто в
попередній стан. Перевизначте [`report_error()`](../../reference/navkit/application.md#applicationreport_error), щоб
показати помилку, і поверніть `True`, щоб продовжити роботу, як це робить Navigator зі своїм вікном помилки.
