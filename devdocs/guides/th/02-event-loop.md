<!-- source: 211bd575d6ff -->
# ลูปเหตุการณ์

ทุกอย่างทำงานบนลูป asyncio หนึ่งเดียว ซึ่ง [`Application`](../../reference/navkit/application.md#application) เป็นเจ้าของ ตัวจัดการ เอฟเฟกต์ ตัวจับเวลา และการวาด ล้วนผลัดกันทำงานบนลูปนี้ มีเพียงงานดิสก์และเครือข่ายเท่านั้นที่ถูกส่งไปยังเธรด

## การเริ่มและการหยุด

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) บล็อกอยู่จนกว่าจะมีการเรียก [`exit(result)`](../../reference/navkit/application.md#applicationexit) แล้วคืนค่า `result` ส่วน [`run_async()`](../../reference/navkit/application.md#applicationrun_async) ทำแบบเดียวกันในรูปโครูทีน สำหรับผู้เรียกที่มีลูปอยู่แล้ว

## หนึ่งรอบของลูป

แต่ละรอบจะรับ**ทุกเหตุการณ์ที่อยู่ในคิว** (หนึ่งชุด) ส่งต่อให้ตัวจัดการทีละเหตุการณ์ รันเอฟเฟกต์รีแอคทีฟที่เหตุการณ์เหล่านั้นเข้าคิวไว้ แล้วจึงวาด**หนึ่ง**เฟรม เฟรมนั้นถูกเทียบกับเฟรมก่อนหน้า จึงเขียนออกไปเฉพาะเซลล์ที่เปลี่ยน การวางข้อความหรือการลากเมาส์จึงใช้การวาดใหม่เพียงครั้งเดียว ไม่ใช่หนึ่งครั้งต่อเหตุการณ์

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

วิดเจ็ตขอให้วาดใหม่ด้วย [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) การกำหนดค่าให้แอตทริบิวต์รีแอคทีฟของวิดเจ็ตจะทำสิ่งนี้ให้เอง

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

## การโพสต์เหตุการณ์

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) นำเหตุการณ์เข้าคิวเหมือนกับว่าเทอร์มินัลส่งมา เหตุการณ์นั้นจะเข้าร่วมชุดปัจจุบัน หากเรียกจากเธรดอื่น ให้ใช้ [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) แทน

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## ตัวจัดการเป็น `async def`

ทุกเมธอด `on_*` ถูก await จึงต้องเป็น `async def` ส่วน `def` ธรรมดาจะถูกปฏิเสธตั้งแต่ตอนสร้างคลาส

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

ฮุกของวงจรชีวิตที่ไม่สามารถ await ได้ในจุดที่ถูกเรียก จะไม่มีชื่อ `on_`: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) และ [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) เป็นเมธอดธรรมดา

## ตัวจัดการเริ่มงาน แต่ไม่รองาน

ลูปจะวาดหลังจากตัวจัดการคืนค่าแล้วเท่านั้น ตัวจัดการที่ await สิ่งที่ต้องรอการกดปุ่มครั้งถัดไปจึงจะได้คำตอบ เช่น คำตอบของกล่องโต้ตอบ จะยึดลูปไว้: กล่องโต้ตอบไม่ถูกวาดเลย และปุ่มที่รออยู่ก็ไม่มาถึง ให้เริ่มงานลักษณะนี้ด้วย [`spawn()`](../../reference/navkit/widget.md#widgetspawn) แล้วคืนค่าทันที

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

`Dialog.execute()` จะยกข้อยกเว้นหากถูก await ภายในตัวจัดการ แทนที่จะค้าง งาน (task) ที่ spawn แล้วจะถูกแอปพลิเคชันเก็บไว้ ถูกยกเลิกเมื่อแอปพลิเคชันหยุด และข้อยกเว้นจากงานนั้นจะถูกรายงานเหมือนข้อยกเว้นจากตัวจัดการ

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

## ตัวจับเวลา

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) await ฟังก์ชันเรียกกลับแบบ `async` ทุก ๆ *seconds* วินาที ส่วน [`call_later()`](../../reference/navkit/application.md#applicationcall_later) เรียกครั้งเดียว ทั้งสองคืนค่า [`Repeat`](../../reference/navkit/application.md#repeat) ไว้สำหรับ `cancel()` แต่ละจังหวะทำงานภายในชุดเหมือนเหตุการณ์ เอฟเฟกต์จึงถูกรันและมีการวาดหนึ่งเฟรมหลังจากนั้น

เริ่มตัวจับเวลาของวิดเจ็ตใน `mounted()` และยกเลิกใน `unmounting()`:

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

## สิ่งใดที่อาจต้องรอดิสก์ต้องไม่ทำงานบนลูป

ดิสก์ที่ช้าหรือการเมานต์เครือข่ายที่ไม่ตอบสนองต้องไม่ทำให้หน้าจอค้าง การอ่าน การเขียน และการแสดงรายการไฟล์ถูกส่งไปยังเธรด ลูปรับเพียงคำตอบ ข้อยกเว้นคือ syscall ราคาถูกเพียงครั้งเดียวบนพาธที่ผู้ใช้เพิ่งระบุ

สำหรับการอ่านเล็ก ๆ ของวิดเจ็ต ให้ใช้ [`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)` เรียก `func(*args)` บนเธรด แล้วเรียก `done(outcome)` บนลูป และปลุกแอปพลิเคชันเพื่อให้การเปลี่ยนแปลงถูกวาด เมื่อไม่มีแอปพลิเคชันทำงานอยู่ จะได้คำตอบทันที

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

เธรดแตะต้องได้เฉพาะค่าธรรมดาเท่านั้น ห้ามแตะแอตทริบิวต์รีแอคทีฟหรือวิดเจ็ต: ให้ส่งผลลัพธ์ต่อให้ `done`

สำหรับการดำเนินการที่ใช้เวลานานและมีกล่องแสดงความคืบหน้า Navigator มี [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) ซึ่งรัน `func` บนเธรด และเปิดกล่องเฉพาะเมื่องานใช้เวลานานกว่าชั่วครู่ ปุ่ม *ยกเลิก* ของกล่องจะหยุด [`Job`](../../reference/navigator/lib/system/job.md#job) ซึ่งตัวทำงาน (worker) คอยตรวจสอบ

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

ภายในงานที่ spawn แล้ว `await asyncio.to_thread(func)` เป็นรูปแบบธรรมดาเมื่อไม่ต้องการกล่องแสดงความคืบหน้า

## เมื่อมีสิ่งใดล้มเหลว

ข้อยกเว้นจากตัวจัดการ เอฟเฟกต์ ตัวจับเวลา งานที่ spawn หรือ `render()` ของวิดเจ็ต จะไปที่ [`Application.fail()`](../../reference/navkit/application.md#applicationfail) โดยค่าเริ่มต้น แอปพลิเคชันจะหยุด และ [`run()`](../../reference/navkit/application.md#applicationrun) จะยกข้อผิดพลาดนั้นขึ้นมาเมื่อเทอร์มินัลถูกคืนสภาพแล้ว ให้เขียนทับ [`report_error()`](../../reference/navkit/application.md#applicationreport_error) เพื่อแสดงข้อผิดพลาดและคืนค่า `True` เพื่อทำงานต่อ เช่นเดียวกับที่ Navigator ทำด้วยกล่องข้อผิดพลาดของมัน
