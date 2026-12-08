<!-- source: 211bd575d6ff -->
# Vòng lặp sự kiện

Mọi thứ chạy trên một vòng lặp asyncio duy nhất (event loop), do
[`Application`](../../reference/navkit/application.md#application) sở hữu. Trình xử lý, hiệu ứng, bộ hẹn giờ và việc
vẽ đều lần lượt chạy trên nó; chỉ công việc với đĩa và mạng mới chuyển sang luồng (thread).

## Khởi động và dừng

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) chặn cho đến khi
[`exit(result)`](../../reference/navkit/application.md#applicationexit) được gọi và trả về `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) làm điều tương tự dưới dạng coroutine,
dành cho nơi gọi đã có sẵn một vòng lặp.

## Một vòng của vòng lặp

Mỗi vòng lấy **mọi sự kiện đang chờ trong hàng đợi** (một lô), lần lượt phân phát chúng, chạy các hiệu ứng phản ứng mà
chúng đã xếp hàng, rồi vẽ **một** khung hình. Khung hình được so sánh với khung hình trước, nên chỉ những ô đã thay
đổi mới được ghi ra. Một lần dán hay một lần kéo chuột chỉ tốn một lần vẽ lại, không phải mỗi sự kiện một lần.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Một widget yêu cầu vẽ lại bằng [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); gán giá trị cho
một trong các thuộc tính phản ứng của nó sẽ tự làm việc đó cho bạn.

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

## Gửi sự kiện

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) đưa một sự kiện vào hàng đợi như thể terminal đã
gửi nó. Sự kiện gia nhập lô hiện tại. Từ một luồng khác, hãy dùng
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) thay thế.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Trình xử lý là `async def`

Mọi phương thức `on_*` đều được await, nên nó phải là `async def`; một `def` thường bị từ chối ngay khi lớp được tạo.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Các hook vòng đời không thể await tại nơi chúng được gọi thì không có tên `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) và
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) là các phương thức thường.

## Trình xử lý khởi động công việc; nó không chờ công việc đó

Vòng lặp chỉ vẽ sau khi trình xử lý trả về. Một trình xử lý await thứ gì đó mà chỉ một lần nhấn phím sau này mới giải
quyết được -- câu trả lời của một hộp thoại -- sẽ giữ chặt vòng lặp: hộp thoại không bao giờ được vẽ và phím không bao
giờ tới. Hãy khởi động công việc như vậy bằng [`spawn()`](../../reference/navkit/widget.md#widgetspawn) rồi trả về.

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

`Dialog.execute()` ném ngoại lệ nếu nó được await bên trong một trình xử lý, thay vì treo. Một tác vụ đã spawn được
ứng dụng giữ lại, bị hủy khi ứng dụng dừng, và ngoại lệ từ nó được báo cáo như ngoại lệ của một trình xử lý.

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

## Bộ hẹn giờ

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) await một hàm callback
`async` sau mỗi *seconds* giây; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) thì một
lần. Cả hai trả về một [`Repeat`](../../reference/navkit/application.md#repeat) để gọi `cancel()`. Mỗi nhịp chạy bên
trong một lô giống như một sự kiện, nên các hiệu ứng được xả và một khung hình được vẽ sau đó.

Hãy khởi động bộ hẹn giờ của widget trong `mounted()` và hủy nó trong `unmounting()`:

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

## Không gì có thể phải chờ đĩa được chạy trên vòng lặp

Một ổ đĩa chậm hay một điểm gắn mạng đã chết không được làm đóng băng màn hình. Việc đọc, ghi và liệt kê được chuyển
sang một luồng; vòng lặp chỉ nhận câu trả lời. Ngoại lệ là các lời gọi hệ thống đơn lẻ, rẻ trên một đường dẫn mà
người dùng vừa chỉ định.

Với một lần đọc nhỏ của widget, hãy dùng
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
gọi `func(*args)` trên một luồng, rồi gọi `done(outcome)` trên vòng lặp, và đánh thức ứng dụng để thay đổi được vẽ
ra. Khi không có ứng dụng nào đang chạy, nó trả lời ngay lập tức.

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

Luồng chỉ được đụng tới các giá trị thường, không bao giờ đụng tới thuộc tính phản ứng hay widget: hãy chuyển kết quả
cho `done`.

Với một thao tác dài có hộp tiến trình, Navigator có
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Nó chạy `func` trên một
luồng và chỉ mở hộp nếu công việc kéo dài hơn một khoảnh khắc; nút *Hủy* của hộp dừng
[`Job`](../../reference/navigator/lib/system/job.md#job), thứ mà worker kiểm tra.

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

Bên trong một tác vụ đã spawn, `await asyncio.to_thread(func)` là dạng đơn giản khi không cần hộp nào.

## Khi có lỗi

Một ngoại lệ từ trình xử lý, hiệu ứng, bộ hẹn giờ, tác vụ đã spawn hay `render()` của một widget được chuyển tới
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Theo mặc định ứng dụng dừng lại và
[`run()`](../../reference/navkit/application.md#applicationrun) ném lại lỗi đó khi terminal đã được khôi phục. Hãy ghi
đè [`report_error()`](../../reference/navkit/application.md#applicationreport_error) để hiển thị nó và trả về `True` để
tiếp tục, như Navigator làm với hộp báo lỗi của nó.
