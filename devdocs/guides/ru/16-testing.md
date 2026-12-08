<!-- source: f02053352a6d -->
# Тестирование

Тесты Navigator запускают настоящее приложение без экрана (headless): поддельный терминал записывает то, что было бы
нарисовано, а события отправляются в цикл, а не набираются. Всё описанное здесь находится в
[`navigator.testing`](../../reference/navigator/testing.md), который `tests/conftest.py` реэкспортирует, а плагины
импортируют напрямую.

## Запуск тестов

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` завершается с кодом 0 при любом результате: читайте итоговую строку.

## Navigator без экрана

Создайте `Navigator` с [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) и передайте его в
[`run_app()`](../../reference/navigator/testing.md#run_app) вместе со списком действий. `run_app` запускает цикл,
применяет действия по порядку, затем завершает приложение и возвращается.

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

Внутри собственного набора тестов Navigator автоматические (autouse) фикстуры в `tests/conftest.py` уже делают то же,
что `Sandbox` (пустая база данных `:memory:`, параметры по умолчанию, каталоги XDG внутри `tmp_path`, никаких
подписчиков хуков), поэтому тест там только создаёт приложение:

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

Каждое действие — одно из следующих:

| Действие | Что делает `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | отправляет его, затем ждёт, пока оно будет обработано и нарисовано |
| вызываемый объект, принимающий приложение | вызывает его в цикле, затем ждёт так же |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | ждёт, пока не выполнится `predicate(app)`; по истечении времени ожидания тест проваливается |

Клавиши называются так же, как в таблицах клавиш: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Набираемому символу нужен его текст: `KeyEvent("n", "n")`.

События, отправленные из одного вызываемого объекта, попадают в один пакет — так проверяется «один кадр на пакет».
Исключение в действии проваливает тест с этим исключением. `run_app` возвращает то, что было передано в
`app.exit(result)`.

## Ожидание работы в потоке

`run_app` ждёт отправленных событий, но не работы, которую событие только запустило: чтения файла, копирования,
диалога, запущенного обработчиком. Ждите результата с помощью `Until`, никогда — угаданным числом пустых шагов.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): все задачи, запущенные через `spawn`, завершились. Не подходит для
  оставленного открытым диалога, который сам никогда не завершается.
- [`LISTED`](../../reference/navigator/testing.md#listed): списки всех панелей получены. Используйте после перемещения
  панели, её пересортировки или заполнения результатами поиска.
- `app.modal` — диалог на самом верху или None.

## Самостоятельное управление циклом

Для более долгого диалога с приложением запустите `run_async()` в собственной сопрограмме и ждите с помощью
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) и
[`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` ждёт, пока все отправленные события будут обработаны и нарисованы: это то, чего нужно ждать, когда
клавиша не должна менять ничего видимого.

## Прямое тестирование виджета или модели

Без работающего цикла очередь реактивных эффектов никто не разбирает. Тест, который напрямую изменяет модель виджета,
вызывает [`settle()`](../../reference/navigator/testing.md#settle) между действием и проверкой, как это делал бы цикл
между пакетами:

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

Эффекты виджета начинаются в `mounted()`, поэтому он сначала должен оказаться в живом дереве: сделайте его корнем
`Application` на поддельном терминале.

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

Тестам, которые проходят через `run_app`, `settle()` никогда не нужен. Чтобы вызвать один асинхронный обработчик
напрямую, `awaited(coro)` выполняет его до завершения.

## Кадры или отрисовки

`FakeTerminal.frames` получает по одной записи на каждый сброс вывода, который что-то записал; `FakeTerminal.painted` —
все они вместе. Собственный счётчик отрисовок виджета — это число проходов рисования. Проход, который не меняет ни одной
ячейки, ничего не записывает, поэтому эти два числа расходятся: проверяйте то, которое имеете в виду.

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

`FakeTerminal` также записывает, что приложение просит у терминала: `bells`, `clipboard`, `notifications`, `title`.

## База данных в тестах

Каждый тест получает пустую базу данных `:memory:` (фикстура `_fresh_database`; `Sandbox` делает то же самое). Модели
используются так же, как в приложении, — через их класс:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ничто из записанного тестом не попадает в `~/.local/state/navigator/navigator.db`; файл открывает только `main()`.

## Выявление гонок

Две переменные окружения делают тайминг потоков враждебным, так что тест, полагающийся на удачу, проваливается каждый
раз, а не один раз из ста:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` задерживает всё, что отправляется в пул потоков (`asyncio.to_thread`, `Background`),
  и каждый поток navkit, navml или Navigator. Запускайте с ней после написания теста, который что-либо открывает,
  читает, сохраняет или выводит списком.
- `NAVIGATOR_SLOW_SCANS=1` добавляет к этому чтение каталогов панелями. Тесту, который проваливается только с ней, нужен
  `LISTED`.

## На настоящем терминале

То, что поддельный терминал показать не может (режим raw, реально отправляемые escape-последовательности, `SIGWINCH`),
проверяется запуском `python -m navigator` на pty. `tests/test_pty_end_to_end.py` делает это и пропускается, если его
не запросить явно:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Схема: fork на pty, установить его размер, записать байты клавиш, прочитать то, что приходит в ответ, и передать это
`pyte`.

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

Дайте дочернему процессу собственные `--database` и `--config` и окружение, в котором `HOME` и `XDG_*` указывают во
временный каталог, чтобы он не тронул ничего вашего.
