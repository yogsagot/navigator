<!-- source: f02053352a6d -->
# Тестирање

Тестови програма Navigator покрећу праву апликацију без екрана (headless): лажни терминал бележи оно што би било исцртано, а догађаји се шаљу петљи уместо да се куцају. Све што је овде описано налази се у [`navigator.testing`](../../reference/navigator/testing.md), који `tests/conftest.py` поново извози, а прикључци га директно увозе.

## Покретање тестова

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` излази са 0 какав год да је резултат: прочитајте ред са сажетком.

## Navigator без екрана

Направите `Navigator` са [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) и предајте га функцији [`run_app()`](../../reference/navigator/testing.md#run_app) са списком радњи. `run_app` покреће петљу, примењује радње редом, затим затвара апликацију и враћа се.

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

Унутар сопственог скупа тестова програма Navigator, autouse fixture-и у `tests/conftest.py` већ раде оно што ради `Sandbox` (празна `:memory:` база података, подразумевана подешавања, XDG фасцикле унутар `tmp_path`, без претплатника на куке), па тест тамо само прави апликацију:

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

## Радње

Свака радња је једно од следећег:

| Радња | Шта `run_app` ради |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | шаље га, затим чека да буде обрађен и исцртан |
| позивни објекат који прима апликацију | позива га у петљи, затим чека на исти начин |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | чека док `predicate(app)` не буде испуњен; после истека времена тест пада |

Тастери се именују као у табелама тастера: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Откуцаном знаку треба његов текст: `KeyEvent("n", "n")`.

Догађаји послати из једног позивног објекта завршавају у једној групи (batch), и тако се тестира „један кадар по групи“. Изузетак у радњи обара тест са тим изузетком. `run_app` враћа оно што је дато функцији `app.exit(result)`.

## Чекање на посао у нити

`run_app` чека на послате догађаје, а не на посао који је догађај само започео: читање датотеке, копирање, дијалог који је руковалац покренуо. На резултат чекајте помоћу `Until`, никада погођеним бројем празних корака.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): сваки задатак који је `spawn` покренуо је завршен. Није за дијалог остављен отворен, јер се он никада не завршава сам од себе.
- [`LISTED`](../../reference/navigator/testing.md#listed): сваки списак панела је стигао. Користите га после померања панела, поновног сортирања или пуњења резултатима претраге.
- `app.modal` је дијалог на врху, или None.

## Сопствено управљање петљом

За дужи разговор са апликацијом, покрените `run_async()` у сопственој корутини и чекајте помоћу [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) и [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` чека док сваки послати догађај не буде обрађен и исцртан: на то се чека када тастер не би требало да промени ништа видљиво.

## Директно тестирање виџета или модела

Без покренуте петље, ништа не празни ред реактивних ефеката. Тест који директно мења модел виџета позива [`settle()`](../../reference/navigator/testing.md#settle) између радње и провере, као што би петља урадила између група:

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

Ефекти виџета почињу у `mounted()`, па он прво мора бити у живом стаблу: учините га кореном неке `Application` на лажном терминалу.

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

Тестовима који иду кроз `run_app` никада не треба `settle()`. Да бисте директно позвали један async руковалац, `awaited(coro)` га извршава до краја.

## Кадрови или исцртавања

`FakeTerminal.frames` добија по један унос за свако пражњење које је нешто записало; `FakeTerminal.painted` су сви они спојени. Сопствени бројач исцртавања виџета је број пролаза исцртавања. Пролаз који не мења ниједну ћелију не записује ништа, па се ова два броја разликују: проверавајте онај на који мислите.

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

`FakeTerminal` бележи и оно што апликација тражи од терминала: `bells`, `clipboard`, `notifications`, `title`.

## База података у тестовима

Сваки тест добија празну `:memory:` базу података (fixture `_fresh_database`; `Sandbox` ради исто). Модели се користе као у апликацији, преко своје класе:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ништа што тест запише не стиже до `~/.local/state/navigator/navigator.db`; само `main()` отвара датотеку.

## Откривање трка

Две променљиве окружења чине време нити непријатељским, па тест који рачуна на срећу пада сваки пут уместо једном у сто покретања:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` одлаже све што се шаље скупу нити (`asyncio.to_thread`, `Background`) и сваку нит из navkit-а, navml-а или програма Navigator. Покрените га после писања теста који отвара, чита, чува или излистава било шта.
- `NAVIGATOR_SLOW_SCANS=1` додаје и читања фасцикли у панелима. Тесту који пада само са њим треба `LISTED`.

## На правом терминалу

Оно што лажни терминал не може да покаже (raw режим, стварно послате escape секвенце, `SIGWINCH`) тестира се покретањем `python -m navigator` на pty-ју. `tests/test_pty_end_to_end.py` то ради и прескаче се осим ако се изричито не затражи:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Образац: fork на pty-ју, постављање његове величине, уписивање бајтова тастера, читање онога што се врати и прослеђивање тога `pyte`-у.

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

Дајте процесу-детету сопствене `--database` и `--config`, и окружење чији `HOME` и `XDG_*` показују у привремену фасциклу, да не би дирао ништа ваше.
