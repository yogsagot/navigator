<!-- source: 211bd575d6ff -->
# イベントループ

すべては [`Application`](../../reference/navkit/application.md#application) が所有する 1 つの asyncio ループ上で動きます。ハンドラ、エフェクト、タイマー、描画はすべてこのループ上で順番に実行され、スレッドに回されるのはディスクとネットワークの処理だけです。

## 開始と終了

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) は [`exit(result)`](../../reference/navkit/application.md#applicationexit) が呼ばれるまでブロックし、`result` を返します。[`run_async()`](../../reference/navkit/application.md#applicationrun_async) は同じものをコルーチンとして提供し、すでにループを持っている呼び出し側のためのものです。

## ループの 1 ターン

各ターンは**キューにあるすべてのイベント** (バッチ) を取り出し、それらを順にディスパッチし、それらがキューに入れたリアクティブなエフェクトを実行し、それから**1 つの**フレームを描画します。フレームは前回のフレームと比較され、変化したセルだけが書き出されます。貼り付けやマウスのドラッグは、イベントごとではなく 1 回の再描画で済みます。

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

ウィジェットは [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) で再描画を要求します。リアクティブな属性に代入すれば、これは自動的に行われます。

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

## イベントのポスト

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) は、端末から送られてきたかのようにイベントをキューに入れます。イベントは現在のバッチに加わります。別のスレッドからは、代わりに [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) を使ってください。

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## ハンドラは `async def`

すべての `on_*` メソッドは await されるため、`async def` でなければなりません。普通の `def` はクラスの作成時に拒否されます。

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

呼び出される場所で await できないライフサイクルフックには `on_` の名前がありません。[`mounted()`](../../reference/navkit/widget.md#widgetmounted) と [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) は普通のメソッドです。

## ハンドラは処理を始めるだけで、その完了を待たない

ループはハンドラが戻ってから描画します。後のキー押下によって解決されるもの (ダイアログの答え) を await するハンドラはループを止めてしまいます。ダイアログは描画されず、キーも届きません。そうした処理は [`spawn()`](../../reference/navkit/widget.md#widgetspawn) で開始して、すぐに戻ってください。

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

`Dialog.execute()` はハンドラの中で await されると、ハングする代わりに例外を送出します。spawn されたタスクはアプリケーションが保持し、アプリケーションの終了時にキャンセルされます。タスクからの例外はハンドラの例外と同じように報告されます。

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

## タイマー

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) は *seconds* 秒ごとに `async` コールバックを await します。[`call_later()`](../../reference/navkit/application.md#applicationcall_later) は 1 回だけです。どちらも `cancel()` するための [`Repeat`](../../reference/navkit/application.md#repeat) を返します。各ティックはイベントと同じようにバッチの中で実行されるので、その後でエフェクトがフラッシュされ、1 つのフレームが描画されます。

ウィジェットのタイマーは `mounted()` で開始し、`unmounting()` でキャンセルします:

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

## ディスクを待つ可能性のある処理はループ上で実行しない

遅いディスクや応答しないネットワークマウントで画面が固まってはいけません。読み込み、書き込み、一覧の取得はスレッドに回し、ループは結果を受け取るだけにします。ユーザーが指定したばかりのパスに対する安価な単発のシステムコールは例外です。

ウィジェットのちょっとした読み込みには [`navml.background.Background`](../../reference/navml/background.md#background) を使います。`run(widget, func, *args, done=...)` はスレッド上で `func(*args)` を呼び、その後ループ上で `done(outcome)` を呼び、変更が描画されるようにアプリケーションを起こします。アプリケーションが動いていなければ、すぐに答えます。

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

スレッドが触れてよいのは普通の値だけで、リアクティブな属性やウィジェットには決して触れてはいけません。結果は `done` に渡してください。

進捗ボックス付きの長い操作のために、Navigator には [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) があります。これは `func` をスレッド上で実行し、処理が少し以上かかったときだけボックスを開きます。ボックスの *取消* は [`Job`](../../reference/navigator/lib/system/job.md#job) を停止させ、ワーカーはそれをチェックします。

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

spawn されたタスクの中で、ボックスが要らないときは `await asyncio.to_thread(func)` が素直な書き方です。

## 何かが失敗したとき

ハンドラ、エフェクト、タイマー、spawn されたタスク、ウィジェットの `render()` からの例外は [`Application.fail()`](../../reference/navkit/application.md#applicationfail) に渡されます。既定ではアプリケーションが停止し、端末が元に戻された後で [`run()`](../../reference/navkit/application.md#applicationrun) がそのエラーを送出します。[`report_error()`](../../reference/navkit/application.md#applicationreport_error) をオーバーライドしてエラーを表示し、`True` を返せば処理を続けられます。Navigator はエラーボックスでそうしています。
