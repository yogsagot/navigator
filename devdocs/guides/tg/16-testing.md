<!-- source: f02053352a6d -->
# Санҷиш

Санҷишҳои Navigator барномаи воқеиро бе экран (headless) иҷро мекунанд: терминали сохта он чиро, ки бояд кашида мешуд, сабт мекунад, ва ҳодисаҳо ба ҷои чоп шудан ба давр фиристода мешаванд. Ҳама чизи ин ҷо дар [`navigator.testing`](../../reference/navigator/testing.md) аст, ки `tests/conftest.py` онро аз нав содир мекунад ва плагинҳо бевосита ворид мекунанд.

## Иҷрои санҷишҳо

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` новобаста аз натиҷа бо рамзи 0 анҷом меёбад: сатри хулосаро хонед.

## Navigator бе экран

`Navigator`-ро бо [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) созед ва онро бо рӯйхати амалҳо ба [`run_app()`](../../reference/navigator/testing.md#run_app) диҳед. `run_app` даврро оғоз мекунад, амалҳоро бо тартиб иҷро мекунад, баъд аз барнома мебарояд ва бармегардад.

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

Дар маҷмӯи санҷишҳои худи Navigator фикстураҳои autouse дар `tests/conftest.py` аллакай он чиро, ки `Sandbox` мекунад, иҷро мекунанд (пойгоҳи холии `:memory:`, танзимоти пешфарз, ҷузвдонҳои XDG дар зери `tmp_path`, бе обуначиёни хукҳо), бинобар ин санҷиш дар он ҷо танҳо барномаро месозад:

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

## Амалҳо

Ҳар амал яке аз инҳост:

| Амал | Он чи `run_app` мекунад |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | онро мефиристад, баъд интизор мешавад, то он коркард ва кашида шавад |
| объекти фарохонишаванда, ки барномаро мегирад | онро дар давр фарохонӣ мекунад, баъд ҳамон тавр интизор мешавад |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | интизор мешавад, то `predicate(app)` дуруст шавад; пас аз гузаштани мӯҳлат санҷишро ноком мекунад |

Тугмаҳо мисли ҷадвалҳои тугмаҳо ном бурда мешаванд: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Аломати чопшуда матни худро талаб мекунад: `KeyEvent("n", "n")`.

Ҳодисаҳое, ки аз як объекти фарохонишаванда фиристода мешаванд, ба як даста меафтанд, ва ҳамин тавр «як кадр барои ҳар даста» санҷида мешавад. Истисно дар амал санҷишро бо ҳамон истисно ноком мекунад. `run_app` он чиро бармегардонад, ки ба `app.exit(result)` дода шуда буд.

## Интизории кор дар ришта

`run_app` ҳодисаҳои фиристодашударо интизор мешавад, на кореро, ки ҳодиса танҳо оғоз кардааст: хондани файл, нусхабардорӣ, равзанаи гуфтугӯе, ки коркардкунанда оғоз кардааст. Натиҷаро бо `Until` интизор шавед, ҳеҷ гоҳ бо шумораи тахминии қадамҳои холӣ.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): ҳар вазифае, ки `spawn` оғоз кардааст, анҷом ёфтааст. На барои равзанаи гуфтугӯи кушода мондашуда, ки худ ба худ ҳеҷ гоҳ анҷом намеёбад.
- [`LISTED`](../../reference/navigator/testing.md#listed): рӯйхати ҳар панел расидааст. Онро пас аз ба ҷои дигар бурдани панел, аз нав мураттаб кардани он ё пур кардани он бо ҷустуҷӯ истифода баред.
- `app.modal` равзанаи гуфтугӯи болотарин аст, ё None.

## Идора кардани давр худатон

Барои муоширати дарозтар бо барнома `run_async()`-ро дар корутинаи худ иҷро кунед ва бо [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) ва [`handled()`](../../reference/navigator/testing.md#handled) интизор шавед:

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

`handled(app)` интизор мешавад, то ҳар ҳодисаи фиристодашуда коркард ва кашида шавад: он чизе, ки бояд интизор шуд, вақте ки тугма набояд ягон чизи намоёнро тағйир диҳад.

## Санҷиши бевоситаи виҷет ё модел

Бе даври коркунанда ҳеҷ чиз навбати эффектҳои реактивиро холӣ намекунад. Санҷише, ки модели виҷетро бевосита тағйир медиҳад, байни амал ва тасдиқ (assert) [`settle()`](../../reference/navigator/testing.md#settle)-ро фарохонӣ мекунад, чунон ки давр байни дастаҳо мекунад:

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

Эффектҳои виҷет дар `mounted()` оғоз мешаванд, бинобар ин он аввал бояд дар дарахти зинда бошад: онро решаи `Application` дар терминали сохта кунед.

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

Санҷишҳое, ки тавассути `run_app` мегузаранд, ҳеҷ гоҳ ба `settle()` эҳтиёҷ надоранд. Барои бевосита фарохонӣ кардани як коркардкунандаи async, `awaited(coro)` онро то охир иҷро мекунад.

## Кадрҳо ё кашиданҳо

`FakeTerminal.frames` барои ҳар холӣ кардани буфер (flush), ки чизе навиштааст, як сабт мегирад; `FakeTerminal.painted` ҳамаи онҳо якҷояшуда аст. Шумораи кашиданҳои худи виҷет шумораи гузаришҳои кашидан аст. Гузарише, ки ягон ҳуҷайраро тағйир намедиҳад, чизе наменависад, бинобар ин ин ду фарқ мекунанд: он чиро тасдиқ кунед, ки дар назар доред.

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

`FakeTerminal` инчунин он чиро сабт мекунад, ки барнома аз терминал мехоҳад: `bells`, `clipboard`, `notifications`, `title`.

## Пойгоҳи дода дар санҷишҳо

Ҳар санҷиш пойгоҳи холии `:memory:` мегирад (фикстураи `_fresh_database`; `Sandbox` ҳамин корро мекунад). Моделҳо мисли дар барнома, тавассути синфашон истифода мешаванд:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ҳеҷ чизе, ки санҷиш менависад, ба `~/.local/state/navigator/navigator.db` намерасад; танҳо `main()` файлро мекушояд.

## Ошкор кардани пойгаҳо (races)

Ду тағйирёбандаи муҳит вақтбандии риштаҳоро душманона мекунанд, то санҷише, ки ба бахт такя мекунад, на як бор дар сад иҷро, балки ҳар дафъа ноком шавад:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` ҳар чизеро, ки ба ҳавзи риштаҳо (`asyncio.to_thread`, `Background`) фиристода мешавад, ва ҳар риштаи navkit, navml ё Navigator-ро таъхир медиҳад. Онро пас аз навиштани санҷише иҷро кунед, ки чизеро мекушояд, мехонад, нигоҳ медорад ё рӯйхат мекунад.
- `NAVIGATOR_SLOW_SCANS=1` скан кардани ҷузвдонҳои панелҳоро илова мекунад. Санҷише, ки танҳо бо он ноком мешавад, ба `LISTED` эҳтиёҷ дорад.

## Дар терминали воқеӣ

Он чиро, ки терминали сохта нишон дода наметавонад (реҷаи raw, рамзҳои escape-и воқеан фиристодашуда, `SIGWINCH`), бо иҷро кардани `python -m navigator` дар pty месанҷанд. `tests/test_pty_end_to_end.py` инро мекунад ва агар дархост нашавад, гузаронида мешавад:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Намуна: дар pty fork кунед, андозаи онро муқаррар кунед, байтҳои тугмаҳоро нависед, он чиро, ки бармегардад, хонед ва ба `pyte` диҳед.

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

Ба раванди кӯдак `--database` ва `--config`-и худашро диҳед, ва муҳите, ки `HOME` ва `XDG_*`-и он ба ҷузвдони муваққатӣ ишора мекунанд, то он ба ҳеҷ чизи шумо даст нарасонад.
