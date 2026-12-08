<!-- source: f02053352a6d -->
# Тестлэх

Navigator-ийн тестүүд жинхэнэ програмыг дэлгэцгүй (headless) ажиллуулдаг: хуурамч терминал юу зурагдахыг бичиж
авах бөгөөд үйл явдлуудыг гараар бичихийн оронд давталт руу илгээнэ. Энд байгаа бүх зүйл
[`navigator.testing`](../../reference/navigator/testing.md)-д байдаг бөгөөд `tests/conftest.py` түүнийг дахин
экспортолж, плагинууд шууд импортолно.

## Тестүүдийг ажиллуулах

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` үр дүнгээс үл хамааран 0-ээр гардаг: хураангуй мөрийг уншина уу.

## Дэлгэцгүй Navigator

`Navigator`-ийг [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal)-тэй үүсгээд, үйлдлүүдийн
жагсаалтын хамт [`run_app()`](../../reference/navigator/testing.md#run_app)-д өгнө. `run_app` давталтыг эхлүүлж,
үйлдлүүдийг дарааллаар нь гүйцэтгээд, програмаас гарч буцна.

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

Navigator-ийн өөрийн тестүүдэд `tests/conftest.py` дахь autouse фикстурууд `Sandbox`-ийн хийдгийг аль хэдийн хийдэг
(хоосон `:memory:` өгөгдлийн сан, анхдагч тохиргоо, `tmp_path` доорх XDG хавтаснууд, хукийн бүртгэгч байхгүй), тиймээс
тэнд тест зөвхөн програмыг үүсгэнэ:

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

## Үйлдлүүд

Үйлдэл бүр дараахын аль нэг нь:

| Үйлдэл | `run_app` юу хийх |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | илгээгээд, боловсруулагдаж зурагдтал хүлээнэ |
| програмыг аргумент болгон авдаг дуудагдах объект | түүнийг давталт дээр дуудаад, мөн адил хүлээнэ |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` биелтэл хүлээнэ; хугацаа дуусвал тест бүтэлгүйтнэ |

Товчнуудыг товчны хүснэгтийн адилаар нэрлэнэ: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Бичсэн тэмдэгтэд текст нь хэрэгтэй: `KeyEvent("n", "n")`.

Нэг дуудагдах объектоос илгээсэн үйл явдлууд нэг багцад ордог бөгөөд «нэг багцад нэг кадр»-ыг ингэж тестэлдэг.
Үйлдэл дэх онцгой тохиолдол тестийг тэр онцгой тохиолдлоор бүтэлгүйтүүлнэ. `run_app` нь `app.exit(result)`-д юу
өгсөнийг буцаана.

## Урсгал дээрх ажлыг хүлээх

