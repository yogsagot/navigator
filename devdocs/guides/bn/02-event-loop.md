<!-- source: 211bd575d6ff -->
# ইভেন্ট লুপ

সবকিছু একটি asyncio লুপে চলে, যার মালিক [`Application`](../../reference/navkit/application.md#application)। হ্যান্ডলার, ইফেক্ট, টাইমার ও আঁকা সবাই পালা করে এতে চলে; শুধু ডিস্ক ও নেটওয়ার্কের কাজ থ্রেডে যায়।

## শুরু করা ও থামানো

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) ততক্ষণ আটকে থাকে যতক্ষণ না [`exit(result)`](../../reference/navkit/application.md#applicationexit) কল করা হয়, তারপর `result` ফেরত দেয়। [`run_async()`](../../reference/navkit/application.md#applicationrun_async) একই জিনিস, তবে coroutine হিসেবে, এমন কলারের জন্য যার আগে থেকেই একটি লুপ আছে।

## লুপের এক পালা

প্রতিটি পালায় লুপ **সারিতে থাকা সব ইভেন্ট** (একটি ব্যাচ) নেয়, একটির পর একটি ডিসপ্যাচ করে, সেগুলো যে রিঅ্যাক্টিভ ইফেক্টগুলো সারিতে রেখেছে তা চালায়, তারপর **একটি** ফ্রেম আঁকে। ফ্রেমটিকে আগেরটির সঙ্গে তুলনা করা হয়, তাই শুধু বদলানো সেলগুলো লেখা হয়। একটি পেস্ট বা মাউস টেনে নেওয়ার খরচ একবার আবার আঁকা, প্রতিটি ইভেন্টে একবার নয়।

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

একটি উইজেট [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) দিয়ে আবার আঁকার অনুরোধ করে; তার কোনো রিঅ্যাক্টিভ অ্যাট্রিবিউটে মান দিলে এটি আপনা থেকেই হয়।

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

## ইভেন্ট পাঠানো

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) একটি ইভেন্টকে সারিতে রাখে, যেন টার্মিনাল সেটি পাঠিয়েছে। এটি চলতি ব্যাচে যোগ হয়। অন্য থ্রেড থেকে এর বদলে [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) ব্যবহার করুন।

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## হ্যান্ডলার হলো `async def`

প্রতিটি `on_*` মেথড await করা হয়, তাই এটিকে `async def` হতে হবে; ক্লাস তৈরির সময়েই একটি সাধারণ `def` প্রত্যাখ্যাত হয়।

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

যে জীবনচক্র হুকগুলো যেখানে কল করা হয় সেখানে await করা যায় না, সেগুলোর কোনো `on_` নাম নেই: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) ও [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) সাধারণ মেথড।

## হ্যান্ডলার কাজ শুরু করে; তার জন্য অপেক্ষা করে না

হ্যান্ডলার ফেরার পরেই লুপ আঁকে। যে হ্যান্ডলার এমন কিছুর জন্য await করে যা পরের কোনো কী চাপায় মীমাংসা হবে -- যেমন একটি ডায়ালগ বক্সের উত্তর -- সে লুপকে আটকে রাখে: ডায়ালগ বক্সটি কখনো আঁকা হয় না, আর কী-টিও কখনো পৌঁছায় না। এমন কাজ [`spawn()`](../../reference/navkit/widget.md#widgetspawn) দিয়ে শুরু করুন এবং ফিরে আসুন।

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

`Dialog.execute()` কোনো হ্যান্ডলারের ভেতরে await করা হলে ঝুলে না থেকে exception তোলে। spawn করা টাস্ক অ্যাপ্লিকেশন ধরে রাখে, অ্যাপ্লিকেশন থামলে সেটি বাতিল হয়, আর তার exception হ্যান্ডলারের exception-এর মতোই জানানো হয়।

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

## টাইমার

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) প্রতি *seconds* সেকেন্ডে একটি `async` কলব্যাক await করে; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) একবার। দুটিই একটি [`Repeat`](../../reference/navkit/application.md#repeat) ফেরত দেয়, যার `cancel()` করা যায়। প্রতিটি টিক একটি ইভেন্টের মতো একটি ব্যাচের ভেতরে চলে, তাই তার পরে ইফেক্টগুলো চালানো হয় এবং একটি ফ্রেম আঁকা হয়।

উইজেটের টাইমার `mounted()`-এ শুরু করুন এবং `unmounting()`-এ বাতিল করুন:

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

## ডিস্কের জন্য অপেক্ষা করতে পারে এমন কিছুই লুপে চলে না

একটি ধীর ডিস্ক বা মৃত নেটওয়ার্ক মাউন্ট যেন স্ক্রিন জমিয়ে না দেয়। পড়া, লেখা ও তালিকা করা থ্রেডে যায়; লুপ শুধু উত্তরটি নেয়। ব্যতিক্রম হলো ব্যবহারকারী এইমাত্র যে পাথের নাম দিয়েছেন তার ওপর একক সস্তা syscall।

একটি উইজেটের ছোট পড়ার জন্য [`navml.background.Background`](../../reference/navml/background.md#background) ব্যবহার করুন: `run(widget, func, *args, done=...)` একটি থ্রেডে `func(*args)` কল করে, তারপর লুপে `done(outcome)`, এবং অ্যাপ্লিকেশনকে জাগিয়ে দেয় যাতে পরিবর্তনটি আঁকা হয়। কোনো অ্যাপ্লিকেশন না চললে এটি সঙ্গে সঙ্গে উত্তর দেয়।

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

থ্রেড শুধু সাধারণ মান ছুঁতে পারে, কখনো রিঅ্যাক্টিভ অ্যাট্রিবিউট বা উইজেট নয়: ফলাফলটি `done`-কে দিন।

অগ্রগতি বক্সসহ দীর্ঘ অপারেশনের জন্য Navigator-এ আছে [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)। এটি `func`-কে একটি থ্রেডে চালায় এবং কাজটি এক মুহূর্তের বেশি সময় নিলে তবেই বক্সটি খোলে; বক্সের বাতিল বোতাম [`Job`](../../reference/navigator/lib/system/job.md#job) থামায়, যা ওয়ার্কার পরীক্ষা করে।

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

spawn করা টাস্কের ভেতরে, বক্স না চাইলে `await asyncio.to_thread(func)` হলো সাধারণ রূপ।

## যখন কিছু ব্যর্থ হয়

হ্যান্ডলার, ইফেক্ট, টাইমার, spawn করা টাস্ক বা উইজেটের `render()` থেকে আসা exception যায় [`Application.fail()`](../../reference/navkit/application.md#applicationfail)-এ। ডিফল্টভাবে অ্যাপ্লিকেশন থেমে যায় এবং টার্মিনাল আগের অবস্থায় ফেরার পর [`run()`](../../reference/navkit/application.md#applicationrun) ত্রুটিটি তোলে। ত্রুটি দেখাতে [`report_error()`](../../reference/navkit/application.md#applicationreport_error) ওভাররাইড করুন এবং চালিয়ে যেতে `True` ফেরত দিন, যেমন Navigator তার ত্রুটি বক্স দিয়ে করে।
