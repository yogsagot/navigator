<!-- source: 211bd575d6ff -->
# 事件循环

一切都运行在一个 asyncio 循环上，这个循环归 [`Application`](../../reference/navkit/application.md#application) 所有。处理函数、副作用（effect）、定时器和绘制都在它上面轮流执行；只有磁盘和网络工作交给线程。

## 启动和停止

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) 一直阻塞，直到 [`exit(result)`](../../reference/navkit/application.md#applicationexit) 被调用，然后返回 `result`。[`run_async()`](../../reference/navkit/application.md#applicationrun_async) 是它的协程形式，供已经有循环的调用方使用。

## 循环的一轮

每一轮取出**所有已排队的事件**（一个批次），逐个分发，运行它们排入队列的响应式副作用，然后绘制**一**帧。这一帧会与上一帧比较差异，所以只写出变化了的单元格。一次粘贴或一次鼠标拖动只花费一次重绘，而不是每个事件一次。

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

控件用 [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) 请求重绘；给它的某个响应式属性赋值会替你做这件事。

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

## 投递事件

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) 把一个事件排入队列，就像终端发送了它一样。它加入当前批次。在其他线程中请改用 [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)。

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## 处理函数是 `async def`

每个 `on_*` 方法都会被 await，所以它必须是 `async def`；普通的 `def` 在创建类时就会被拒绝。

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

在被调用之处无法 await 的生命周期钩子没有 `on_` 名称：[`mounted()`](../../reference/navkit/widget.md#widgetmounted) 和 [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) 是普通方法。

## 处理函数启动工作，而不等待它

循环只在处理函数返回之后才绘制。一个处理函数如果 await 某个要靠之后的按键才能完成的东西——比如对话框的回答——就会卡住循环：对话框永远不会被绘制，那个按键也永远不会到达。用 [`spawn()`](../../reference/navkit/widget.md#widgetspawn) 启动这类工作，然后返回。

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

`Dialog.execute()` 如果在处理函数内被 await，会抛出异常，而不是挂起。派生的任务由应用程序保存，在应用程序停止时被取消，其中的异常与处理函数的异常一样被报告。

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

## 定时器

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) 每隔 *seconds* 秒 await 一次 `async` 回调；[`call_later()`](../../reference/navkit/application.md#applicationcall_later) 只执行一次。两者都返回一个 [`Repeat`](../../reference/navkit/application.md#repeat)，可对其调用 `cancel()`。每次触发都像事件一样在一个批次中运行，所以之后会清空副作用并绘制一帧。

在 `mounted()` 中启动控件的定时器，在 `unmounting()` 中取消它：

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

## 可能等待磁盘的操作都不在循环上运行

缓慢的磁盘或失效的网络挂载不能让屏幕冻结。读取、写入和列目录都交给线程；循环只接收结果。用户刚刚指定的路径上的单个廉价系统调用是例外。

对于控件的少量读取，使用 [`navml.background.Background`](../../reference/navml/background.md#background)：`run(widget, func, *args, done=...)` 在线程上调用 `func(*args)`，然后在循环上调用 `done(outcome)`，并唤醒应用程序，使变化被绘制出来。没有运行中的应用程序时，它会立即给出结果。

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

线程只能接触普通的值，绝不能接触响应式属性或控件：把结果交给 `done`。

对于带进度框的长时间操作，Navigator 提供了 [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)。它在线程上运行 `func`，并且只有在工作超过片刻时才打开进度框；进度框的“取消”会停止 [`Job`](../../reference/navigator/lib/system/job.md#job)，由工作线程检查它。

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

在派生的任务中，不需要进度框时，`await asyncio.to_thread(func)` 是最简单的写法。

## 出错时

来自处理函数、副作用、定时器、派生的任务或控件的 `render()` 的异常，都会交给 [`Application.fail()`](../../reference/navkit/application.md#applicationfail)。默认情况下应用程序停止，[`run()`](../../reference/navkit/application.md#applicationrun) 在终端恢复后抛出该错误。重写 [`report_error()`](../../reference/navkit/application.md#applicationreport_error) 来显示错误，并返回 `True` 以继续运行，Navigator 就是这样用它的错误框做的。