`run_app` илгээсэн үйл явдлуудыг хүлээдэг боловч үйл явдлын зөвхөн эхлүүлсэн ажлыг хүлээдэггүй: файл унших, хуулах,
боловсруулагчийн эхлүүлсэн харилцах цонх. Үр дүнг `Until`-ээр хүлээнэ, таамагласан тооны хоосон алхмаар хэзээ ч
биш.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn`-ийн эхлүүлсэн даалгавар (task) бүр дууссан. Нээлттэй
  үлдсэн харилцах цонхонд биш, тэр өөрөө хэзээ ч дуусахгүй.
- [`LISTED`](../../reference/navigator/testing.md#listed): самбар бүрийн жагсаалт ирсэн. Самбарыг шилжүүлсэн, дахин
  эрэмбэлсэн эсвэл хайлтаар дүүргэсний дараа ашиглана.
- `app.modal` нь хамгийн дээрх харилцах цонх, эсвэл None.

## Давталтыг өөрөө жолоодох

Програмтай илүү урт харилцаа хийхийн тулд `run_async()`-г өөрийн coroutine дотор ажиллуулж,
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
ба [`handled()`](../../reference/navigator/testing.md#handled)-ээр хүлээнэ:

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

`handled(app)` илгээсэн үйл явдал бүр боловсруулагдаж зурагдтал хүлээнэ: товч харагдах юуг ч өөрчлөх ёсгүй үед
хүлээх зүйл нь энэ.

## Виджет эсвэл загварыг шууд тестлэх

Ажиллаж буй давталтгүй бол реактив эффектүүдийн дарааллыг хэн ч цэвэрлэхгүй. Виджетийн загварыг шууд өөрчилдөг тест
давталт багцуудын хооронд хийдгийн адил үйлдэл ба шалгалтын хооронд
[`settle()`](../../reference/navigator/testing.md#settle)-г дуудна:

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

Виджетийн эффектүүд `mounted()`-д эхэлдэг тул эхлээд амьд модонд байх ёстой: түүнийг хуурамч терминал дээрх
`Application`-ий үндэс болго.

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

`run_app`-аар дамждаг тестүүдэд `settle()` хэзээ ч хэрэггүй. Нэг async боловсруулагчийг шууд дуудахын тулд
`awaited(coro)` түүнийг дуустал ажиллуулна.

## Кадр уу, зурах уу

`FakeTerminal.frames` нь ямар нэг юм бичсэн flush бүрд нэг бичлэг авна; `FakeTerminal.painted` нь бүгдийг нь
нийлүүлсэн. Виджетийн өөрийн зурах тоо нь зурах удаагийн тоо. Ямар ч нүдийг өөрчлөөгүй удаа юу ч бичдэггүй тул
хоёр нь ялгаатай: аль нэгийг нь зориулж байгаа бол түүнийгээ шалга.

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

`FakeTerminal` мөн програмын терминалаас хүссэн зүйлийг бичиж авна: `bells`, `clipboard`, `notifications`, `title`.

## Тест дэх өгөгдлийн сан

Тест бүр хоосон `:memory:` өгөгдлийн сан авна (`_fresh_database` фикстур; `Sandbox` ч мөн адил). Загваруудыг
програм дээрхтэй адил, классаар нь дамжуулан ашиглана:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Тестийн бичсэн юу ч `~/.local/state/navigator/navigator.db`-д хүрэхгүй; зөвхөн `main()` файл нээдэг.

## Уралдааны нөхцөлийг (race) илрүүлэх

Хоёр орчны хувьсагч урсгалын хугацааг хатуу болгодог тул азанд найдсан тест зуун ажиллуулалтад нэг удаа биш, үргэлж
бүтэлгүйтнэ:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` нь урсгалын санд (thread pool) илгээсэн бүх зүйлийг (`asyncio.to_thread`,
  `Background`) болон navkit, navml эсвэл Navigator-ийн урсгал бүрийг хойшлуулна. Ямар нэг юм нээх, унших,
  хадгалах эсвэл жагсаах тест бичсэнийхээ дараа үүнийг ажиллуулна.
- `NAVIGATOR_SLOW_SCANS=1` нь самбаруудын хавтас уншилтыг нэмнэ. Зөвхөн үүнтэй хамт бүтэлгүйтдэг тестэд `LISTED`
  хэрэгтэй.

## Жинхэнэ терминал дээр

Хуурамч терминалын харуулж чадахгүй зүйлсийг (raw горим, үнэхээр илгээгдсэн escape кодууд, `SIGWINCH`)
`python -m navigator`-ийг pty дээр ажиллуулж тестэлнэ. `tests/test_pty_end_to_end.py` үүнийг хийдэг бөгөөд тусгайлан
хүсээгүй бол алгасагдана:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Загвар нь: pty дээр fork хийж, хэмжээг нь тохируулж, товчны байтуудыг бичиж, буцаж ирснийг уншиж `pyte`-д өгнө.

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

Хүүхэд процесст өөрийн `--database` ба `--config`, мөн `HOME` болон `XDG_*` нь түр хавтас руу заасан орчин өгнө,
тэгвэл таны юунд ч хүрэхгүй.
