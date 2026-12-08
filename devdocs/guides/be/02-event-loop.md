<!-- source: 211bd575d6ff -->
# Цыкл падзей

Усё працуе ў адным цыкле asyncio, якім валодае [`Application`](../../reference/navkit/application.md#application).
Апрацоўшчыкі, эфекты, таймеры і маляванне выконваюцца ў ім па чарзе; толькі праца з дыскам і сеткай ідзе ў патокі.

## Запуск і спыненне

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) блакуе, пакуль не будзе выкліканы
[`exit(result)`](../../reference/navkit/application.md#applicationexit), і вяртае `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) -- тое ж самае ў выглядзе каруціны, для
таго, хто выклікае з ужо наяўным цыклам.

## Адзін абарот цыкла

Кожны абарот забірае **ўсе падзеі, што стаяць у чарзе** (пакет), дыспетчарызуе іх адну за адной, выконвае
рэактыўныя эфекты, якія яны паставілі ў чаргу, а потым малюе **адзін** кадр. Кадр параўноўваецца з папярэднім, таму
выводзяцца толькі змененыя ячэйкі. Устаўка або перацягванне мышшу каштуюць адной перамалёўкі, а не адной на кожную
падзею.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Віджэт просіць перамалёўкі праз [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); прысваенне
аднаму з яго рэактыўных атрыбутаў робіць гэта за вас.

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

## Адпраўка падзей

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ставіць падзею ў чаргу так, быццам яе даслаў
тэрмінал. Яна далучаецца да бягучага пакета. З іншага патоку выкарыстоўвайце замест яго
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Апрацоўшчыкі -- гэта `async def`

Кожны метад `on_*` чакаецца праз await, таму ён мусіць быць `async def`; звычайны `def` адхіляецца пры стварэнні
класа.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Хукі жыццёвага цыкла, якія нельга чакаць там, дзе іх выклікаюць, не маюць імя з `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) і
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- звычайныя метады.

## Апрацоўшчык запускае працу, а не чакае яе

Цыкл малюе толькі пасля таго, як апрацоўшчык вярнуўся. Апрацоўшчык, які чакае чагосьці, што вырашыць наступнае
націсканне клавішы, -- адказу дыялогу, -- трымае цыкл: дыялог так і не намалюецца, а клавіша так і не прыйдзе.
Запускайце такую працу праз [`spawn()`](../../reference/navkit/widget.md#widgetspawn) і вяртайцеся.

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

`Dialog.execute()` выклікае выключэнне, калі яго чакаюць унутры апрацоўшчыка, замест таго каб завіснуць. Запушчаную
задачу трымае праграма, яна скасоўваецца, калі праграма спыняецца, а выключэнне з яе паведамляецца гэтак жа, як з
апрацоўшчыка.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) чакае `async`-функцыю
зваротнага выкліку кожныя *seconds* секунд,
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) -- адзін раз. Абодва вяртаюць [`Repeat`](../../reference/navkit/application.md#repeat), які можна `cancel()`. Кожны
такт выконваецца ўнутры пакета, як падзея, таму пасля яго эфекты выконваюцца і малюецца адзін кадр.

Запускайце таймер віджэта ў `mounted()` і скасоўвайце ў `unmounting()`:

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

## Нічога, што можа чакаць дыска, не выконваецца ў цыкле

Павольны дыск або мёртвая сеткавая кропка мантавання не павінны замарожваць экран. Чытанне, запіс і атрыманне спісу
файлаў ідуць у паток; цыкл толькі забірае адказ. Выключэнне -- адзінкавыя танныя сістэмныя выклікі для шляху, які
карыстальнік толькі што назваў.

Для невялікага чытання ў віджэце выкарыстоўвайце
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
выклікае `func(*args)` у патоку, потым `done(outcome)` у цыкле і будзіць праграму, каб змена была намалявана. Калі
праграма не працуе, ён адказвае адразу.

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

Паток можа чапаць толькі звычайныя значэнні, ніколі не рэактыўны атрыбут і не віджэт: перадайце вынік у `done`.

Для доўгай аперацыі з акном прагрэсу ў Navigator ёсць
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ён выконвае `func` у
патоку і адкрывае акно, толькі калі праца займае больш за імгненне; кнопка «Скасаваць» у акне спыняе
[`Job`](../../reference/navigator/lib/system/job.md#job), які правярае працоўны паток.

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

Унутры запушчанай задачы `await asyncio.to_thread(func)` -- простая форма, калі акно не патрэбна.

## Калі нешта зламалася

Выключэнне з апрацоўшчыка, эфекту, таймера, запушчанай задачы або `render()` віджэта трапляе ў
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Па змаўчанні праграма спыняецца, а
[`run()`](../../reference/navkit/application.md#applicationrun) выклікае гэтую памылку, калі тэрмінал адноўлены.
Перавызначце [`report_error()`](../../reference/navkit/application.md#applicationreport_error), каб паказаць яе, і
вярніце `True`, каб працягнуць, як робіць Navigator са сваім акном памылкі.
