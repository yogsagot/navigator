<!-- source: 211bd575d6ff -->
# इवेंट लूप

सब कुछ एक asyncio लूप पर चलता है, जिसका मालिक [`Application`](../../reference/navkit/application.md#application) है। हैंडलर, इफ़ेक्ट, टाइमर और पेंट करना सब इस पर बारी-बारी से चलते हैं; केवल डिस्क और नेटवर्क का काम थ्रेड पर जाता है।

## शुरू करना और रोकना

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) तब तक रुका रहता है जब तक [`exit(result)`](../../reference/navkit/application.md#applicationexit) नहीं बुलाया जाता, और फिर `result` लौटाता है। [`run_async()`](../../reference/navkit/application.md#applicationrun_async) वही काम कोरूटीन के रूप में करता है, ऐसे कॉलर के लिए जिसके पास पहले से एक लूप है।

## लूप का एक चक्कर

हर चक्कर **कतार में लगे सभी इवेंट** (एक बैच) लेता है, उन्हें एक के बाद एक डिस्पैच करता है, उनके द्वारा कतार में डाले गए रिएक्टिव इफ़ेक्ट चलाता है, और फिर **एक** फ़्रेम पेंट करता है। फ़्रेम की तुलना पिछले फ़्रेम से की जाती है, इसलिए केवल बदले हुए सेल ही लिखे जाते हैं। पेस्ट या माउस ड्रैग की क़ीमत एक रीपेंट है, हर इवेंट पर एक नहीं।

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

विजेट [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) से रीपेंट माँगता है; उसके किसी रिएक्टिव ऐट्रिब्यूट को मान देने पर यह अपने आप हो जाता है।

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

## इवेंट भेजना

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) किसी इवेंट को कतार में ऐसे डालता है मानो टर्मिनल ने उसे भेजा हो। वह मौजूदा बैच में शामिल हो जाता है। किसी दूसरे थ्रेड से इसकी जगह [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) इस्तेमाल करें।

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## हैंडलर `async def` होते हैं

हर `on_*` मेथड await किया जाता है, इसलिए उसे `async def` होना चाहिए; साधारण `def` क्लास बनाते समय ही अस्वीकार कर दिया जाता है।

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

जीवनचक्र के जो हुक वहाँ await नहीं किए जा सकते जहाँ उन्हें बुलाया जाता है, उनका नाम `on_` से शुरू नहीं होता: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) और [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) साधारण मेथड हैं।

## हैंडलर काम शुरू करता है; उसकी प्रतीक्षा नहीं करता

लूप हैंडलर के लौटने के बाद ही पेंट करता है। जो हैंडलर ऐसी चीज़ को await करता है जिसे बाद में दबाई गई कोई कुंजी पूरा करेगी -- जैसे संवाद बॉक्स का उत्तर -- वह लूप को रोक देता है: संवाद बॉक्स कभी पेंट नहीं होता और कुंजी कभी नहीं पहुँचती। ऐसा काम [`spawn()`](../../reference/navkit/widget.md#widgetspawn) से शुरू करें और लौट जाएँ।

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

अगर `Dialog.execute()` को हैंडलर के भीतर await किया जाए, तो वह अटकने के बजाय एक्सेप्शन उठाता है। spawn किया गया टास्क ऐप्लिकेशन के पास रहता है, ऐप्लिकेशन रुकने पर रद्द हो जाता है, और उससे आया एक्सेप्शन हैंडलर के एक्सेप्शन की तरह रिपोर्ट होता है।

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

## टाइमर

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) हर *seconds* सेकंड पर एक `async` कॉलबैक को await करता है; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) केवल एक बार। दोनों एक [`Repeat`](../../reference/navkit/application.md#repeat) लौटाते हैं, जिसे `cancel()` किया जा सकता है। हर टिक इवेंट की तरह एक बैच के भीतर चलता है, इसलिए उसके बाद इफ़ेक्ट चलाए जाते हैं और एक फ़्रेम पेंट होता है।

विजेट का टाइमर `mounted()` में शुरू करें और `unmounting()` में रद्द करें:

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

## जो कुछ डिस्क की प्रतीक्षा कर सकता है, वह लूप पर नहीं चलता

धीमी डिस्क या बंद पड़ा नेटवर्क माउंट स्क्रीन को जमा नहीं देना चाहिए। पढ़ना, लिखना और सूची बनाना थ्रेड पर जाते हैं; लूप केवल उत्तर लेता है। उपयोगकर्ता द्वारा अभी-अभी बताए गए पाथ पर एक सस्ती syscall इसका अपवाद है।

विजेट के छोटे से पठन के लिए [`navml.background.Background`](../../reference/navml/background.md#background) इस्तेमाल करें: `run(widget, func, *args, done=...)` थ्रेड पर `func(*args)` बुलाता है, फिर लूप पर `done(outcome)`, और ऐप्लिकेशन को जगाता है ताकि बदलाव पेंट हो। जब कोई ऐप्लिकेशन नहीं चल रहा हो, तो यह तुरंत उत्तर देता है।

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

थ्रेड केवल साधारण मानों को छू सकता है, कभी किसी रिएक्टिव ऐट्रिब्यूट या विजेट को नहीं: परिणाम `done` को सौंप दें।

प्रगति बॉक्स वाले लंबे ऑपरेशन के लिए Navigator में [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) है। यह `func` को थ्रेड पर चलाता है और बॉक्स तभी खोलता है जब काम एक पल से ज़्यादा समय लेता है; बॉक्स का *रद्द करें* बटन [`Job`](../../reference/navigator/lib/system/job.md#job) को रोकता है, जिसे वर्कर जाँचता रहता है।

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

spawn किए गए टास्क के भीतर, जब कोई बॉक्स नहीं चाहिए, तो `await asyncio.to_thread(func)` सीधा तरीक़ा है।

## जब कुछ विफल होता है

हैंडलर, इफ़ेक्ट, टाइमर, spawn किए गए टास्क या विजेट के `render()` से आया एक्सेप्शन [`Application.fail()`](../../reference/navkit/application.md#applicationfail) को जाता है। डिफ़ॉल्ट रूप से ऐप्लिकेशन रुक जाता है और टर्मिनल पहले जैसा होने के बाद [`run()`](../../reference/navkit/application.md#applicationrun) वह त्रुटि उठाता है। उसे दिखाने के लिए [`report_error()`](../../reference/navkit/application.md#applicationreport_error) को ओवरराइड करें और चलते रहने के लिए `True` लौटाएँ, जैसा Navigator अपने त्रुटि बॉक्स के साथ करता है।
