<!-- source: f02053352a6d -->
# Kiểm thử

Các kiểm thử của Navigator chạy ứng dụng thật ở chế độ không màn hình (headless): một terminal giả ghi lại những gì lẽ ra được vẽ, và các sự kiện được gửi vào vòng lặp thay vì được gõ. Mọi thứ ở đây nằm trong [`navigator.testing`](../../reference/navigator/testing.md), được `tests/conftest.py` xuất lại và được các plugin import trực tiếp.

## Chạy kiểm thử

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` thoát với mã 0 bất kể kết quả: hãy đọc dòng tổng kết.

## Một Navigator không màn hình

Dựng `Navigator` với một [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) và giao nó cho [`run_app()`](../../reference/navigator/testing.md#run_app) cùng một danh sách hành động. `run_app` khởi động vòng lặp, áp dụng các hành động theo thứ tự, rồi thoát ứng dụng và trả về.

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

Trong bộ kiểm thử của chính Navigator, các fixture autouse trong `tests/conftest.py` đã làm những gì `Sandbox` làm (một cơ sở dữ liệu `:memory:` rỗng, cài đặt mặc định, các thư mục XDG dưới `tmp_path`, không có bên đăng ký hook nào), nên một kiểm thử ở đó chỉ cần dựng ứng dụng:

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

## Hành động

Mỗi hành động là một trong:

| Hành động | Điều `run_app` làm |
|---|---|
| một `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | gửi nó, rồi chờ đến khi nó được xử lý và vẽ xong |
| một callable nhận app | gọi nó trên vòng lặp, rồi chờ theo cùng cách |
| một [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | chờ đến khi `predicate(app)` đúng; làm kiểm thử thất bại khi hết thời gian chờ |

Phím được đặt tên như trong bảng phím: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Một ký tự được gõ cần văn bản của nó: `KeyEvent("n", "n")`.

Các sự kiện được gửi từ một callable rơi vào cùng một lô, đó là cách kiểm thử "một khung hình mỗi lô". Một ngoại lệ trong một hành động làm kiểm thử thất bại với chính ngoại lệ đó. `run_app` trả về giá trị đã truyền cho `app.exit(result)`.

## Chờ công việc trên một luồng

`run_app` chờ các sự kiện đã gửi, không chờ công việc mà một sự kiện chỉ khởi động: đọc một tệp, một lần sao chép, một hộp thoại mà trình xử lý đã spawn. Hãy chờ kết quả bằng `Until`, không bao giờ bằng một số bước trống đoán chừng.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): mọi tác vụ (task) mà `spawn` đã khởi động đều đã kết thúc. Không dùng cho một hộp thoại bị để mở, vì nó không bao giờ tự kết thúc.
- [`LISTED`](../../reference/navigator/testing.md#listed): danh sách của mọi bảng đã về. Dùng nó sau khi di chuyển một bảng, sắp xếp lại nó hoặc điền nó bằng một lần tìm kiếm.
- `app.modal` là hộp thoại trên cùng, hoặc None.

## Tự điều khiển vòng lặp

Để trao đổi dài hơn với ứng dụng, hãy chạy `run_async()` trong coroutine của riêng bạn và chờ bằng [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) và [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` chờ đến khi mọi sự kiện đã gửi được xử lý và vẽ xong: đó là thứ cần chờ khi một phím không được kỳ vọng thay đổi điều gì bạn nhìn thấy.

## Kiểm thử trực tiếp một widget hoặc một mô hình

Khi không có vòng lặp đang chạy, không có gì xả hàng đợi các hiệu ứng (effect) phản ứng. Một kiểm thử thay đổi trực tiếp mô hình của một widget sẽ gọi [`settle()`](../../reference/navigator/testing.md#settle) giữa lúc hành động và lúc khẳng định (assert), như vòng lặp làm giữa các lô:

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

Các hiệu ứng của một widget bắt đầu trong `mounted()`, nên trước hết nó phải nằm trong một cây đang sống: hãy đặt nó làm gốc của một `Application` trên terminal giả.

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

Các kiểm thử đi qua `run_app` không bao giờ cần `settle()`. Để gọi trực tiếp một trình xử lý async, `awaited(coro)` chạy nó đến khi xong.

## Khung hình hay lượt vẽ

`FakeTerminal.frames` nhận một mục cho mỗi lần flush có ghi ra gì đó; `FakeTerminal.painted` là tất cả chúng nối lại. Số lần render riêng của một widget là số lượt vẽ. Một lượt không đổi ô nào thì không ghi gì, nên hai con số này khác nhau: hãy khẳng định trên con số bạn thực sự muốn nói.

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

`FakeTerminal` cũng ghi lại những gì một ứng dụng yêu cầu ở terminal: `bells`, `clipboard`, `notifications`, `title`.

## Cơ sở dữ liệu trong kiểm thử

Mỗi kiểm thử nhận một cơ sở dữ liệu `:memory:` rỗng (fixture `_fresh_database`; `Sandbox` cũng làm như vậy). Mô hình được dùng như trong ứng dụng, qua lớp của chúng:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Không có gì một kiểm thử ghi ra đến được `~/.local/state/navigator/navigator.db`; chỉ `main()` mở một tệp.

## Lôi ra các race condition

Hai biến môi trường làm cho thời điểm của các luồng trở nên khắc nghiệt, để một kiểm thử trông vào may mắn sẽ thất bại mọi lần thay vì một lần trong một trăm lần chạy:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` làm chậm mọi thứ gửi vào một thread pool (`asyncio.to_thread`, `Background`) và mọi luồng của navkit, navml hoặc Navigator. Hãy chạy nó sau khi viết một kiểm thử mở, đọc, lưu hoặc liệt kê bất cứ thứ gì.
- `NAVIGATOR_SLOW_SCANS=1` thêm cả các lần quét thư mục của bảng. Một kiểm thử chỉ thất bại khi có nó thì cần một `LISTED`.

## Trên terminal thật

Những gì terminal giả không thể cho thấy (chế độ raw, các mã escape thực sự được gửi, `SIGWINCH`) được kiểm thử bằng cách chạy `python -m navigator` trên một pty. `tests/test_pty_end_to_end.py` làm việc đó và bị bỏ qua trừ khi được yêu cầu:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Khuôn mẫu: fork trên một pty, đặt kích thước của nó, ghi các byte phím, đọc những gì trả về và đưa vào `pyte`.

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

Hãy cho tiến trình con `--database` và `--config` riêng, và một môi trường có `HOME` và `XDG_*` trỏ vào một thư mục tạm, để nó không chạm vào thứ gì của bạn.
