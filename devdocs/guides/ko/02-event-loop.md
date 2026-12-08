<!-- source: 211bd575d6ff -->
# 이벤트 루프

모든 것은 [`Application`](../../reference/navkit/application.md#application)이 소유하는 하나의 asyncio 루프에서
실행됩니다. 핸들러, 이펙트, 타이머, 그리기가 모두 이 루프에서 차례로 실행되며, 디스크와 네트워크 작업만 스레드로
갑니다.

## 시작과 종료

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun)은
[`exit(result)`](../../reference/navkit/application.md#applicationexit)가 호출될 때까지 블록되고 `result`를
반환합니다. [`run_async()`](../../reference/navkit/application.md#applicationrun_async)는 같은 일을 하는
코루틴으로, 이미 루프를 가진 호출자를 위한 것입니다.

## 루프의 한 바퀴

루프는 한 바퀴마다 **큐에 쌓인 이벤트를 모두**(배치) 가져와 차례로 디스패치하고, 그 이벤트들이 큐에 넣은 반응형
이펙트를 실행한 다음, 프레임을 **하나** 그립니다. 프레임은 직전 프레임과 비교되므로 바뀐 셀만 쓰입니다. 붙여 넣기나
마우스 드래그는 이벤트마다 다시 그리지 않고 한 번만 다시 그립니다.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

위젯은 [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)로 다시 그려 달라고 요청합니다. 반응형
속성 중 하나에 값을 대입하면 이 요청이 자동으로 이루어집니다.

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

## 이벤트 보내기

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event)는 터미널이 보낸 것처럼 이벤트를 큐에
넣습니다. 이 이벤트는 현재 배치에 합류합니다. 다른 스레드에서는 대신
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)를 쓰십시오.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## 핸들러는 `async def`

모든 `on_*` 메서드는 await되므로 `async def`여야 합니다. 일반 `def`는 클래스가 만들어질 때 거부됩니다.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

호출되는 곳에서 await할 수 없는 생명 주기 훅에는 `on_` 이름이 없습니다.
[`mounted()`](../../reference/navkit/widget.md#widgetmounted)와
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)은 일반 메서드입니다.

## 핸들러는 작업을 시작할 뿐, 기다리지 않습니다

루프는 핸들러가 반환된 뒤에야 그립니다. 나중에 누를 키로 결정될 무언가(대화 상자의 응답)를 await하는 핸들러는 루프를
붙잡아 둡니다. 대화 상자는 그려지지 않고 키도 도착하지 않습니다. 그런 작업은
[`spawn()`](../../reference/navkit/widget.md#widgetspawn)으로 시작하고 반환하십시오.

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

`Dialog.execute()`는 핸들러 안에서 await되면 멈춰 있는 대신 예외를 발생시킵니다. spawn된 태스크는 애플리케이션이
보관하고, 애플리케이션이 멈출 때 취소되며, 태스크에서 나온 예외는 핸들러의 예외처럼 보고됩니다.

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

## 타이머

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every)는 `async` 콜백을
*seconds*초마다 await합니다. [`call_later()`](../../reference/navkit/application.md#applicationcall_later)는 한
번만 합니다. 둘 다 `cancel()`할 수 있는 [`Repeat`](../../reference/navkit/application.md#repeat)를 반환합니다.
틱마다 이벤트처럼 배치 안에서 실행되므로, 틱이 끝나면 이펙트가 실행되고 프레임 하나가 그려집니다.

위젯의 타이머는 `mounted()`에서 시작하고 `unmounting()`에서 취소하십시오.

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

## 디스크를 기다릴 수 있는 것은 루프에서 실행하지 않습니다

느린 디스크나 응답 없는 네트워크 마운트 때문에 화면이 멈춰서는 안 됩니다. 읽기, 쓰기, 목록 만들기는 스레드로
보내고, 루프는 그 결과만 받습니다. 사용자가 방금 지정한 경로에 대한 가벼운 시스템 호출 하나는 예외입니다.

위젯의 작은 읽기에는 [`navml.background.Background`](../../reference/navml/background.md#background)를 쓰십시오.
`run(widget, func, *args, done=...)`는 스레드에서 `func(*args)`를 호출한 다음 루프에서 `done(outcome)`을 호출하고,
바뀐 내용이 그려지도록 애플리케이션을 깨웁니다. 실행 중인 애플리케이션이 없으면 바로 응답합니다.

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

스레드는 일반 값만 다룰 수 있으며, 반응형 속성이나 위젯은 절대 건드리면 안 됩니다. 결과는 `done`에 넘기십시오.

진행 상황 상자가 있는 긴 작업에는 Navigator의
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)가 있습니다. 이 함수는
`func`를 스레드에서 실행하고, 작업이 잠깐보다 오래 걸릴 때만 상자를 엽니다. 상자의 *취소*는
[`Job`](../../reference/navigator/lib/system/job.md#job)을 멈추며, 작업 함수는 이를 확인합니다.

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

상자가 필요 없을 때는 spawn된 태스크 안에서 `await asyncio.to_thread(func)`를 쓰는 것이 간단한 방법입니다.

## 무언가 실패했을 때

핸들러, 이펙트, 타이머, spawn된 태스크, 위젯의 `render()`에서 나온 예외는
[`Application.fail()`](../../reference/navkit/application.md#applicationfail)로 갑니다. 기본적으로 애플리케이션은
멈추고, 터미널이 복원된 뒤 [`run()`](../../reference/navkit/application.md#applicationrun)이 그 오류를
다시 발생시킵니다. 오류를 보여 주고 계속하려면
[`report_error()`](../../reference/navkit/application.md#applicationreport_error)를 재정의하고 `True`를
반환하십시오. Navigator가 오류 상자로 하는 일이 이것입니다.
