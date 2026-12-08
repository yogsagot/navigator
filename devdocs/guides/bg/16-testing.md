<!-- source: f02053352a6d -->
# Тестване

Тестовете на Navigator изпълняват истинското приложение без екран (headless): фалшив терминал записва това, което би
било изрисувано, а събитията се изпращат в цикъла, вместо да се въвеждат. Всичко описано тук е в
[`navigator.testing`](../../reference/navigator/testing.md), който `tests/conftest.py` реекспортира, а плъгините
импортират директно.

## Изпълнение на тестовете

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` излиза с код 0 независимо от резултата: прочетете обобщаващия ред.

## Navigator без екран

Създайте `Navigator` с [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) и го подайте на
[`run_app()`](../../reference/navigator/testing.md#run_app) със списък от действия. `run_app` стартира цикъла,
прилага действията по ред, след това затваря приложението и се връща.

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

В собствения тестов пакет на Navigator автоматичните фикстури (autouse fixtures) в `tests/conftest.py` вече правят
това, което прави `Sandbox` (празна база данни `:memory:`, настройки по подразбиране, XDG папки под `tmp_path`, без
абонати на куките), така че там тестът само създава приложението:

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

## Действия

Всяко действие е едно от следните:

| Действие | Какво прави `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | изпраща го, след това чака, докато бъде обработено и изрисувано |
| функция, която приема приложението | извиква я в цикъла, след това чака по същия начин |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | чака, докато `predicate(app)` стане вярно; след изтичане на времето тестът пропада |

Клавишите се назовават както в таблиците с клавиши: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Въведеният знак изисква и текста си: `KeyEvent("n", "n")`.

Събитията, изпратени от една функция, попадат в един пакет; така се тества „един кадър на пакет“. Изключение в
действие проваля теста с това изключение. `run_app` връща това, което е подадено на `app.exit(result)`.

## Изчакване на работа в нишка

`run_app` чака изпратените събития, а не работата, която едно събитие само е започнало: четене на файл, копиране,
диалогов прозорец, пуснат от обработчик. Чакайте резултата с `Until`, никога с отгатнат брой празни стъпки.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): всяка задача, стартирана от `spawn`, е приключила. Не е за
  оставен отворен диалогов прозорец, който никога не приключва сам.
- [`LISTED`](../../reference/navigator/testing.md#listed): списъкът на всеки панел е пристигнал. Използвайте го след
  преместване на панел, пресортирането му или запълването му с търсене.
- `app.modal` е диалоговият прозорец най-отгоре или None.

## Собствено управление на цикъла

За по-дълъг разговор с приложението изпълнете `run_async()` в собствена корутина и чакайте със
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

`handled(app)` чака, докато всяко изпратено събитие бъде обработено и изрисувано: това се чака, когато един клавиш не
трябва да промени нищо видимо.

## Тестване на уиджет или модел директно

Без работещ цикъл нищо не изпразва опашката с реактивни ефекти. Тест, който променя модела на уиджет директно,
извиква [`settle()`](../../reference/navigator/testing.md#settle) между действието и проверката, както би направил
цикълът между пакетите:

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

Ефектите на уиджета стартират в `mounted()`, така че той първо трябва да е в живо дърво: направете го корен на
`Application` върху фалшив терминал.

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

Тестовете, минаващи през `run_app`, никога не се нуждаят от `settle()`. За да извикате директно един асинхронен
обработчик, `awaited(coro)` го изпълнява докрай.

## Кадри или изрисувания

`FakeTerminal.frames` получава по един запис за всяко изпразване на буфера, което е записало нещо;
`FakeTerminal.painted` е всички те, съединени. Собственият брояч на изрисуванията на уиджета е броят на преминаванията
за изрисуване. Преминаване, което не променя нито една клетка, не записва нищо, затова двете се различават:
проверявайте това, което имате предвид.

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

`FakeTerminal` записва и това, което приложението иска от терминала: `bells`, `clipboard`, `notifications`, `title`.

## Базата данни в тестовете

Всеки тест получава празна база данни `:memory:` (фикстурата `_fresh_database`; `Sandbox` прави същото). Моделите се
използват както в приложението, чрез класа си:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Нищо, което тестът записва, не стига до `~/.local/state/navigator/navigator.db`; само `main()` отваря файл.

## Откриване на състезания (race conditions)

Две променливи на средата правят времето на нишките враждебно, така че тест, който разчита на късмет, пропада всеки
път, а не веднъж на сто изпълнения:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` забавя всичко, изпратено в пул от нишки (`asyncio.to_thread`, `Background`), и
  всяка нишка на navkit, navml или Navigator. Пускайте го, след като напишете тест, който отваря, чете, запазва или
  изброява каквото и да е.
- `NAVIGATOR_SLOW_SCANS=1` добавя и сканирането на папките от панелите. Тест, който пропада само с него, се нуждае от
  `LISTED`.

## На истински терминал

Това, което фалшивият терминал не може да покаже (raw режим, реално изпратените escape кодове, `SIGWINCH`), се
тества, като `python -m navigator` се изпълни върху pty. `tests/test_pty_end_to_end.py` прави точно това и се
пропуска, освен ако не е поискано изрично:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Шаблонът: fork върху pty, задаване на размера му, записване на байтовете на клавишите, четене на върнатото и
подаването му на `pyte`.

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

Дайте на дъщерния процес собствени `--database` и `--config` и среда, чиито `HOME` и `XDG_*` сочат към временна
папка, за да не докосне нищо ваше.
