<!-- source: f02053352a6d -->
# ٹیسٹنگ

Navigator کے ٹیسٹ اصل ایپلیکیشن کو اسکرین کے بغیر (headless) چلاتے ہیں: ایک جعلی ٹرمینل وہ ریکارڈ کرتا ہے جو ڈرا ہوتا، اور ایونٹس ٹائپ کرنے کے بجائے لوپ کو بھیجے جاتے ہیں۔ یہاں کی ہر چیز [`navigator.testing`](../../reference/navigator/testing.md) میں ہے، جسے `tests/conftest.py` دوبارہ ایکسپورٹ کرتا ہے اور پلگ انز براہ راست امپورٹ کرتے ہیں۔

## ٹیسٹ چلانا

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` نتیجہ کچھ بھی ہو 0 پر ختم ہوتا ہے: خلاصے کی لائن پڑھیں۔

## اسکرین کے بغیر Navigator

`Navigator` کو ایک [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) کے ساتھ بنائیں اور اسے actions کی فہرست کے ساتھ [`run_app()`](../../reference/navigator/testing.md#run_app) کو دیں۔ `run_app` لوپ شروع کرتا ہے، actions ترتیب سے لاگو کرتا ہے، پھر ایپلیکیشن سے باہر نکلتا اور واپس آتا ہے۔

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

Navigator کے اپنے ٹیسٹ سوٹ میں `tests/conftest.py` کے autouse فکسچرز (fixtures) پہلے ہی وہ کر دیتے ہیں جو `Sandbox` کرتا ہے (ایک خالی `:memory:` ڈیٹا بیس، ڈیفالٹ ترتیبات، `tmp_path` کے تحت XDG ڈائریکٹریاں، کوئی ہُک سبسکرائبر نہیں)، اس لیے وہاں کا ٹیسٹ صرف ایپلیکیشن بناتا ہے:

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

## Actions

ہر action ان میں سے ایک ہے:

| Action | `run_app` کیا کرتا ہے |
|---|---|
| ایک `Event` (`KeyEvent("f5")`، `KeyEvent("a", "a")`، `PasteEvent("text")`، `MouseClickEvent(3, 4, "left")`) | اسے بھیجتا ہے، پھر ہینڈل ہونے اور ڈرا ہونے تک انتظار کرتا ہے |
| ایپلیکیشن لینے والا callable | اسے لوپ پر کال کرتا ہے، پھر اسی طرح انتظار کرتا ہے |
| ایک [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` کے درست ہونے تک انتظار کرتا ہے؛ ٹائم آؤٹ کے بعد ٹیسٹ ناکام کر دیتا ہے |

کلیدوں کے نام وہی ہیں جو کلیدی جدولوں میں: `KeyEvent("f8")`، `KeyEvent("h", ctrl=True)`، `KeyEvent("x", alt=True)`۔ ٹائپ کیے گئے حرف کو اپنا متن چاہیے: `KeyEvent("n", "n")`۔

ایک callable سے بھیجے گئے ایونٹس ایک بیچ (batch) میں آتے ہیں، اور "ہر بیچ پر ایک فریم" اسی طرح ٹیسٹ ہوتا ہے۔ کسی action میں ایکسیپشن ٹیسٹ کو اسی ایکسیپشن کے ساتھ ناکام کر دیتا ہے۔ `run_app` وہ لوٹاتا ہے جو `app.exit(result)` کو دیا گیا تھا۔

## تھریڈ پر کام کا انتظار

