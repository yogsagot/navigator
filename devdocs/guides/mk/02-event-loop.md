<!-- source: 211bd575d6ff -->
# Циклусот на настани

Сè се извршува на еден циклус на asyncio, кој го поседува
[`Application`](../../reference/navkit/application.md#application). Ракувачите, ефектите, тајмерите и
исцртувањето се сменуваат на него; само работата со дискот и мрежата оди во нишки.

## Стартување и запирање

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) блокира додека не се повика
[`exit(result)`](../../reference/navkit/application.md#applicationexit) и враќа `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) е истото како корутина, за повикувач
што веќе има свој циклус.

## Едно вртење на циклусот

Секое вртење ги зема **сите настани што чекаат во редицата** (пакет), ги испраќа еден по друг, ги извршува
реактивните ефекти што тие ги ставиле во редица, а потоа исцртува **еден** кадар. Кадарот се споредува со
претходниот, па се запишуваат само променетите ќелии. Едно залепување или влечење со глувчето чини едно повторно
исцртување, а не по едно за секој настан.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виџетот бара повторно исцртување со [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); доделувањето
вредност на некој негов реактивен атрибут го прави тоа наместо вас.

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

## Испраќање настани

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) става настан во редицата како да го испратил
терминалот. Тој се приклучува на тековниот пакет. Од друга нишка користете
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Ракувачите се `async def`

Секој метод `on_*` се чека (await), па мора да биде `async def`; обичен `def` се одбива уште при создавањето на
класата.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Куките од животниот циклус што не можат да се чекаат таму каде што се повикуваат немаат име со `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) и
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) се обични методи.

## Ракувачот започнува работа; не ја чека

Циклусот исцртува дури откако ракувачот ќе заврши. Ракувач што чека нешто што би го разрешил подоцнежен притисок
на тастер -- одговорот на дијалог -- го држи циклусот: дијалогот никогаш не се исцртува, а тастерот никогаш не
пристигнува. Таква работа започнете ја со [`spawn()`](../../reference/navkit/widget.md#widgetspawn) и вратете се.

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

`Dialog.execute()` фрла исклучок ако се чека во ракувач, наместо да заглави. Апликацијата ја чува започнатата
задача, ја откажува кога запира, а исклучокот од неа се пријавува како исклучок од ракувач.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ја чека `async`
повратната функција (callback) на секои *seconds* секунди; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
еднаш. Двете враќаат [`Repeat`](../../reference/navkit/application.md#repeat) за `cancel()`. Секој откуцај се
извршува во пакет како настан, па ефектите се извршуваат и по него се исцртува еден кадар.

Тајмерот на виџетот стартувајте го во `mounted()` и откажете го во `unmounting()`:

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

## Ништо што може да чека на диск не се извршува на циклусот

Бавен диск или мрежно монтирање што не одговара не смеат да го замрзнат екранот. Читањето, запишувањето и
листањето одат во нишка; циклусот го зема само одговорот. Исклучок се единечни евтини системски повици врз
патека што корисникот штотуку ја навел.

За мало читање на виџет користете [`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` го повикува `func(*args)` во нишка, потоа `done(outcome)` на циклусот, и ја
буди апликацијата за промената да се исцрта. Кога не работи ниедна апликација, одговара веднаш.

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

Нишката смее да допира само обични вредности, никогаш реактивен атрибут или виџет: предајте го резултатот на
`done`.

За долга операција со дијалог за напредок Navigator има
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Го извршува `func` во
нишка и го отвора дијалогот само ако работата трае подолго од миг; копчето *Откажи* во дијалогот го запира
[`Job`](../../reference/navigator/lib/system/job.md#job), кој работната нишка го проверува.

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

Во започната задача, `await asyncio.to_thread(func)` е едноставниот облик кога не е потребен дијалог.

## Кога нешто ќе пропадне

Исклучок од ракувач, ефект, тајмер, започната задача или од `render()` на виџет оди до
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Стандардно апликацијата запира, а
[`run()`](../../reference/navkit/application.md#applicationrun) ја фрла грешката откако терминалот ќе се врати во
претходната состојба. Препокријте го [`report_error()`](../../reference/navkit/application.md#applicationreport_error)
за да ја прикажете и вратете `True` за да продолжите, како што прави Navigator со својот дијалог за грешки.
