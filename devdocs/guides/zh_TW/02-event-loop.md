<!-- source: 211bd575d6ff -->
# 事件迴圈

一切都在同一個 asyncio 迴圈上執行，這個迴圈由 [`Application`](../../reference/navkit/application.md#application) 擁有。處理常式、副作用、計時器和繪製都輪流在它上面執行；只有磁碟與網路工作會交給執行緒。

## 啟動與停止

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) 會一直阻塞，直到 [`exit(result)`](../../reference/navkit/application.md#applicationexit) 被呼叫，然後傳回 `result`。[`run_async()`](../../reference/navkit/application.md#applicationrun_async) 是同一件事的協程版本，供已經擁有迴圈的呼叫端使用。

## 迴圈的一輪

每一輪會取出**所有已排入佇列的事件**（一個批次），逐一分派，執行它們排入佇列的反應式副作用，然後繪製**一個**畫格。畫格會與上一個畫格比對差異，因此只寫出有變更的儲存格。一次貼上或一次滑鼠拖曳只需重繪一次，而不是每個事件重繪一次。

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

控制項以 [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) 要求重繪；指派它的任一反應式屬性時，會自動替您做這件事。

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

## 投遞事件

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) 會將一個事件排入佇列，就像終端機送來的一樣。它會加入目前的批次。從其他執行緒則應改用 [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)。

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## 處理常式是 `async def`

每個 `on_*` 方法都會被 await，因此必須是 `async def`；一般的 `def` 在類別建立時就會被拒絕。

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

無法在呼叫處被 await 的生命週期掛鉤沒有 `on_` 名稱：[`mounted()`](../../reference/navkit/widget.md#widgetmounted) 和 [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) 是一般方法。

## 處理常式啟動工作，而不等待它

迴圈只會在處理常式返回後才繪製。如果處理常式 await 的東西要靠之後的按鍵才能完成（例如對話方塊的回答），它就會卡住迴圈：對話方塊永遠不會被繪製，按鍵也永遠不會送達。這類工作要用 [`spawn()`](../../reference/navkit/widget.md#widgetspawn) 啟動，然後返回。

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

在處理常式中 await `Dialog.execute()` 時，它會引發例外，而不是卡住。以 spawn 啟動的任務由應用程式保存，在應用程式停止時取消，任務引發的例外會像處理常式的例外一樣被回報。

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

## 計時器

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) 每隔 *seconds* 秒 await 一次 `async` 回呼；[`call_later()`](../../reference/navkit/application.md#applicationcall_later) 只執行一次。兩者都會傳回一個可呼叫 `cancel()` 的 [`Repeat`](../../reference/navkit/application.md#repeat)。每次觸發都像事件一樣在一個批次中執行，因此之後會清空副作用並繪製一個畫格。

控制項的計時器在 `mounted()` 中啟動，在 `unmounting()` 中取消：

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

## 任何可能等待磁碟的工作都不在迴圈上執行

緩慢的磁碟或失去回應的網路掛載點不得讓畫面凍結。讀取、寫入和列出目錄都交給執行緒；迴圈只接收結果。例外是對使用者剛指名的路徑所做的單一、低成本的系統呼叫。

控制項的小量讀取請使用 [`navml.background.Background`](../../reference/navml/background.md#background)：`run(widget, func, *args, done=...)` 在執行緒上呼叫 `func(*args)`，接著在迴圈上呼叫 `done(outcome)`，並喚醒應用程式以繪出變更。沒有應用程式在執行時，它會立即回應。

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

執行緒只能接觸一般的值，絕不能接觸反應式屬性或控制項：請把結果交給 `done`。

對於帶進度方塊的長時間操作，Navigator 提供 [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)。它在執行緒上執行 `func`，且只有在工作超過片刻時才開啟方塊；方塊的「取消」會停止 [`Job`](../../reference/navigator/lib/system/job.md#job)，由工作者執行緒檢查它。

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

在以 spawn 啟動的任務中，不需要方塊時，`await asyncio.to_thread(func)` 是最簡單的寫法。

## 發生錯誤時

處理常式、副作用、計時器、以 spawn 啟動的任務或控制項的 `render()` 引發的例外，都會交給 [`Application.fail()`](../../reference/navkit/application.md#applicationfail)。預設情況下，應用程式會停止，而 [`run()`](../../reference/navkit/application.md#applicationrun) 會在終端機還原後重新引發該錯誤。覆寫 [`report_error()`](../../reference/navkit/application.md#applicationreport_error) 可以顯示錯誤，並傳回 `True` 以繼續執行，Navigator 就是這樣搭配它的錯誤方塊。
