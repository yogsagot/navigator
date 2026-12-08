<!-- source: 211bd575d6ff -->
# ایونٹ لوپ

سب کچھ ایک ہی asyncio لوپ پر چلتا ہے، جس کا مالک [`Application`](../../reference/navkit/application.md#application) ہے۔ ہینڈلرز، ایفیکٹس، ٹائمرز اور ڈرا کرنا سب باری باری اسی پر چلتے ہیں؛ صرف ڈسک اور نیٹ ورک کا کام تھریڈز کو جاتا ہے۔

## شروع کرنا اور روکنا

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) اس وقت تک رکا رہتا ہے جب تک [`exit(result)`](../../reference/navkit/application.md#applicationexit) کال نہ ہو، اور پھر `result` لوٹاتا ہے۔ [`run_async()`](../../reference/navkit/application.md#applicationrun_async) یہی چیز coroutine کی شکل میں ہے، اس کالر کے لیے جس کے پاس پہلے سے لوپ موجود ہو۔

## لوپ کا ایک چکر

ہر چکر **قطار میں موجود ہر ایونٹ** (ایک بیچ (batch)) لیتا ہے، انہیں ایک کے بعد ایک ڈسپیچ کرتا ہے، ان کے قطار میں ڈالے ہوئے ری ایکٹو ایفیکٹس چلاتا ہے، اور پھر **ایک** فریم ڈرا کرتا ہے۔ فریم کا پچھلے فریم سے فرق نکالا جاتا ہے، اس لیے صرف بدلے ہوئے خانے لکھے جاتے ہیں۔ پیسٹ یا ماؤس کی ڈریگ پر ایک ہی بار دوبارہ ڈرا ہوتا ہے، ہر ایونٹ پر ایک بار نہیں۔

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

ویجٹ [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) سے دوبارہ ڈرا کرنے کی درخواست کرتا ہے؛ اس کے کسی ری ایکٹو ایٹریبیوٹ کو ویلیو دینا یہ کام خود کر دیتا ہے۔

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

## ایونٹس بھیجنا

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ایک ایونٹ کو قطار میں ایسے ڈالتا ہے جیسے ٹرمینل نے بھیجا ہو۔ یہ موجودہ بیچ میں شامل ہو جاتا ہے۔ کسی دوسرے تھریڈ سے اس کی بجائے [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) استعمال کریں۔

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## ہینڈلرز `async def` ہوتے ہیں

ہر `on_*` میتھڈ کو await کیا جاتا ہے، اس لیے اسے `async def` ہونا چاہیے؛ سادہ `def` کلاس بنتے وقت ہی رد کر دیا جاتا ہے۔

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

لائف سائیکل کے وہ ہُکس جنہیں ان کی کال کی جگہ پر await نہیں کیا جا سکتا، `on_` والا نام نہیں رکھتے: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) اور [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) سادہ میتھڈز ہیں۔

## ہینڈلر کام شروع کرتا ہے؛ اس کا انتظار نہیں کرتا

لوپ ہینڈلر کے لوٹنے کے بعد ہی ڈرا کرتا ہے۔ جو ہینڈلر کسی ایسی چیز کو await کرے جو بعد میں کسی کلید کے دبانے سے حل ہوگی -- مثلاً ڈائیلاگ باکس کا جواب -- وہ لوپ کو روک لیتا ہے: ڈائیلاگ باکس کبھی ڈرا نہیں ہوتا اور کلید کبھی نہیں پہنچتی۔ ایسا کام [`spawn()`](../../reference/navkit/widget.md#widgetspawn) سے شروع کریں اور لوٹ جائیں۔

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

اگر `Dialog.execute()` کو ہینڈلر کے اندر await کیا جائے تو یہ اٹکنے کی بجائے ایکسیپشن پھینکتا ہے۔ spawn کیا گیا ٹاسک (task) ایپلیکیشن کے پاس رہتا ہے، ایپلیکیشن رکنے پر منسوخ ہو جاتا ہے، اور اس کا ایکسیپشن ہینڈلر کے ایکسیپشن کی طرح رپورٹ ہوتا ہے۔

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

## ٹائمرز

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ہر *seconds* سیکنڈ بعد ایک `async` کال بیک (callback) کو await کرتا ہے؛ [`call_later()`](../../reference/navkit/application.md#applicationcall_later) ایک بار۔ دونوں ایک [`Repeat`](../../reference/navkit/application.md#repeat) لوٹاتے ہیں جس پر `cancel()` کیا جا سکتا ہے۔ ہر ٹک ایونٹ کی طرح ایک بیچ کے اندر چلتا ہے، اس لیے اس کے بعد ایفیکٹس چلائے جاتے ہیں اور ایک فریم ڈرا ہوتا ہے۔

ویجٹ کا ٹائمر `mounted()` میں شروع کریں اور `unmounting()` میں منسوخ کریں:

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

## جو کچھ ڈسک کا انتظار کر سکتا ہے، وہ لوپ پر نہیں چلتا

سست ڈسک یا بند نیٹ ورک ماؤنٹ اسکرین کو منجمد نہیں کرنا چاہیے۔ پڑھنا، لکھنا اور فہرست بنانا تھریڈ کو جاتا ہے؛ لوپ صرف جواب لیتا ہے۔ اس سے مستثنیٰ وہ اکیلی سستی syscalls ہیں جو اس پاتھ پر ہوں جس کا نام صارف نے ابھی لیا ہو۔

ویجٹ کی چھوٹی ریڈ کے لیے [`navml.background.Background`](../../reference/navml/background.md#background) استعمال کریں: `run(widget, func, *args, done=...)` تھریڈ پر `func(*args)` کال کرتا ہے، پھر لوپ پر `done(outcome)`، اور ایپلیکیشن کو جگاتا ہے تاکہ تبدیلی ڈرا ہو۔ اگر کوئی ایپلیکیشن نہ چل رہی ہو تو یہ فوراً جواب دیتا ہے۔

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

تھریڈ صرف سادہ ویلیوز کو چھو سکتا ہے، کبھی کسی ری ایکٹو ایٹریبیوٹ یا ویجٹ کو نہیں: نتیجہ `done` کے حوالے کریں۔

پروگریس باکس والے لمبے آپریشن کے لیے Navigator میں [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) ہے۔ یہ `func` کو تھریڈ پر چلاتا ہے اور باکس صرف اس وقت کھولتا ہے جب کام ایک لمحے سے زیادہ لے؛ باکس کا *منسوخ* بٹن [`Job`](../../reference/navigator/lib/system/job.md#job) کو روکتا ہے، جسے ورکر جانچتا رہتا ہے۔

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

spawn کیے گئے ٹاسک کے اندر، جب باکس نہ چاہیے ہو تو `await asyncio.to_thread(func)` سادہ طریقہ ہے۔

## جب کچھ ناکام ہو

ہینڈلر، ایفیکٹ، ٹائمر، spawn کیے گئے ٹاسک یا ویجٹ کے `render()` کا ایکسیپشن [`Application.fail()`](../../reference/navkit/application.md#applicationfail) کو جاتا ہے۔ ڈیفالٹ طور پر ایپلیکیشن رک جاتی ہے اور ٹرمینل بحال ہونے کے بعد [`run()`](../../reference/navkit/application.md#applicationrun) وہ ایرر پھینکتا ہے۔ اسے دکھانے کے لیے [`report_error()`](../../reference/navkit/application.md#applicationreport_error) کو اوور رائیڈ کریں اور کام جاری رکھنے کے لیے `True` لوٹائیں، جیسا کہ Navigator اپنے ایرر باکس کے ساتھ کرتا ہے۔
