<!-- source: f02053352a6d -->
# Тестування

Тести Navigator запускають справжній застосунок без екрана: фальшивий термінал записує те, що було б намальовано, а
події надсилаються в цикл, а не набираються з клавіатури. Усе описане тут є в [`navigator.testing`](../../reference/navigator/testing.md),
який `tests/conftest.py` реекспортує, а плагіни імпортують напряму.

## Запуск тестів

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` завершується з кодом 0 за будь-якого результату: читайте підсумковий рядок.

## Navigator без екрана

Створіть `Navigator` із [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) і передайте його
[`run_app()`](../../reference/navigator/testing.md#run_app) разом зі списком дій. `run_app` запускає цикл, виконує
дії по черзі, потім завершує застосунок і повертається.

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

У власному наборі тестів Navigator автоматичні фікстури (autouse) у `tests/conftest.py` уже роблять те, що робить
`Sandbox` (порожня база даних `:memory:`, налаштування за замовчуванням, каталоги XDG у `tmp_path`, жодних підписників
хуків), тож тест там лише створює застосунок:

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

## Дії

Кожна дія — одне з такого:

| Дія | Що робить `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | надсилає її, потім чекає, доки її оброблять і намалюють |
| функція, що приймає застосунок | викликає її в циклі, потім чекає так само |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | чекає, доки `predicate(app)` не стане істинним; після тайм-ауту тест провалюється |

Клавіші називаються так, як у таблицях клавіш: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Набраному символу потрібен його текст: `KeyEvent("n", "n")`.

Події, надіслані з однієї функції, потрапляють в один пакет — так і перевіряють правило «один кадр на пакет». Виняток
у дії провалює тест із цим винятком. `run_app` повертає те, що було передано в `app.exit(result)`.

## Очікування роботи в потоці

`run_app` чекає на надіслані події, але не на роботу, яку подія лише запустила: читання файлу, копіювання, діалог,
який запустив обробник. Чекайте на результат за допомогою `Until`, а не вгаданою кількістю порожніх кроків.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): усі завдання, які запустив `spawn`, завершилися. Не для
  діалогу, залишеного відкритим, — той сам ніколи не завершиться.
- [`LISTED`](../../reference/navigator/testing.md#listed): список кожної панелі вже прочитано. Використовуйте його
  після переміщення панелі, зміни сортування або заповнення її результатами пошуку.
- `app.modal` — діалог зверху або None.

## Як керувати циклом самому

Для довшої розмови із застосунком запустіть `run_async()` у власній співпрограмі й чекайте за допомогою
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
і [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` чекає, доки кожну надіслану подію не буде оброблено й намальовано: на це варто чекати, коли клавіша
не має змінити нічого видимого.

## Тестування віджета або моделі напряму

Без запущеного циклу чергу реактивних ефектів ніхто не спорожнює. Тест, що змінює модель віджета напряму, викликає
[`settle()`](../../reference/navigator/testing.md#settle) між дією та перевіркою, як це робив би цикл між пакетами:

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

Ефекти віджета запускаються в `mounted()`, тож спершу він має бути в живому дереві: зробіть його кореневим віджетом
`Application` на фальшивому терміналі.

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

Тестам, що проходять через `run_app`, `settle()` ніколи не потрібен. Щоб викликати один асинхронний обробник
напряму, `awaited(coro)` виконує його до кінця.

## Кадри чи рендери

`FakeTerminal.frames` отримує один запис на кожне скидання буфера, яке щось вивело; `FakeTerminal.painted` — усі
вони разом. Власний лічильник рендерів віджета — це кількість проходів малювання. Прохід, який не змінює жодної
клітинки, нічого не виводить, тож ці два числа різняться: перевіряйте те, яке маєте на увазі.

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

`FakeTerminal` також записує, що застосунок просить у термінала: `bells`, `clipboard`, `notifications`, `title`.

## База даних у тестах

Кожен тест отримує порожню базу даних `:memory:` (фікстура `_fresh_database`; `Sandbox` робить те саме). Моделі
використовуються так само, як у застосунку, — через їхній клас:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ніщо, що записує тест, не потрапляє до `~/.local/state/navigator/navigator.db`; файл відкриває лише `main()`.

## Як виявити гонки

Дві змінні середовища роблять час виконання потоків ворожим, тож тест, який покладається на везіння, провалюється
щоразу, а не один раз на сотню запусків:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` затримує все, що надсилається до пулу потоків (`asyncio.to_thread`, `Background`),
  і кожен потік navkit, navml або Navigator. Запускайте з нею після написання тесту, який щось відкриває, читає,
  зберігає або перелічує.
- `NAVIGATOR_SLOW_SCANS=1` додає до цього сканування каталогів панелями. Тесту, що провалюється лише з нею, потрібен
  `LISTED`.

## На справжньому терміналі

Те, чого не може показати фальшивий термінал (сирий режим, справді надіслані escape-коди, `SIGWINCH`), тестують,
запускаючи `python -m navigator` на pty. Це робить `tests/test_pty_end_to_end.py`, і його пропускають, якщо не
попросити явно:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Схема така: fork на pty, задати його розмір, записати байти клавіш, прочитати те, що повертається, і передати це в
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

Дайте дочірньому процесу власні `--database` і `--config`, а також середовище, у якому `HOME` і `XDG_*` вказують на
тимчасовий каталог, щоб він не торкався нічого вашого.
