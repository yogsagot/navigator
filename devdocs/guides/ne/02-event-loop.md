<!-- source: 211bd575d6ff -->
# इभेन्ट लुप

सबै कुरा [`Application`](../../reference/navkit/application.md#application) को स्वामित्वमा रहेको एउटै asyncio लुपमा चल्छ। ह्यान्डलर, इफेक्ट, टाइमर र पेन्टिङ सबैले यसमा पालैपालो काम गर्छन्; डिस्क र नेटवर्कको काम मात्र थ्रेडमा जान्छ।

## सुरु गर्नु र रोक्नु

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) [`exit(result)`](../../reference/navkit/application.md#applicationexit) कल नभएसम्म रोकिन्छ र `result` फर्काउँछ। [`run_async()`](../../reference/navkit/application.md#applicationrun_async) यही कुरा coroutine का रूपमा हो, पहिले नै लुप भएको कलरका लागि।

## लुपको एक पालो

हरेक पालोले **लाममा रहेका सबै इभेन्टहरू** (एउटा ब्याच) लिन्छ, तिनलाई एकपछि अर्को गरी डिस्प्याच गर्छ, तिनले लाममा राखेका रियाक्टिभ इफेक्टहरू चलाउँछ, र त्यसपछि **एउटा** फ्रेम पेन्ट गर्छ। फ्रेमलाई अघिल्लोसँग तुलना गरिन्छ, त्यसैले बदलिएका सेलहरू मात्र लेखिन्छन्। पेस्ट वा माउस ड्र्याग गर्दा हरेक इभेन्टमा होइन, एक पटक मात्र फेरि पेन्ट हुन्छ।

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

विजेटले [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) बाट फेरि पेन्ट माग्छ; यसको कुनै रियाक्टिभ एट्रिब्युटमा मान राख्दा यो आफैं हुन्छ।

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

## इभेन्ट पठाउनु

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ले इभेन्टलाई टर्मिनलले पठाएजस्तै लाममा राख्छ। यो हालको ब्याचमा मिसिन्छ। अर्को थ्रेडबाट यसको सट्टा [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) प्रयोग गर्नुहोस्।

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## ह्यान्डलरहरू `async def` हुन्

हरेक `on_*` मेथडलाई await गरिन्छ, त्यसैले यो `async def` हुनैपर्छ; क्लास बनाउँदा साधारण `def` अस्वीकार गरिन्छ।

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

कल गरिने ठाउँमा await गर्न नसकिने जीवनचक्र हुकहरूको `on_` नाम हुँदैन: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) र [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) साधारण मेथड हुन्।

## ह्यान्डलरले काम सुरु गर्छ; त्यसलाई पर्खँदैन

ह्यान्डलर फर्किएपछि मात्र लुपले पेन्ट गर्छ। पछि थिचिने कुञ्जीले मात्र पूरा गर्ने कुरा -- संवाद बाकसको उत्तर -- await गर्ने ह्यान्डलरले लुपलाई रोकिराख्छ: संवाद बाकस कहिल्यै पेन्ट हुँदैन र कुञ्जी कहिल्यै आइपुग्दैन। यस्तो काम [`spawn()`](../../reference/navkit/widget.md#widgetspawn) ले सुरु गर्नुहोस् र फर्कनुहोस्।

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

`Dialog.execute()` लाई ह्यान्डलरभित्र await गरियो भने यो अड्किनुको सट्टा एक्सेप्सन उठाउँछ। spawn गरिएको टास्क एप्लिकेसनले राख्छ, एप्लिकेसन रोकिँदा रद्द गरिन्छ, र त्यसबाट आएको एक्सेप्सन ह्यान्डलरको जस्तै रिपोर्ट गरिन्छ।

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

## टाइमरहरू

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ले `async` कलब्याकलाई हरेक *seconds* मा await गर्छ; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) ले एक पटक। दुवैले `cancel()` गर्न मिल्ने [`Repeat`](../../reference/navkit/application.md#repeat) फर्काउँछन्। हरेक टिक इभेन्टजस्तै ब्याचभित्र चल्छ, त्यसैले त्यसपछि इफेक्टहरू चलाइन्छन् र एउटा फ्रेम पेन्ट हुन्छ।

विजेटको टाइमर `mounted()` मा सुरु गर्नुहोस् र `unmounting()` मा रद्द गर्नुहोस्:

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

## डिस्क पर्खन सक्ने कुनै पनि कुरा लुपमा चल्दैन

ढिलो डिस्क वा मरेको नेटवर्क माउन्टले स्क्रिन जमाउनु हुँदैन। पढ्ने, लेख्ने र सूची बनाउने काम थ्रेडमा जान्छ; लुपले उत्तर मात्र लिन्छ। प्रयोगकर्ताले भर्खरै नाम दिएको पाथमा एउटा सस्तो syscall मात्र अपवाद हो।

विजेटको सानो पढाइका लागि [`navml.background.Background`](../../reference/navml/background.md#background) प्रयोग गर्नुहोस्: `run(widget, func, *args, done=...)` ले `func(*args)` लाई थ्रेडमा कल गर्छ, त्यसपछि लुपमा `done(outcome)`, र परिवर्तन पेन्ट होस् भनेर एप्लिकेसनलाई ब्युँझाउँछ। कुनै एप्लिकेसन नचलिरहेको बेला यसले तुरुन्तै उत्तर दिन्छ।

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

थ्रेडले साधारण मान मात्र छुन सक्छ, रियाक्टिभ एट्रिब्युट वा विजेट कहिल्यै होइन: नतिजा `done` लाई दिनुहोस्।

प्रगति बाकससहितको लामो कार्यका लागि Navigator सँग [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) छ। यसले `func` लाई थ्रेडमा चलाउँछ र काम केही क्षणभन्दा लामो भएमा मात्र बाकस खोल्छ; बाकसको *रद्द* बटनले [`Job`](../../reference/navigator/lib/system/job.md#job) रोक्छ, जुन वर्करले जाँचिरहन्छ।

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

spawn गरिएको टास्कभित्र, बाकस नचाहिँदा `await asyncio.to_thread(func)` साधारण रूप हो।

## केही असफल हुँदा

ह्यान्डलर, इफेक्ट, टाइमर, spawn गरिएको टास्क वा विजेटको `render()` बाट आएको एक्सेप्सन [`Application.fail()`](../../reference/navkit/application.md#applicationfail) मा जान्छ। पूर्वनिर्धारित रूपमा एप्लिकेसन रोकिन्छ र टर्मिनल पहिलेकै अवस्थामा फर्किएपछि [`run()`](../../reference/navkit/application.md#applicationrun) ले त्यो त्रुटि उठाउँछ। त्रुटि देखाउन र काम जारी राख्न `True` फर्काउन [`report_error()`](../../reference/navkit/application.md#applicationreport_error) ओभरराइड गर्नुहोस्, जसरी Navigator ले आफ्नो त्रुटि बाकससँग गर्छ।
