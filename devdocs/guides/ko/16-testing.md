<!-- source: f02053352a6d -->
# 테스트

Navigator의 테스트는 실제 애플리케이션을 헤드리스로 실행합니다. 가짜 터미널이 그려질 내용을 기록하고, 이벤트는 키보드로 치는 대신 루프에 게시됩니다. 여기 나오는 모든 것은 [`navigator.testing`](../../reference/navigator/testing.md)에 있으며, `tests/conftest.py`가 이를 다시 내보내고 플러그인은 직접 임포트합니다.

## 테스트 실행하기

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail`은 결과와 관계없이 0으로 끝납니다. 요약 줄을 읽으십시오.

## 헤드리스 Navigator

[`FakeTerminal`](../../reference/navigator/testing.md#faketerminal)로 `Navigator`를 만들어 액션 목록과 함께 [`run_app()`](../../reference/navigator/testing.md#run_app)에 넘깁니다. `run_app`은 루프를 시작하고, 액션을 차례로 적용한 다음, 애플리케이션을 종료하고 돌아옵니다.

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

Navigator 자체의 테스트 모음 안에서는 `tests/conftest.py`의 autouse 픽스처가 이미 `Sandbox`가 하는 일(빈 `:memory:` 데이터베이스, 기본 설정, `tmp_path` 아래의 XDG 디렉터리, 훅 구독자 없음)을 하므로, 테스트는 앱을 만들기만 하면 됩니다.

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

## 액션

각 액션은 다음 중 하나입니다.

| 액션 | `run_app`이 하는 일 |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | 게시한 다음, 처리되고 그려질 때까지 기다립니다 |
| 앱을 받는 호출 가능 객체 | 루프에서 호출한 다음, 같은 방식으로 기다립니다 |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)`가 참이 될 때까지 기다립니다. 시간이 초과되면 테스트가 실패합니다 |

키 이름은 키 테이블에서와 같습니다. `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. 입력하는 문자에는 그 텍스트가 필요합니다. `KeyEvent("n", "n")`.

호출 가능 객체 하나에서 게시한 이벤트는 한 배치에 들어가며, 이것이 "배치당 프레임 하나"를 테스트하는 방법입니다. 액션 안의 예외는 그 예외로 테스트를 실패시킵니다. `run_app`은 `app.exit(result)`에 주어진 값을 돌려줍니다.

## 스레드에서 하는 작업 기다리기

`run_app`은 게시된 이벤트를 기다릴 뿐, 이벤트가 시작하기만 한 작업(파일 읽기, 복사, 핸들러가 spawn한 대화 상자)은 기다리지 않습니다. 결과를 `Until`로 기다리고, 짐작한 개수의 빈 단계로 기다리지 마십시오.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn`이 시작한 모든 태스크가 끝났습니다. 열려 있는 대화 상자에는 쓰지 마십시오. 그것은 저절로 끝나지 않습니다.
- [`LISTED`](../../reference/navigator/testing.md#listed): 모든 패널의 목록이 도착했습니다. 패널을 옮기거나, 다시 정렬하거나, 검색 결과로 채운 뒤에 쓰십시오.
- `app.modal`은 맨 위의 대화 상자이거나 None입니다.

## 루프를 직접 돌리기

앱과 더 길게 주고받으려면 자신의 코루틴에서 `run_async()`를 실행하고 [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until), [`handled()`](../../reference/navigator/testing.md#handled)로 기다리십시오.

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

`handled(app)`는 게시된 모든 이벤트가 처리되고 그려질 때까지 기다립니다. 키가 눈에 보이는 아무것도 바꾸지 않아야 할 때 기다릴 대상이 이것입니다.

## 위젯이나 모델을 직접 테스트하기

루프가 돌지 않으면 반응형 이펙트의 큐를 비우는 것이 없습니다. 위젯의 모델을 직접 바꾸는 테스트는 루프가 배치 사이에 하듯 동작과 단언 사이에 [`settle()`](../../reference/navigator/testing.md#settle)을 호출합니다.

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

위젯의 이펙트는 `mounted()`에서 시작하므로, 위젯이 먼저 살아 있는 트리 안에 있어야 합니다. 가짜 터미널 위의 `Application`의 루트로 만드십시오.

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

`run_app`을 거치는 테스트에는 `settle()`이 전혀 필요 없습니다. 비동기 핸들러 하나를 직접 호출하려면 `awaited(coro)`가 그것을 끝까지 실행합니다.

## 프레임인가 렌더인가

`FakeTerminal.frames`에는 무언가를 쓴 플러시마다 항목이 하나씩 생기고, `FakeTerminal.painted`는 그것을 모두 이은 것입니다. 위젯 자신의 렌더 횟수는 그리기 패스의 수입니다. 셀을 하나도 바꾸지 않은 패스는 아무것도 쓰지 않으므로 둘은 다릅니다. 의도한 쪽을 단언하십시오.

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

`FakeTerminal`은 애플리케이션이 터미널에 요청한 것도 기록합니다. `bells`, `clipboard`, `notifications`, `title`.

## 테스트에서의 데이터베이스

모든 테스트는 빈 `:memory:` 데이터베이스를 받습니다(`_fresh_database` 픽스처. `Sandbox`도 같은 일을 합니다). 모델은 애플리케이션에서처럼 클래스를 통해 사용합니다.

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

테스트가 쓴 것은 아무것도 `~/.local/state/navigator/navigator.db`에 닿지 않습니다. 파일을 여는 것은 `main()`뿐입니다.

## 경쟁 상태 찾아내기

두 환경 변수가 스레드 타이밍을 적대적으로 만들어, 운에 기대는 테스트가 백 번에 한 번이 아니라 매번 실패하게 합니다.

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS`는 스레드 풀로 보내는 모든 것(`asyncio.to_thread`, `Background`)과 navkit, navml, Navigator의 모든 스레드를 늦춥니다. 무언가를 열거나, 읽거나, 저장하거나, 목록을 만드는 테스트를 쓴 뒤 실행하십시오.
- `NAVIGATOR_SLOW_SCANS=1`은 패널의 디렉터리 스캔도 늦춥니다. 이것이 있을 때만 실패하는 테스트에는 `LISTED`가 필요합니다.

## 실제 터미널에서

가짜 터미널이 보여 줄 수 없는 것(raw 모드, 실제로 보내지는 이스케이프 코드, `SIGWINCH`)은 `python -m navigator`를 pty에서 실행하여 테스트합니다. `tests/test_pty_end_to_end.py`가 그렇게 하며, 요청하지 않으면 건너뜁니다.

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

방법은 이렇습니다. pty 위에서 fork하고, 크기를 설정하고, 키 바이트를 쓰고, 돌아오는 것을 읽어 `pyte`에 넣습니다.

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

자식 프로세스에는 자신만의 `--database`와 `--config`, 그리고 `HOME`과 `XDG_*`가 임시 디렉터리를 가리키는 환경을 주어, 여러분의 파일에 아무것도 닿지 않게 하십시오.
