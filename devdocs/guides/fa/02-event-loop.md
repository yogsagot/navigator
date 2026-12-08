<!-- source: 211bd575d6ff -->
# حلقهٔ رویداد

همه چیز روی یک حلقهٔ asyncio اجرا می‌شود که صاحبش [`Application`](../../reference/navkit/application.md#application) است. گرداننده‌ها، اثرها، زمان‌سنج‌ها و رسم همه به نوبت روی آن اجرا می‌شوند؛ تنها کار با دیسک و شبکه به رشته‌ها (thread) سپرده می‌شود.

## آغاز و پایان

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) تا فراخوانی [`exit(result)`](../../reference/navkit/application.md#applicationexit) منتظر می‌ماند و `result` را برمی‌گرداند. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) همان کار را به شکل یک coroutine انجام می‌دهد، برای فراخواننده‌ای که از پیش حلقه‌ای دارد.

## یک دور حلقه

هر دور **همهٔ رویدادهای در صف** (یک دسته) را برمی‌دارد، آن‌ها را یکی پس از دیگری توزیع می‌کند، اثرهای واکنشی‌ای را که در صف گذاشته‌اند اجرا می‌کند و سپس **یک** فریم رسم می‌کند. فریم با فریم پیشین مقایسه می‌شود، پس تنها خانه‌های تغییرکرده نوشته می‌شوند. یک چسباندن یا کشیدن ماوس به اندازهٔ یک بازرسم هزینه دارد، نه یکی برای هر رویداد.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

ویجت با [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) بازرسم می‌خواهد؛ مقدار دادن به یکی از صفت‌های واکنشی آن این کار را برایتان می‌کند.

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

## فرستادن رویدادها

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) رویدادی را در صف می‌گذارد، گویی پایانه آن را فرستاده است. این رویداد به دستهٔ جاری می‌پیوندد. از رشته‌ای دیگر به جای آن [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) را به کار ببرید.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## گرداننده‌ها `async def` هستند

هر متد `on_*` با await فراخوانده می‌شود، پس باید `async def` باشد؛ یک `def` ساده هنگام ساخته شدن کلاس پذیرفته نمی‌شود.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

هوک‌های چرخهٔ عمر که در جای فراخوانی‌شان نمی‌توان await کرد، نام `on_` ندارند: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) و [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) متدهای ساده‌اند.

## گرداننده کار را آغاز می‌کند؛ منتظرش نمی‌ماند

حلقه تنها پس از بازگشت گرداننده رسم می‌کند. گرداننده‌ای که منتظر چیزی می‌ماند که فشردن کلیدی در آینده آن را پاسخ می‌دهد -- پاسخ یک کادر گفتگو -- حلقه را نگه می‌دارد: کادر گفتگو هرگز رسم نمی‌شود و آن کلید هرگز نمی‌رسد. چنین کاری را با [`spawn()`](../../reference/navkit/widget.md#widgetspawn) آغاز کنید و برگردید.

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

اگر `Dialog.execute()` درون یک گرداننده await شود، به جای گیر کردن، استثنا پرتاب می‌کند. برنامه وظیفهٔ spawnشده را نگه می‌دارد، هنگام توقف آن را لغو می‌کند، و استثنای آن مانند استثنای یک گرداننده گزارش می‌شود.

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

## زمان‌سنج‌ها

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) هر *seconds* ثانیه یک callback از نوع `async` را await می‌کند؛ [`call_later()`](../../reference/navkit/application.md#applicationcall_later) یک بار. هر دو یک [`Repeat`](../../reference/navkit/application.md#repeat) برمی‌گردانند که می‌توان آن را `cancel()` کرد. هر تیک مانند یک رویداد درون یک دسته اجرا می‌شود، پس پس از آن اثرها اجرا می‌شوند و یک فریم رسم می‌شود.

زمان‌سنج یک ویجت را در `mounted()` آغاز کنید و در `unmounting()` لغو کنید:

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

## هیچ چیزی که ممکن است منتظر دیسک بماند روی حلقه اجرا نمی‌شود

دیسکی کُند یا یک mount شبکه‌ای از کار افتاده نباید صفحه را منجمد کند. خواندن، نوشتن و فهرست کردن به یک رشته سپرده می‌شود؛ حلقه تنها پاسخ را می‌گیرد. فراخوانی‌های سیستمی تکی و ارزان روی مسیری که کاربر همین حالا نام برده استثنا هستند.

برای خواندن کوچک یک ویجت، [`navml.background.Background`](../../reference/navml/background.md#background) را به کار ببرید: `run(widget, func, *args, done=...)` تابع `func(*args)` را روی یک رشته فرامی‌خواند، سپس `done(outcome)` را روی حلقه، و برنامه را بیدار می‌کند تا تغییر رسم شود. اگر برنامه‌ای در حال اجرا نباشد، بی‌درنگ پاسخ می‌دهد.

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

رشته تنها می‌تواند به مقدارهای ساده دست بزند، هرگز به یک صفت واکنشی یا یک ویجت: نتیجه را به `done` بسپارید.

برای عملیاتی طولانی با کادر پیشرفت، Navigator تابع [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) را دارد. این تابع `func` را روی یک رشته اجرا می‌کند و کادر را تنها وقتی باز می‌کند که کار بیش از لحظه‌ای طول بکشد؛ دکمهٔ *لغو* در کادر، [`Job`](../../reference/navigator/lib/system/job.md#job) را متوقف می‌کند که worker آن را بررسی می‌کند.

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

درون یک وظیفهٔ spawnشده، `await asyncio.to_thread(func)` شکل ساده‌ای است وقتی کادری لازم نیست.

## وقتی چیزی شکست می‌خورد

استثنایی که از یک گرداننده، یک اثر، یک زمان‌سنج، یک وظیفهٔ spawnشده یا `render()` یک ویجت برخیزد، به [`Application.fail()`](../../reference/navkit/application.md#applicationfail) می‌رود. به طور پیش‌فرض برنامه متوقف می‌شود و [`run()`](../../reference/navkit/application.md#applicationrun) پس از بازگرداندن پایانه، آن خطا را پرتاب می‌کند. [`report_error()`](../../reference/navkit/application.md#applicationreport_error) را بازنویسی کنید تا خطا را نشان دهد و `True` برگرداند تا کار ادامه یابد، همان‌طور که Navigator با کادر خطای خود می‌کند.
