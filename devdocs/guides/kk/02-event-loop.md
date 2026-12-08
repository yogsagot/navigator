<!-- source: 211bd575d6ff -->
# Оқиғалар циклі

Бәрі [`Application`](../../reference/navkit/application.md#application) иеленетін бір asyncio циклінде орындалады.
Өңдеуіштер, эффектілер, таймерлер және сызу онда кезекпен жұмыс істейді; ағындарға тек диск пен желі жұмысы
жіберіледі.

## Іске қосу және тоқтату

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun)
[`exit(result)`](../../reference/navkit/application.md#applicationexit) шақырылғанша бұғатталып тұрады да, `result`
мәнін қайтарады. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) -- циклі бар шақырушыға
арналған корутина түріндегі дәл сондай әдіс.

## Циклдің бір айналымы

Әр айналым **кезекте тұрған барлық оқиғаны** (топтаманы) алады, оларды бірінен соң бірін таратады, олар кезекке
қойған реактивті эффектілерді орындайды, содан кейін **бір** кадр сызады. Кадр алдыңғысымен салыстырылады, сондықтан
тек өзгерген ұяшықтар жазылады. Қою немесе тінтуірмен сүйреу әр оқиғаға бір емес, барлығы бір қайта сызуға түседі.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виджет қайта сызуды [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) арқылы сұрайды; оның
реактивті атрибуттарының біріне мән беру мұны сіз үшін жасайды.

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

## Оқиғаларды жіберу

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) оқиғаны терминал жібергендей кезекке қояды. Ол
ағымдағы топтамаға қосылады. Басқа ағыннан оның орнына
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) пайдаланыңыз.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Өңдеуіштер `async def` болады

Әр `on_*` әдісі await арқылы күтіледі, сондықтан ол `async def` болуы тиіс; кәдімгі `def` класс жасалған кезде-ақ
қабылданбайды.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Шақырылатын жерінде күтуге болмайтын өмірлік цикл хуктарының `on_` атауы жоқ:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) және
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- кәдімгі әдістер.

## Өңдеуіш жұмысты бастайды, бірақ оны күтпейді

Цикл тек өңдеуіш қайтқаннан кейін ғана сызады. Кейінгі перне басу шешетін нәрсені -- диалог терезесінің жауабын --
күтетін өңдеуіш циклді ұстап қалады: диалог терезесі ешқашан сызылмайды, ал перне ешқашан келмейді. Мұндай жұмысты
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) арқылы бастап, қайтыңыз.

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

`Dialog.execute()` өңдеуіштің ішінде күтілсе, қатып қалудың орнына ерекше жағдай лақтырады. Іске қосылған
тапсырманы қолданба сақтайды, ол тоқтағанда тапсырманы болдырмайды, ал одан шыққан ерекше жағдай өңдеуіштікі сияқты
хабарланады.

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

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) `async` кері шақыру
функциясын әр *seconds* секунд сайын күтеді,
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) бір рет күтеді. Екеуі де `cancel()` үшін [`Repeat`](../../reference/navkit/application.md#repeat) қайтарады. Әр тик
оқиға сияқты топтаманың ішінде орындалады, сондықтан одан кейін эффектілер орындалып, бір кадр сызылады.

Виджеттің таймерін `mounted()` ішінде бастап, `unmounting()` ішінде тоқтатыңыз:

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

## Дискіні күтуі мүмкін ешнәрсе циклде орындалмайды

Баяу диск немесе жауап бермейтін желілік тіркеме экранды қатырмауы тиіс. Оқу, жазу және тізімдеу ағынға жіберіледі;
цикл тек жауапты алады. Пайдаланушы жаңа ғана атаған жолдағы жалғыз арзан жүйелік шақырулар -- ерекшелік.

Виджеттің шағын оқуы үшін [`navml.background.Background`](../../reference/navml/background.md#background)
пайдаланыңыз: `run(widget, func, *args, done=...)` `func(*args)` функциясын ағында шақырады, содан кейін циклде
`done(outcome)` шақырады және өзгеріс сызылуы үшін қолданбаны оятады. Қолданба жұмыс істемесе, ол бірден жауап
береді.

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

Ағын тек кәдімгі мәндерді ұстай алады, ешқашан реактивті атрибутты немесе виджетті емес: нәтижені `done`-ға
беріңіз.

Прогресс терезесі бар ұзақ операция үшін Navigator-да
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) бар. Ол `func`
функциясын ағында орындайды және жұмыс бір сәттен ұзаққа созылғанда ғана терезені ашады; терезенің *Болдырмау*
батырмасы жұмысшы ағын тексеріп тұратын [`Job`](../../reference/navigator/lib/system/job.md#job) нысанын
тоқтатады.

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

Іске қосылған тапсырманың ішінде терезе қажет болмаса, қарапайым түрі -- `await asyncio.to_thread(func)`.

## Бірдеңе сәтсіз аяқталғанда

Өңдеуіштен, эффектіден, таймерден, іске қосылған тапсырмадан немесе виджеттің `render()` әдісінен шыққан ерекше
жағдай [`Application.fail()`](../../reference/navkit/application.md#applicationfail) әдісіне барады. Әдепкі бойынша
қолданба тоқтайды, ал [`run()`](../../reference/navkit/application.md#applicationrun) терминал қалпына келтірілген
соң қатені лақтырады. Оны көрсетіп, жұмысты жалғастыру үшін `True` қайтаратындай етіп
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) әдісін қайта анықтаңыз, Navigator
өзінің қате терезесімен дәл осылай істейді.