`run_app` بھیجے گئے ایونٹس کا انتظار کرتا ہے، اس کام کا نہیں جو کسی ایونٹ نے صرف شروع کیا: فائل کی پڑھائی، کاپی، ہینڈلر کا spawn کیا گیا ڈائیلاگ باکس۔ نتیجے کا انتظار `Until` سے کریں، کبھی خالی قدموں کی اندازاً گنتی سے نہیں۔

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` سے شروع ہونے والا ہر ٹاسک ختم ہو چکا ہے۔ کھلے چھوڑے گئے ڈائیلاگ باکس کے لیے نہیں، جو خود کبھی ختم نہیں ہوتا۔
- [`LISTED`](../../reference/navigator/testing.md#listed): ہر پینل کی فہرست آ چکی ہے۔ اسے پینل منتقل کرنے، دوبارہ ترتیب دینے یا تلاش سے بھرنے کے بعد استعمال کریں۔
- `app.modal` سب سے اوپر والا ڈائیلاگ باکس ہے، یا None۔

## لوپ خود چلانا

ایپلیکیشن کے ساتھ لمبی گفتگو کے لیے `run_async()` کو اپنی coroutine میں چلائیں اور [`started()`](../../reference/navigator/testing.md#started)، [`wait_until()`](../../reference/navigator/testing.md#wait_until) اور [`handled()`](../../reference/navigator/testing.md#handled) سے انتظار کریں:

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

`handled(app)` تب تک انتظار کرتا ہے جب تک ہر بھیجا گیا ایونٹ ہینڈل اور ڈرا نہ ہو جائے: جب کسی کلید کا مقصد کوئی نظر آنے والی تبدیلی نہ کرنا ہو تو اسی کا انتظار کریں۔

## ویجٹ یا ماڈل کو براہ راست ٹیسٹ کرنا

چلتے لوپ کے بغیر ری ایکٹو ایفیکٹس کی قطار کو کوئی خالی نہیں کرتا۔ جو ٹیسٹ کسی ویجٹ کا ماڈل براہ راست بدلتا ہے وہ عمل اور جانچ کے درمیان [`settle()`](../../reference/navigator/testing.md#settle) کال کرتا ہے، جیسے لوپ بیچوں کے درمیان کرتا:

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

ویجٹ کے ایفیکٹس `mounted()` میں شروع ہوتے ہیں، اس لیے اسے پہلے ایک زندہ درخت میں ہونا چاہیے: اسے جعلی ٹرمینل پر ایک `Application` کا روٹ بنائیں۔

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

`run_app` سے گزرنے والے ٹیسٹوں کو کبھی `settle()` کی ضرورت نہیں۔ ایک async ہینڈلر کو براہ راست کال کرنے کے لیے `awaited(coro)` اسے مکمل ہونے تک چلاتا ہے۔

## فریم یا رینڈر

`FakeTerminal.frames` کو ہر اس flush پر ایک اندراج ملتا ہے جس نے کچھ لکھا؛ `FakeTerminal.painted` ان سب کو جوڑ کر ہے۔ ویجٹ کی اپنی رینڈر گنتی ڈرا کرنے کے passes کی تعداد ہے۔ جو pass کوئی خانہ نہیں بدلتا وہ کچھ نہیں لکھتا، اس لیے دونوں مختلف ہوتے ہیں: اسی پر جانچ کریں جو آپ کا مطلب ہے۔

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

`FakeTerminal` یہ بھی ریکارڈ کرتا ہے کہ ایپلیکیشن ٹرمینل سے کیا مانگتی ہے: `bells`، `clipboard`، `notifications`، `title`۔

## ٹیسٹوں میں ڈیٹا بیس

ہر ٹیسٹ کو ایک خالی `:memory:` ڈیٹا بیس ملتا ہے (`_fresh_database` فکسچر؛ `Sandbox` بھی یہی کرتا ہے)۔ ماڈلز ایپلیکیشن کی طرح استعمال ہوتے ہیں، اپنی کلاس کے ذریعے:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

ٹیسٹ کا لکھا کچھ بھی `~/.local/state/navigator/navigator.db` تک نہیں پہنچتا؛ صرف `main()` فائل کھولتا ہے۔

## ریس کنڈیشنز کو ظاہر کرنا

دو environment variables تھریڈ کی ٹائمنگ کو مخالف بنا دیتے ہیں، تاکہ جو ٹیسٹ قسمت پر انحصار کرے وہ سو میں ایک بار کے بجائے ہر بار ناکام ہو:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` تھریڈ پول کو بھیجی گئی ہر چیز (`asyncio.to_thread`، `Background`) اور navkit، navml یا Navigator کے ہر تھریڈ کو مؤخر کرتا ہے۔ کوئی ایسا ٹیسٹ لکھنے کے بعد اسے چلائیں جو کچھ بھی کھولے، پڑھے، محفوظ کرے یا فہرست بنائے۔
- `NAVIGATOR_SLOW_SCANS=1` پینلوں کے ڈائریکٹری اسکین بھی شامل کرتا ہے۔ جو ٹیسٹ صرف اسی کے ساتھ ناکام ہو اسے `LISTED` چاہیے۔

## اصل ٹرمینل پر

جو جعلی ٹرمینل نہیں دکھا سکتا (raw mode، اصل میں بھیجے گئے escape codes، `SIGWINCH`) اسے pty پر `python -m navigator` چلا کر ٹیسٹ کیا جاتا ہے۔ `tests/test_pty_end_to_end.py` یہ کرتا ہے اور تب تک skip رہتا ہے جب تک اسے مانگا نہ جائے:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

طریقہ: pty پر fork کریں، اس کا سائز مقرر کریں، کلیدوں کے بائٹس لکھیں، جو واپس آئے اسے پڑھیں اور `pyte` کو دیں۔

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

چائلڈ کو اس کا اپنا `--database` اور `--config` دیں، اور ایسا environment جس کے `HOME` اور `XDG_*` کسی عارضی ڈائریکٹری کی طرف اشارہ کریں، تاکہ وہ آپ کی کسی چیز کو نہ چھوئے۔
