<!-- source: f02053352a6d -->
# Тестирање

Тестовите на Navigator ја извршуваат вистинската апликација без екран (headless): лажен терминал запишува што би се
исцртало, а настаните се испраќаат во циклусот наместо да се внесуваат. Сè што е тука се наоѓа во
[`navigator.testing`](../../reference/navigator/testing.md), кој `tests/conftest.py` го извезува понатаму, а
приклучоците го увезуваат директно.

## Извршување на тестовите

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` излегува со 0 без оглед на резултатот: прочитајте го збирниот ред.

## Navigator без екран

Изградете `Navigator` со [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) и предајте го на
[`run_app()`](../../reference/navigator/testing.md#run_app) со листа дејства. `run_app` го стартува циклусот, ги
применува дејствата по ред, потоа ја затвора апликацијата и се враќа.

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

Во сопствениот пакет тестови на Navigator, автоматските фикстури во `tests/conftest.py` веќе го прават она што го
прави `Sandbox` (празна `:memory:` база на податоци, стандардни поставки, XDG-папки под `tmp_path`, без претплатници
на куките), па тестот таму само ја гради апликацијата:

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

## Дејства

Секое дејство е едно од:

| Дејство | Што прави `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | го испраќа, потоа чека додека не се обработи и исцрта |
| повикувачка функција што ја зема апликацијата | ја повикува на циклусот, потоа чека на ист начин |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | чека додека `predicate(app)` не важи; го пропаѓа тестот по истекот на времето |

Тастерите се именуваат како во табелите на тастери: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Внесен знак бара свој текст: `KeyEvent("n", "n")`.

Настаните испратени од една функција пристигнуваат во еден пакет, и така се тестира „еден кадар по пакет“. Исклучок
во дејство го пропаѓа тестот со тој исклучок. `run_app` враќа она што му е дадено на `app.exit(result)`.

## Чекање на работа на нишка

`run_app` чека на испратените настани, не на работа што настанот само ја започнал: читање датотека, копирање, дијалог
што го стартувал ракувач. Чекајте на резултатот со `Until`, никогаш со погоден број празни чекори.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): секоја задача што ја стартувал `spawn` завршила. Не за дијалог
  оставен отворен, кој никогаш не завршува сам.
- [`LISTED`](../../reference/navigator/testing.md#listed): листата на секој панел пристигнала. Користете го по
  поместување на панел, повторно подредување или пополнување со пребарување.
- `app.modal` е дијалогот најгоре, или None.

## Сами управувајте со циклусот

За подолг разговор со апликацијата, извршете `run_async()` во ваша корутина и чекајте со
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
и [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` чека додека секој испратен настан не се обработи и исцрта: на тоа треба да се чека кога тастерот не
треба да смени ништо видливо.

## Директно тестирање на виџет или модел

Без циклус што работи, ништо не ја празни редицата на реактивни ефекти. Тест што директно го менува моделот на
виџетот повикува [`settle()`](../../reference/navigator/testing.md#settle) меѓу дејствувањето и проверката, како
што би правел циклусот меѓу пакетите:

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

Ефектите на виџетот почнуваат во `mounted()`, па тој прво мора да биде во живо дрво: направете го корен на
`Application` на лажен терминал.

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

На тестовите што одат преку `run_app` никогаш не им треба `settle()`. За директно да повикате еден асинхрон ракувач,
`awaited(coro)` го извршува до крај.

## Кадри или исцртувања

`FakeTerminal.frames` добива по една ставка за секое празнење што запишало нешто; `FakeTerminal.painted` се сите тие
споени. Сопствениот број исцртувања на виџетот е бројот на поминувања за исцртување. Поминување што не менува ниедна
ќелија не запишува ништо, па двата броја се разликуваат: проверувајте го оној што го мислите.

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

`FakeTerminal` запишува и што бара апликацијата од терминалот: `bells`, `clipboard`, `notifications`, `title`.

## Базата на податоци во тестовите

Секој тест добива празна `:memory:` база на податоци (фикстурата `_fresh_database`; `Sandbox` го прави истото).
Моделите се користат како во апликацијата, преку својата класа:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ништо што тестот запишува не стигнува до `~/.local/state/navigator/navigator.db`; само `main()` отвора датотека.

## Откривање трки

Две променливи на околината го прават времето на нишките непријателско, па тест што смета на среќа паѓа секој пат
наместо еднаш во сто извршувања:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` доцни сè што е испратено во базен на нишки (`asyncio.to_thread`, `Background`) и
  секоја нишка на navkit, navml или Navigator. Извршете го по пишување тест што отвора, чита, зачувува или листа
  нешто.
- `NAVIGATOR_SLOW_SCANS=1` ги додава и скенирањата на папките на панелите. На тест што паѓа само со него му треба
  `LISTED`.

## На вистински терминал

Она што лажниот терминал не може да го покаже (суров режим, вистински испратените escape-секвенци, `SIGWINCH`) се
тестира со извршување на `python -m navigator` на pty. `tests/test_pty_end_to_end.py` го прави тоа и се прескокнува
освен ако не се побара:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Шемата: fork на pty, поставете ја неговата големина, запишете бајти на тастери, прочитајте што се враќа и дајте му го
на `pyte`.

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

Дајте му на детето процес сопствени `--database` и `--config`, и околина чии `HOME` и `XDG_*` покажуваат во
привремена папка, за да не допре ништо ваше.
