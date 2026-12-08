<!-- source: 211bd575d6ff -->
# Окуялар цикли

Баары [`Application`](../../reference/navkit/application.md#application) ээлик кылган бир asyncio циклинде иштейт. Иштеткичтер, эффекттер, таймерлер жана тартуу анда кезек менен иштейт; диск жана тармак менен иштөө гана агымдарга кетет.

## Баштоо жана токтотуу

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) [`exit(result)`](../../reference/navkit/application.md#applicationexit) чакырылганга чейин бөгөттөйт жана `result` кайтарат. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) - ошонун эле корутина түрү, цикли мурунтан бар чакыруучу үчүн.

## Циклдин бир айланышы

Ар бир айланыш **кезекте турган бардык окуяларды** (пакетти) алат, аларды бирин артынан бирин жөнөтөт, алар кезекке койгон реактивдүү эффекттерди иштетет, анан **бир** кадр тартат. Кадр акыркысы менен салыштырылат, ошондуктан өзгөргөн уячалар гана жазылат. Чаптоо же чычкан менен сүйрөө ар бир окуяга бирден эмес, бир кайра тартууга турат.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виджет кайра тартууну [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) менен сурайт; анын реактивдүү атрибуттарынын бирине маани ыйгаруу муну сиз үчүн жасайт.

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

## Окуяларды жөнөтүү

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) окуяны терминал жөнөткөндөй кезекке коёт. Ал учурдагы пакетке кошулат. Башка агымдан анын ордуна [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) колдонуңуз.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Иштеткичтер - `async def`

Ар бир `on_*` методу күтүлөт (await), ошондуктан ал `async def` болушу керек; жөнөкөй `def` класс түзүлүп жатканда четке кагылат.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Чакырылган жеринде күтүлө албаган жашоо циклинин хуктарынын `on_` аты жок: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) жана [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) - жөнөкөй методдор.

## Иштеткич ишти баштайт; аны күтпөйт

Цикл иштеткич кайткандан кийин гана тартат. Кийинки баскычты басуу чече турган нерсени - диалогдун жообун - күткөн иштеткич циклди кармап калат: диалог эч качан тартылбайт жана баскыч эч качан келбейт. Мындай ишти [`spawn()`](../../reference/navkit/widget.md#widgetspawn) менен баштап, кайтыңыз.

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

`Dialog.execute()` иштеткичтин ичинде күтүлсө, илинип калуунун ордуна өзгөчө кырдаал чыгарат. Баштатылган тапшырманы тиркеме сактайт, тиркеме токтогондо аны жокко чыгарат, ал эми андан чыккан өзгөчө кырдаал иштеткичтикиндей эле билдирилет.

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

## Таймерлер

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) `async` кайра чакыруу функциясын ар бир *seconds* секунд сайын күтөт; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) - бир жолу. Экөө тең `cancel()` үчүн [`Repeat`](../../reference/navkit/application.md#repeat) кайтарат. Ар бир тик окуя сыяктуу пакеттин ичинде иштейт, ошондуктан андан кийин эффекттер иштетилип, бир кадр тартылат.

Виджеттин таймерин `mounted()` ичинде баштап, `unmounting()` ичинде жокко чыгарыңыз:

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

## Дискти күтүшү мүмкүн болгон эч нерсе циклде иштебейт

Жай диск же өлүк тармак тому экранды тоңдурбашы керек. Окуу, жазуу жана тизмелөө агымга кетет; цикл жоопту гана алат. Колдонуучу жаңы эле атаган жолдогу бирден арзан системалык чакыруулар - өзгөчө учур.

Виджеттин кичинекей окуусу үчүн [`navml.background.Background`](../../reference/navml/background.md#background) колдонуңуз: `run(widget, func, *args, done=...)` `func(*args)` агымда чакырат, анан циклде `done(outcome)` чакырат жана өзгөрүү тартылышы үчүн тиркемени ойготот. Эч бир тиркеме иштебесе, ал дароо жооп берет.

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

Агым жөнөкөй маанилерге гана тийе алат, реактивдүү атрибутка же виджетке эч качан: натыйжаны `done` функциясына бериңиз.

Прогресс терезеси бар узак операция үчүн Navigator'до [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) бар. Ал `func` агымда иштетет жана иш бир азга караганда узагыраак созулса гана терезени ачат; терезенин *Токтотуу* баскычы [`Job`](../../reference/navigator/lib/system/job.md#job) тапшырмасын токтотот, аны иштеткен функция текшерип турат.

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

Баштатылган тапшырманын ичинде терезе керек болбосо, `await asyncio.to_thread(func)` - жөнөкөй түрү.

## Бир нерсе ишке ашпай калганда

Иштеткичтен, эффекттен, таймерден, баштатылган тапшырмадан же виджеттин `render()` методунан чыккан өзгөчө кырдаал [`Application.fail()`](../../reference/navkit/application.md#applicationfail) методуна барат. Демейки боюнча тиркеме токтойт жана терминал калыбына келтирилгенден кийин [`run()`](../../reference/navkit/application.md#applicationrun) катаны чыгарат. Аны көрсөтүү жана иштөөнү улантуу үчүн [`report_error()`](../../reference/navkit/application.md#applicationreport_error) методун кайра аныктап, `True` кайтарыңыз - Navigator өзүнүн ката терезеси менен ушундай кылат.
