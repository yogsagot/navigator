<!-- source: 211bd575d6ff -->
# حلقة الأحداث

كل شيء يعمل على حلقة asyncio واحدة يملكها [`Application`](../../reference/navkit/application.md#application). تتناوب عليها المعالجات والتأثيرات والمؤقتات والرسم، ولا يذهب إلى الخيوط (threads) إلا عمل القرص والشبكة.

## البدء والإيقاف

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

يحجب [`run()`](../../reference/navkit/application.md#applicationrun) التنفيذ حتى يُستدعى [`exit(result)`](../../reference/navkit/application.md#applicationexit)، ثم يعيد `result`. و[`run_async()`](../../reference/navkit/application.md#applicationrun_async) هو نفسه في صورة coroutine، لمستدعٍ لديه حلقة أصلا.

## دورة واحدة من الحلقة

تأخذ كل دورة **كل حدث في الطابور** (دفعة)، وتوزّعها واحدا بعد آخر، وتشغّل التأثيرات التفاعلية التي أضافتها إلى الطابور، ثم ترسم إطارا **واحدا**. ويُقارَن الإطار بالإطار السابق، فلا تُكتب إلا الخلايا التي تغيّرت. فاللصق أو سحب الفأرة يكلّف إعادة رسم واحدة، لا إعادة رسم لكل حدث.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

يطلب الويدجت إعادة الرسم بـ[`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)، وإسناد قيمة إلى إحدى سماته التفاعلية يفعل ذلك نيابة عنك.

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

## إرسال الأحداث

يضع [`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) حدثا في الطابور كأن الطرفية أرسلته، فينضم إلى الدفعة الحالية. ومن خيط آخر استخدم [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) بدلا منه.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## المعالجات `async def`

يُنتظر (await) كل تابع `on_*`، فلا بد أن يكون `async def`؛ ويُرفض `def` العادي عند إنشاء الصنف.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

خطافات دورة الحياة التي لا يمكن انتظارها حيث تُستدعى ليس لها اسم `on_`: فـ[`mounted()`](../../reference/navkit/widget.md#widgetmounted) و[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) تابعان عاديان.

## المعالج يبدأ العمل ولا ينتظره

لا ترسم الحلقة إلا بعد أن يعود المعالج. والمعالج الذي ينتظر شيئا لا يحسمه إلا ضغط مفتاح لاحق -- جواب مربع حوار -- يحتجز الحلقة: فلا يُرسم مربع الحوار أبدا ولا يصل المفتاح أبدا. ابدأ عملا كهذا بـ[`spawn()`](../../reference/navkit/widget.md#widgetspawn) وعُد.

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

يرفع `Dialog.execute()` استثناء إذا انتُظر داخل معالج، بدلا من أن يعلق. والمهمة التي أُطلقت يحتفظ بها التطبيق، وتُلغى عند توقفه، ويُبلَّغ عن استثنائها كما يُبلَّغ عن استثناء المعالج.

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

## المؤقتات

ينتظر [`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) دالة رد نداء (callback) من نوع `async` كل *seconds* ثانية، و[`call_later()`](../../reference/navkit/application.md#applicationcall_later) مرة واحدة. وكلاهما يعيد [`Repeat`](../../reference/navkit/application.md#repeat) يُلغى بـ`cancel()`. وكل نبضة تعمل داخل دفعة كما يعمل الحدث، فتُنفَّذ التأثيرات ويُرسم إطار واحد بعدها.

ابدأ مؤقت الويدجت في `mounted()` وألغِه في `unmounting()`:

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

## لا شيء قد ينتظر القرص يعمل على الحلقة

يجب ألا يجمّد قرص بطيء أو نقطة تركيب شبكية معطّلة الشاشة. فالقراءة والكتابة وسرد المحتويات تذهب إلى خيط، والحلقة تأخذ الجواب فقط. والاستثناء هو استدعاءات النظام المفردة الرخيصة على مسار سمّاه المستخدم للتو.

لقراءة صغيرة يقوم بها ويدجت، استخدم [`navml.background.Background`](../../reference/navml/background.md#background): يستدعي `run(widget, func, *args, done=...)` الدالة `func(*args)` على خيط، ثم `done(outcome)` على الحلقة، ويوقظ التطبيق ليُرسم التغيير. وإذا لم يكن هناك تطبيق يعمل يجيب فورا.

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

لا يجوز للخيط أن يلمس إلا القيم العادية، لا سمة تفاعلية ولا ويدجت أبدا: سلِّم النتيجة إلى `done`.

للعملية الطويلة ذات مربع التقدم، لدى Navigator الدالة [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). وهي تشغّل `func` على خيط ولا تفتح المربع إلا إذا استغرق العمل أكثر من لحظة؛ وزر *إلغاء* في المربع يوقف [`Job`](../../reference/navigator/lib/system/job.md#job)، الذي يتفقده العامل.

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

داخل مهمة أُطلقت، `await asyncio.to_thread(func)` هو الشكل البسيط حين لا يُراد مربع.

## حين يفشل شيء

الاستثناء الصادر من معالج أو تأثير أو مؤقت أو مهمة أُطلقت أو `render()` لويدجت يذهب إلى [`Application.fail()`](../../reference/navkit/application.md#applicationfail). وافتراضيا يتوقف التطبيق ويرفع [`run()`](../../reference/navkit/application.md#applicationrun) الخطأ بعد إعادة الطرفية إلى حالها. تجاوز [`report_error()`](../../reference/navkit/application.md#applicationreport_error) لعرضه وأعِد `True` للمتابعة، كما يفعل Navigator بمربع الخطأ الخاص به.
