<!-- source: 211bd575d6ff -->
# Петља догађаја

Све се извршава на једној asyncio петљи, коју поседује [`Application`](../../reference/navkit/application.md#application). Руковаоци догађајима (handlers), ефекти, тајмери и исцртавање смењују се на њој; само рад са диском и мрежом иде у нити.

## Покретање и заустављање

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) блокира док се не позове [`exit(result)`](../../reference/navkit/application.md#applicationexit) и враћа `result`. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) је исто, али као корутина, за позиваоца који већ има петљу.

## Један круг петље

Сваки круг узима **сваки догађај који чека у реду** (групу, batch), прослеђује их један за другим, извршава реактивне ефекте које су они ставили у ред, а затим исцртава **један** кадар (frame). Кадар се пореди са претходним, па се исписују само промењене ћелије. Лепљење или превлачење мишем кошта једно поновно исцртавање, а не по једно за сваки догађај.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виџет тражи поновно исцртавање методом [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); додела неком од његових реактивних атрибута то чини уместо вас.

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

## Слање догађаја

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ставља догађај у ред као да га је послао терминал. Он се придружује текућој групи. Из друге нити користите [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Руковаоци су `async def`

Свака `on_*` метода се чека (await), па мора бити `async def`; обичан `def` се одбија већ при прављењу класе.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Куке животног циклуса које се не могу чекати тамо где се позивају немају име са `on_`: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) и [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) су обичне методе.

## Руковалац покреће посао; не чека га

Петља исцртава тек кад руковалац врати контролу. Руковалац који чека нешто што би разрешио каснији притисак тастера -- одговор дијалога -- држи петљу: дијалог се никада не исцрта и тастер никада не стигне. Такав посао покрените методом [`spawn()`](../../reference/navkit/widget.md#widgetspawn) и вратите се.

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

`Dialog.execute()` баца изузетак ако се чека унутар руковаоца, уместо да заглави. Покренути задатак чува апликација, отказује га кад се заустави, а изузетак из њега пријављује се као изузетак из руковаоца.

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

## Тајмери

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) чека `async` повратни позив (callback) сваких *seconds* секунди; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) једном. Обе враћају [`Repeat`](../../reference/navkit/application.md#repeat) за `cancel()`. Сваки откуцај извршава се унутар групе као догађај, па се после њега извршавају ефекти и исцртава један кадар.

Тајмер виџета покрените у `mounted()`, а откажите га у `unmounting()`:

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

## Ништа што може чекати на диск не извршава се на петљи

Спор диск или мртва мрежна тачка монтирања не смеју да замрзну екран. Читање, писање и листање иду у нит; петља само прима одговор. Изузетак су појединачни јефтини системски позиви над путањом коју је корисник управо навео.

За мало читање неког виџета користите [`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)` позива `func(*args)` у нити, затим `done(outcome)` на петљи, и буди апликацију да се промена исцрта. Кад ниједна апликација не ради, одговара одмах.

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

Нит сме да дира само обичне вредности, никада реактивни атрибут или виџет: резултат предајте функцији `done`.

За дугу операцију са дијалогом напретка Navigator има [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Она извршава `func` у нити и отвара дијалог само ако посао траје дуже од трена; дугме „Откажи“ у дијалогу зауставља [`Job`](../../reference/navigator/lib/system/job.md#job), што радник (worker) проверава.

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

Унутар покренутог задатка, `await asyncio.to_thread(func)` је једноставан облик кад дијалог није потребан.

## Кад нешто не успе

Изузетак из руковаоца, ефекта, тајмера, покренутог задатка или методе `render()` неког виџета иде у [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Подразумевано се апликација зауставља, а [`run()`](../../reference/navkit/application.md#applicationrun) поново баца грешку кад се терминал обнови. Преклопите [`report_error()`](../../reference/navkit/application.md#applicationreport_error) да је прикажете и вратите `True` да се настави, као што Navigator чини својим дијалогом грешке.
