<!-- source: f02053352a6d -->
# 测试

Navigator 的测试以无界面（headless）方式运行真正的应用程序：假终端记录本应绘制的内容，事件被投递到循环中，而不是由键盘输入。这里的一切都在 [`navigator.testing`](../../reference/navigator/testing.md) 中，`tests/conftest.py` 重新导出它，插件则直接导入它。

## 运行测试

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

无论结果如何，`pytest | tail` 的退出状态都是 0：请阅读汇总行。

## 无界面的 Navigator

用一个 [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) 构建 `Navigator`，再连同一个动作列表交给 [`run_app()`](../../reference/navigator/testing.md#run_app)。`run_app` 启动循环，按顺序执行各个动作，然后退出应用程序并返回。

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

在 Navigator 自己的测试套件中，`tests/conftest.py` 中的自动使用（autouse）fixture 已经做了 `Sandbox` 所做的事（一个空的 `:memory:` 数据库、默认设置、位于 `tmp_path` 下的 XDG 目录、没有钩子订阅者），因此那里的测试只需构建应用程序：

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## 动作

每个动作是以下之一：

| 动作 | `run_app` 的处理 |
|---|---|
| 一个 `Event`（`KeyEvent("f5")`、`KeyEvent("a", "a")`、`PasteEvent("text")`、`MouseClickEvent(3, 4, "left")`） | 投递它，然后等待它被处理并绘制完成 |
| 一个接受应用程序作为参数的可调用对象 | 在循环上调用它，然后以同样的方式等待 |
| 一个 [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | 等待 `predicate(app)` 成立；超时后测试失败 |

按键的命名与按键表中相同：`KeyEvent("f8")`、`KeyEvent("h", ctrl=True)`、`KeyEvent("x", alt=True)`。输入的字符需要带上它的文本：`KeyEvent("n", "n")`。

从一个可调用对象投递的事件落在同一个批次中，“每个批次一帧”就是这样测试的。动作中的异常会以该异常使测试失败。`run_app` 返回传给 `app.exit(result)` 的值。

## 等待线程上的工作

`run_app` 等待的是投递的事件，而不是事件仅仅启动的工作：文件读取、复制、处理函数启动的对话框。用 `Until` 等待结果本身，绝不要用猜测的若干个空步骤来等待。

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle)：`spawn` 启动的每个任务都已结束。不适用于一直打开的对话框，它永远不会自行结束。
- [`LISTED`](../../reference/navigator/testing.md#listed)：每个面板的目录列表都已到达。在移动面板、重新排序或用搜索结果填充面板之后使用它。
- `app.modal` 是最上层的对话框，或者为 None。

## 自己驱动循环

要与应用程序进行较长的交互，就在自己的协程中运行 `run_async()`，并用 [`started()`](../../reference/navigator/testing.md#started)、[`wait_until()`](../../reference/navigator/testing.md#wait_until) 和 [`handled()`](../../reference/navigator/testing.md#handled) 等待：

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

`handled(app)` 等待每个投递的事件都被处理并绘制完成：当某个按键应当不改变任何可见内容时，就等待它。

## 直接测试控件或模型

没有运行中的循环时，就没有任何东西来清空响应式副作用的队列。直接修改控件模型的测试要在操作和断言之间调用 [`settle()`](../../reference/navigator/testing.md#settle)，就像循环在批次之间所做的那样：

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

控件的副作用在 `mounted()` 中启动，因此它必须先处于一棵活动的控件树中：让它成为假终端上一个 `Application` 的根控件。

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

通过 `run_app` 的测试永远不需要 `settle()`。要直接调用一个异步处理函数，`awaited(coro)` 会把它运行到完成。

## 帧还是渲染

`FakeTerminal.frames` 在每次写出了内容的刷新时得到一项；`FakeTerminal.painted` 是所有这些项连接起来的结果。控件自己的渲染计数是绘制遍数。没有改变任何单元格的一遍什么也不写，因此两者不同：断言你真正想要的那一个。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

`FakeTerminal` 还记录应用程序对终端提出的请求：`bells`、`clipboard`、`notifications`、`title`。

## 测试中的数据库

每个测试都会得到一个空的 `:memory:` 数据库（`_fresh_database` fixture；`Sandbox` 也一样）。模型的用法与应用程序中相同，通过它们的类：

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

测试写入的任何内容都不会到达 `~/.local/state/navigator/navigator.db`；只有 `main()` 会打开文件。

## 找出竞态条件

两个环境变量让线程时序变得恶劣，这样依赖运气的测试就会每次都失败，而不是一百次中失败一次：

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` 延迟所有发送到线程池的工作（`asyncio.to_thread`、`Background`）以及 navkit、navml 或 Navigator 的每个线程。编写了打开、读取、保存或列出任何内容的测试之后，用它运行一遍。
- `NAVIGATOR_SLOW_SCANS=1` 再加上面板的目录扫描。只有加上它才失败的测试需要一个 `LISTED`。

## 在真正的终端上

假终端无法展示的内容（原始模式、实际发送的转义序列、`SIGWINCH`）通过在 pty 上运行 `python -m navigator` 来测试。`tests/test_pty_end_to_end.py` 就是这样做的，除非明确要求，否则会被跳过：

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

模式如下：在 pty 上 fork，设置它的大小，写入按键字节，读取返回的内容并交给 `pyte`。

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

给子进程单独的 `--database` 和 `--config`，以及一个 `HOME` 和 `XDG_*` 都指向临时目录的环境，这样它就不会碰到你的任何东西。
