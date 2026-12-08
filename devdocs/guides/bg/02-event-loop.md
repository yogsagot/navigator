<!-- source: 211bd575d6ff -->
# Цикълът на събитията

Всичко се изпълнява в един цикъл на asyncio, който притежава
[`Application`](../../reference/navkit/application.md#application). Обработчиците, ефектите, таймерите и
изрисуването се редуват в него; само работата с диска и мрежата отива в нишки.

## Стартиране и спиране

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) блокира, докато не бъде извикан
[`exit(result)`](../../reference/navkit/application.md#applicationexit), и връща `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) е същото, но като корутина, за код, който
вече има свой цикъл.

## Една обиколка на цикъла

При всяка обиколка се вземат **всички чакащи в опашката събития** (пакет), те се разпределят едно след друго,
изпълняват се реактивните ефекти, които са поставили в опашката, и след това се изрисува **един** кадър. Кадърът се
сравнява с предишния, така че се записват само променените клетки. Едно поставяне от буфера или влачене с мишката
струва едно прерисуване, а не по едно за всяко събитие.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Уиджетът иска прерисуване с [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); присвояването на
някой от реактивните му атрибути прави това вместо вас.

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

## Изпращане на събития

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) поставя събитие в опашката, все едно го е
изпратил терминалът. То се присъединява към текущия пакет. От друга нишка използвайте вместо него
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Обработчиците са `async def`

Всеки метод `on_*` се изчаква с await, затова трябва да бъде `async def`; обикновен `def` се отхвърля още при
създаването на класа.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Куките от жизнения цикъл, които не могат да бъдат изчакани там, където се извикват, нямат име с `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) и
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) са обикновени методи.

## Обработчикът стартира работа, но не я изчаква

Цикълът изрисува едва след като обработчикът върне управлението. Обработчик, който изчаква нещо, което би
разрешило едно по-късно натискане на клавиш -- например отговора на диалогов прозорец, -- задържа цикъла:
диалогът никога не се изрисува и клавишът никога не пристига. Стартирайте такава работа със
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) и върнете управлението.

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

`Dialog.execute()` хвърля изключение, ако бъде изчакан в обработчик, вместо да увисне. Стартираната задача се пази
от приложението, прекратява се, когато то спре, а изключение от нея се съобщава като изключение от обработчик.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) изчаква `async`
функция за обратно извикване на всеки *seconds* секунди;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) -- веднъж. И двете връщат
[`Repeat`](../../reference/navkit/application.md#repeat), който се спира с `cancel()`. Всяко тиктакване се изпълнява
в пакет като събитие, така че след него ефектите се изпълняват и се изрисува един кадър.

Стартирайте таймера на уиджета в `mounted()` и го спрете в `unmounting()`:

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

## Нищо, което може да чака диска, не се изпълнява в цикъла

Бавен диск или мрежово монтиране, което не отговаря, не бива да замразява екрана. Четенето, записът и изброяването
на папки отиват в нишка; цикълът само взема отговора. Изключение правят единичните евтини системни извиквания върху
път, който потребителят току-що е посочил.

За малко четене на уиджет използвайте
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
извиква `func(*args)` в нишка, после `done(outcome)` в цикъла и събужда приложението, за да бъде изрисувана
промяната. Ако не работи приложение, отговорът идва веднага.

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

Нишката може да пипа само обикновени стойности, никога реактивен атрибут или уиджет: предайте резултата на `done`.

За дълга операция с прозорец за напредъка Navigator има
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Тя изпълнява `func` в
нишка и отваря прозореца само ако работата продължи повече от миг; бутонът *Отказ* в прозореца спира
[`Job`](../../reference/navigator/lib/system/job.md#job), което работната нишка проверява.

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

В стартирана задача `await asyncio.to_thread(func)` е простата форма, когато не е нужен прозорец.

## Когато нещо се провали

Изключение от обработчик, ефект, таймер, стартирана задача или от `render()` на уиджет отива в
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). По подразбиране приложението спира и
[`run()`](../../reference/navkit/application.md#applicationrun) хвърля грешката, след като терминалът бъде
възстановен. Предефинирайте [`report_error()`](../../reference/navkit/application.md#applicationreport_error), за да
я покажете, и върнете `True`, за да продължите, както прави Navigator със своя прозорец за грешки.
