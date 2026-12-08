<!-- source: f02053352a6d -->
# الاختبار

تشغّل اختبارات Navigator التطبيق الحقيقي بلا شاشة (headless): طرفية وهمية تسجّل ما كان سيُرسم، والأحداث تُرسل إلى الحلقة بدلا من أن تُكتب. كل ما هنا موجود في [`navigator.testing`](../../reference/navigator/testing.md)، الذي يعيد `tests/conftest.py` تصديره وتستورده الإضافات مباشرة.

## تشغيل الاختبارات

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` يخرج بالحالة 0 مهما كانت النتيجة: اقرأ سطر الملخص.

## Navigator بلا شاشة

ابنِ `Navigator` مع [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) وسلّمه إلى [`run_app()`](../../reference/navigator/testing.md#run_app) مع قائمة من الإجراءات. `run_app` تبدأ الحلقة، وتطبّق الإجراءات بالترتيب، ثم تُنهي التطبيق وتعود.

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

داخل مجموعة اختبارات Navigator نفسها، تقوم المثبِّتات (fixtures) التلقائية في `tests/conftest.py` مسبقا بما يفعله `Sandbox` (قاعدة بيانات `:memory:` فارغة، وإعدادات افتراضية، ومجلدات XDG تحت `tmp_path`، ولا مشتركين في الخطافات)، فلا يحتاج الاختبار هناك إلا إلى بناء التطبيق:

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

## الإجراءات

كل إجراء واحد مما يلي:

| الإجراء | ما تفعله `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | ترسله، ثم تنتظر حتى يُعالَج ويُرسم |
| دالة قابلة للاستدعاء تأخذ التطبيق | تستدعيها على الحلقة، ثم تنتظر بالطريقة نفسها |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | تنتظر حتى يتحقق `predicate(app)`؛ ويفشل الاختبار بعد انقضاء المهلة |

تُسمّى المفاتيح كما في جداول المفاتيح: `KeyEvent("f8")`، `KeyEvent("h", ctrl=True)`، `KeyEvent("x", alt=True)`. والحرف المكتوب يحتاج إلى نصه: `KeyEvent("n", "n")`.

الأحداث المرسلة من دالة واحدة تقع في دفعة واحدة، وبهذا يُختبر مبدأ "إطار واحد لكل دفعة". والاستثناء في إجراء يُفشل الاختبار بذلك الاستثناء. و`run_app` تعيد ما أُعطي لـ `app.exit(result)`.

## انتظار عمل على خيط

`run_app` تنتظر الأحداث المرسلة، لا العمل الذي اكتفى الحدث ببدئه: قراءة ملف، أو نسخ، أو حوار أطلقه معالج. انتظر النتيجة بـ `Until`، لا بعدد مُخمَّن من الخطوات الفارغة أبدا.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): انتهت كل مهمة بدأها `spawn`. لا يصلح لحوار تُرك مفتوحا، فهو لا ينتهي من تلقاء نفسه.
- [`LISTED`](../../reference/navigator/testing.md#listed): وصلت قائمة كل لوحة. استعمله بعد نقل لوحة، أو إعادة ترتيبها، أو ملئها بنتائج بحث.
- `app.modal` هو الحوار الذي في الأعلى، أو None.

## تشغيل الحلقة بنفسك

لمحادثة أطول مع التطبيق، شغّل `run_async()` في coroutine خاص بك وانتظر بـ [`started()`](../../reference/navigator/testing.md#started) و[`wait_until()`](../../reference/navigator/testing.md#wait_until) و[`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` تنتظر حتى يُعالَج كل حدث مرسل ويُرسم: وهذا ما يُنتظر حين يُفترض بالمفتاح ألا يغيّر شيئا مرئيا.

## اختبار ويدجت أو نموذج مباشرة

بلا حلقة عاملة، لا شيء يفرّغ طابور التأثيرات التفاعلية. فالاختبار الذي يغيّر نموذج ويدجت مباشرة يستدعي [`settle()`](../../reference/navigator/testing.md#settle) بين الفعل والتحقق، كما تفعل الحلقة بين الدفعات:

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

تبدأ تأثيرات الويدجت في `mounted()`، فلا بد أن يكون في شجرة حية أولا: اجعله جذر `Application` على طرفية وهمية.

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

الاختبارات التي تمر عبر `run_app` لا تحتاج إلى `settle()` أبدا. ولاستدعاء معالج غير متزامن واحد مباشرة، `awaited(coro)` تشغّله حتى يكتمل.

## الإطارات أم مرات الرسم

`FakeTerminal.frames` يحصل على مدخل واحد لكل تفريغ (flush) كتب شيئا؛ و`FakeTerminal.painted` هو كلها مجموعة معا. وعدّاد الرسم الخاص بالويدجت هو عدد تمريرات الرسم. والتمريرة التي لا تغيّر أي خلية لا تكتب شيئا، فيختلف العددان: تحقق من الذي تقصده.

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

`FakeTerminal` يسجّل أيضا ما يطلبه التطبيق من الطرفية: `bells`، `clipboard`، `notifications`، `title`.

## قاعدة البيانات في الاختبارات

كل اختبار يحصل على قاعدة بيانات `:memory:` فارغة (المثبِّت `_fresh_database`؛ و`Sandbox` يفعل الشيء نفسه). وتُستعمل النماذج كما في التطبيق، عبر صنفها:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

لا شيء يكتبه اختبار يصل إلى `~/.local/state/navigator/navigator.db`؛ فـ `main()` وحدها تفتح ملفا.

## كشف حالات التسابق

متغيرا بيئة يجعلان توقيت الخيوط عدائيا، فيفشل الاختبار الذي يعتمد على الحظ في كل مرة بدلا من مرة في كل مئة تشغيل:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` يؤخّر كل ما يُرسل إلى مجمّع خيوط (`asyncio.to_thread`، `Background`) وكل خيط من خيوط navkit أو navml أو Navigator. شغّله بعد كتابة اختبار يفتح شيئا أو يقرؤه أو يحفظه أو يسرده.
- `NAVIGATOR_SLOW_SCANS=1` يضيف قراءات اللوحات للمجلدات. والاختبار الذي لا يفشل إلا معه يحتاج إلى `LISTED`.

## على طرفية حقيقية

ما لا تستطيع الطرفية الوهمية إظهاره (الوضع الخام، وتسلسلات الهروب المرسلة فعلا، و`SIGWINCH`) يُختبر بتشغيل `python -m navigator` على pty. والملف `tests/test_pty_end_to_end.py` يفعل ذلك، ويُتخطّى ما لم يُطلب:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

النمط: التفرّع (fork) على pty، وضبط حجمه، وكتابة بايتات المفاتيح، وقراءة ما يعود وتمريره إلى `pyte`.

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

أعطِ العملية الابنة `--database` و`--config` خاصين بها، وبيئة يشير فيها `HOME` و`XDG_*` إلى مجلد مؤقت، كي لا تمس شيئا من ملفاتك.
