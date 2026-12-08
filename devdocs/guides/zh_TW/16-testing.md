<!-- source: f02053352a6d -->
# 測試

Navigator 的測試以無畫面（headless）方式執行真正的應用程式：假終端機記錄原本會繪製的內容，事件則是投遞到迴圈，而不是從鍵盤輸入。這裡提到的一切都在 [`navigator.testing`](../../reference/navigator/testing.md) 中，`tests/conftest.py` 會重新匯出它，外掛程式則直接匯入它。

## 執行測試

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` 無論結果如何都以 0 結束：請閱讀摘要那一行。

## 無畫面的 Navigator

以 [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) 建立 `Navigator`，再連同動作清單交給 [`run_app()`](../../reference/navigator/testing.md#run_app)。`run_app` 啟動迴圈，依序套用各個動作，然後結束應用程式並返回。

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

在 Navigator 自己的測試套件中，`tests/conftest.py` 的 autouse fixture 已經做了 `Sandbox` 所做的事（空的 `:memory:` 資料庫、預設設定、位於 `tmp_path` 底下的 XDG 目錄、沒有掛鉤訂閱者），因此那裡的測試只需建立應用程式：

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

## 動作

每個動作是下列其中之一：

| 動作 | `run_app` 的做法 |
|---|---|
| 一個 `Event`（`KeyEvent("f5")`、`KeyEvent("a", "a")`、`PasteEvent("text")`、`MouseClickEvent(3, 4, "left")`） | 投遞它，然後等到它被處理並繪製完成 |
| 一個接受應用程式的可呼叫物件 | 在迴圈上呼叫它，然後以同樣方式等待 |
| 一個 [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | 等到 `predicate(app)` 成立；逾時則測試失敗 |

按鍵的名稱和按鍵表中的相同：`KeyEvent("f8")`、`KeyEvent("h", ctrl=True)`、`KeyEvent("x", alt=True)`。輸入的字元需要附上它的文字：`KeyEvent("n", "n")`。

從同一個可呼叫物件投遞的事件會落在同一個批次中，「每個批次一個畫格」就是這樣測試的。動作中的例外會以該例外使測試失敗。`run_app` 傳回 `app.exit(result)` 所收到的值。

## 等待執行緒上的工作

`run_app` 等待的是已投遞的事件，而不是事件只是啟動的工作：檔案讀取、複製、處理常式產生的對話方塊。請用 `Until` 等待結果，絕不要靠猜測的空步驟數。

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

- [`IDLE`](../../reference/navigator/testing.md#idle)：`spawn` 啟動的每個任務都已結束。不適用於保持開啟的對話方塊，它永遠不會自行結束。
- [`LISTED`](../../reference/navigator/testing.md#listed)：每個面板的清單都已讀取完成。在移動面板、重新排序或以搜尋結果填入面板之後使用。
- `app.modal` 是最上層的對話方塊，或為 None。

## 自行驅動迴圈

若要和應用程式進行較長的互動，請在自己的協同程式中執行 `run_async()`，並以 [`started()`](../../reference/navigator/testing.md#started)、[`wait_until()`](../../reference/navigator/testing.md#wait_until) 和 [`handled()`](../../reference/navigator/testing.md#handled) 等待：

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

`handled(app)` 會等到每個已投遞的事件都被處理並繪製完成：當某個按鍵應該不會造成任何可見的變化時，就等待它。

## 直接測試控制項或模型

沒有執行中的迴圈，就沒有東西會清空反應式副作用的佇列。直接變更控制項模型的測試，要在動作與斷言之間呼叫 [`settle()`](../../reference/navigator/testing.md#settle)，就像迴圈在批次之間所做的一樣：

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

控制項的副作用在 `mounted()` 中啟動，因此它必須先位於一棵活動中的樹裡：讓它成為假終端機上某個 `Application` 的根。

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

經過 `run_app` 的測試永遠不需要 `settle()`。若要直接呼叫某個非同步處理常式，`awaited(coro)` 會把它執行到完成。

## 畫格或渲染

`FakeTerminal.frames` 為每次有寫出內容的排清（flush）記錄一筆；`FakeTerminal.painted` 是全部串接起來的結果。控制項自己的渲染次數則是繪製的遍數。沒有改變任何儲存格的一遍不會寫出任何東西，因此兩者不同：請對您真正要的那一個做斷言。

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

`FakeTerminal` 也會記錄應用程式對終端機的要求：`bells`、`clipboard`、`notifications`、`title`。

## 測試中的資料庫

每個測試都會得到一個空的 `:memory:` 資料庫（由 `_fresh_database` fixture 提供；`Sandbox` 也做同樣的事）。模型的用法和在應用程式中一樣，透過它們的類別：

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

測試寫入的任何東西都不會到達 `~/.local/state/navigator/navigator.db`；只有 `main()` 會開啟檔案。

## 揪出競爭條件

有兩個環境變數會讓執行緒的時序變得惡劣，使得靠運氣通過的測試每次都失敗，而不是一百次中失敗一次：

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` 會延遲送往執行緒集區的一切（`asyncio.to_thread`、`Background`），以及 navkit、navml 或 Navigator 的每個執行緒。寫完會開啟、讀取、儲存或列出任何東西的測試之後，請以它執行。
- `NAVIGATOR_SLOW_SCANS=1` 再加上面板的目錄掃描。只在它開啟時才失敗的測試，需要一個 `LISTED`。

## 在真正的終端機上

假終端機無法呈現的東西（raw 模式、實際送出的跳脫碼、`SIGWINCH`），是靠在 pty 上執行 `python -m navigator` 來測試的。`tests/test_pty_end_to_end.py` 就是這麼做的，除非特別要求，否則會略過：

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

模式如下：在 pty 上 fork，設定它的大小，寫入按鍵位元組，讀取傳回的內容並交給 `pyte`。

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

給子行程它自己的 `--database` 和 `--config`，以及一個 `HOME` 和 `XDG_*` 都指向暫存目錄的環境，這樣它就不會碰到您的任何東西。
