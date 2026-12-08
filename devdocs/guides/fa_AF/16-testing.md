<!-- source: f02053352a6d -->
# آزمون‌ها

آزمون‌های Navigator خود برنامهٔ واقعی را بدون صفحه (headless) اجرا می‌کنند: یک پایانهٔ ساختگی آنچه را رسم می‌شد ثبت
می‌کند، و رویدادها به جای تایپ شدن به حلقه فرستاده می‌شوند. همهٔ آنچه اینجا آمده در
[`navigator.testing`](../../reference/navigator/testing.md) است، که `tests/conftest.py` دوباره صادرش می‌کند و افزونه‌ها
مستقیم واردش می‌کنند.

## اجرای آزمون‌ها

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` هر نتیجه‌ای که باشد با 0 خارج می‌شود: خط خلاصه را بخوانید.

## یک Navigator بدون صفحه

`Navigator` را با یک [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) بسازید و آن را همراه فهرستی
از کنش‌ها به [`run_app()`](../../reference/navigator/testing.md#run_app) بدهید. `run_app` حلقه را آغاز می‌کند، کنش‌ها
را به ترتیب اعمال می‌کند، سپس از برنامه خارج می‌شود و برمی‌گردد.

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

درون مجموعه‌آزمون خود Navigator، فیکسچرهای (fixture) autouse در `tests/conftest.py` همان کاری را می‌کنند که `Sandbox`
می‌کند (یک پایگاه دادهٔ خالی `:memory:`، تنظیمات پیش‌فرض، پوشه‌های XDG زیر `tmp_path`، بدون مشترکان هوک)، پس آزمونی
در آنجا تنها برنامه را می‌سازد:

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

## کنش‌ها

هر کنش یکی از این‌هاست:

| کنش | آنچه `run_app` انجام می‌دهد |
|---|---|
| یک `Event` (`KeyEvent("f5")`، `KeyEvent("a", "a")`، `PasteEvent("text")`، `MouseClickEvent(3, 4, "left")`) | آن را می‌فرستد، سپس صبر می‌کند تا گردانده و رسم شود |
| یک callable که برنامه را می‌گیرد | آن را روی حلقه فراخوانی می‌کند، سپس به همان شیوه صبر می‌کند |
| یک [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | صبر می‌کند تا `predicate(app)` برقرار شود؛ پس از پایان مهلت آزمون را ناموفق می‌کند |

کلیدها همان‌گونه نام برده می‌شوند که در جدول‌های کلید: `KeyEvent("f8")`، `KeyEvent("h", ctrl=True)`،
`KeyEvent("x", alt=True)`. یک نویسهٔ تایپ‌شده به متن خود نیاز دارد: `KeyEvent("n", "n")`.

رویدادهایی که از یک callable فرستاده می‌شوند در یک دسته قرار می‌گیرند، و «یک فریم برای هر دسته» این‌گونه آزموده
می‌شود. استثنایی در یک کنش آزمون را با همان استثنا ناموفق می‌کند. `run_app` چیزی را برمی‌گرداند که به
`app.exit(result)` داده شده است.

## انتظار برای کار در یک رشته

`run_app` منتظر رویدادهای فرستاده‌شده می‌ماند، نه منتظر کاری که یک رویداد تنها آغازش کرده است: خواندن یک فایل، یک
کپی، کادر گفتگویی که گرداننده‌ای راه انداخته است. با `Until` منتظر نتیجه بمانید، هرگز با تعدادی حدسی گام خالی.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): هر وظیفه‌ای (task) که `spawn` آغاز کرده پایان یافته است. نه
  برای کادر گفتگویی که باز مانده، که خودبه‌خود هرگز پایان نمی‌یابد.
- [`LISTED`](../../reference/navigator/testing.md#listed): فهرست هر پنل رسیده است. آن را پس از جابه‌جا کردن یک پنل،
  مرتب‌سازی دوباره‌اش یا پر کردنش با یک جستجو به کار ببرید.
- `app.modal` کادر گفتگوی رویی است، یا None.

## راندن حلقه به دست خودتان

برای گفت‌وگویی طولانی‌تر با برنامه، `run_async()` را در coroutine خودتان اجرا کنید و با
[`started()`](../../reference/navigator/testing.md#started)،
[`wait_until()`](../../reference/navigator/testing.md#wait_until) و
[`handled()`](../../reference/navigator/testing.md#handled) منتظر بمانید:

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

`handled(app)` صبر می‌کند تا هر رویداد فرستاده‌شده گردانده و رسم شود: همان چیزی که باید منتظرش ماند وقتی قرار است
کلیدی هیچ چیز دیدنی را تغییر ندهد.

## آزمودن مستقیم یک ویجت یا یک مدل

بدون حلقهٔ در حال اجرا، هیچ چیز صف اثرهای واکنشی را خالی نمی‌کند. آزمونی که مدل یک ویجت را مستقیم تغییر می‌دهد،
میان کنش و بررسی [`settle()`](../../reference/navigator/testing.md#settle) را فراخوانی می‌کند، همان‌گونه که حلقه میان
دسته‌ها می‌کرد:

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

اثرهای یک ویجت در `mounted()` آغاز می‌شوند، پس ویجت نخست باید در درختی زنده باشد: آن را ریشهٔ یک `Application` روی
یک پایانهٔ ساختگی کنید.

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

آزمون‌هایی که از `run_app` می‌گذرند هرگز به `settle()` نیاز ندارند. برای فراخوانی مستقیم یک گردانندهٔ async،
`awaited(coro)` آن را تا پایان اجرا می‌کند.

## فریم‌ها یا رندرها

`FakeTerminal.frames` برای هر flush که چیزی نوشته یک مدخل می‌گیرد؛ `FakeTerminal.painted` همهٔ آن‌ها به هم پیوسته است.
شمار رندرهای خود یک ویجت شمار گذرهای رسم است. گذری که هیچ خانه‌ای را تغییر نمی‌دهد چیزی نمی‌نویسد، پس این دو با
هم فرق دارند: بر همانی بررسی کنید که منظورتان است.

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

`FakeTerminal` همچنین آنچه را برنامه از پایانه می‌خواهد ثبت می‌کند: `bells`، `clipboard`، `notifications`، `title`.

## پایگاه داده در آزمون‌ها

هر آزمون یک پایگاه دادهٔ خالی `:memory:` می‌گیرد (فیکسچر `_fresh_database`؛ `Sandbox` هم همین کار را می‌کند). مدل‌ها
مانند خود برنامه، از راه کلاسشان به کار می‌روند:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

هیچ چیزی که یک آزمون می‌نویسد به `~/.local/state/navigator/navigator.db` نمی‌رسد؛ تنها `main()` یک فایل باز می‌کند.

## بیرون کشیدن شرایط رقابتی

دو متغیر محیطی زمان‌بندی رشته‌ها را خصمانه می‌کنند، تا آزمونی که به شانس تکیه دارد هر بار شکست بخورد نه یک بار در صد
اجرا:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` هر چیزی را که به یک thread pool فرستاده شود (`asyncio.to_thread`، `Background`) و
  هر رشتهٔ navkit، navml یا Navigator را به تأخیر می‌اندازد. آن را پس از نوشتن آزمونی اجرا کنید که چیزی را باز
  می‌کند، می‌خواند، ذخیره می‌کند یا فهرست می‌کند.
- `NAVIGATOR_SLOW_SCANS=1` پیمایش پوشه‌های پنل‌ها را هم می‌افزاید. آزمونی که تنها با آن شکست می‌خورد به یک `LISTED`
  نیاز دارد.

## روی یک پایانهٔ واقعی

آنچه یک پایانهٔ ساختگی نمی‌تواند نشان دهد (حالت خام، کدهای گریزی که واقعاً فرستاده می‌شوند، `SIGWINCH`) با اجرای
`python -m navigator` روی یک pty آزموده می‌شود. `tests/test_pty_end_to_end.py` این کار را می‌کند و جز وقتی خواسته
شود رد می‌شود:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

الگو: روی یک pty انشعاب (fork) کنید، اندازه‌اش را تنظیم کنید، بایت‌های کلید را بنویسید، آنچه برمی‌گردد را بخوانید و
به `pyte` بدهید.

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

به فرزند `--database` و `--config` خودش را بدهید، و محیطی که `HOME` و `XDG_*` آن به یک پوشهٔ موقت اشاره می‌کنند،
تا به هیچ چیزِ شما دست نزند.
