<!-- source: f02053352a6d -->
# Тэсціраванне

Тэсты Navigator запускаюць сапраўдную праграму без экрана (headless): фіктыўны тэрмінал запісвае тое, што было б
намалявана, а падзеі адпраўляюцца ў цыкл, а не набіраюцца з клавіятуры. Усё апісанае тут ёсць у
[`navigator.testing`](../../reference/navigator/testing.md), які `tests/conftest.py` рээкспартуе, а плагіны
імпартуюць напрамую.

## Запуск тэстаў

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` завяршаецца з кодам 0 пры любым выніку: чытайце выніковы радок.

## Navigator без экрана

Стварыце `Navigator` з [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) і перадайце яго ў
[`run_app()`](../../reference/navigator/testing.md#run_app) разам са спісам дзеянняў. `run_app` запускае цыкл,
выконвае дзеянні па чарзе, потым завяршае праграму і вяртаецца.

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

У тэстах самога Navigator аўтаматычныя (autouse) фікстуры ў `tests/conftest.py` ужо робяць тое, што робіць
`Sandbox` (пустая база даных `:memory:`, налады па змаўчанні, тэчкі XDG у `tmp_path`, ніякіх падпісчыкаў на хукі),
таму тэсту там дастаткова стварыць праграму:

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

## Дзеянні

Кожнае дзеянне — адно з наступных:

| Дзеянне | Што робіць `run_app` |
|---|---|
| падзея `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | адпраўляе яе, потым чакае, пакуль яна будзе апрацавана і намалявана |
| выклікальны аб'ект, які прымае праграму | выклікае яго ў цыкле, потым чакае гэтак жа |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | чакае, пакуль `predicate(app)` не стане праўдзівым; пасля тайм-аўту тэст не праходзіць |

Клавішы называюцца так, як у табліцах клавіш: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Набранаму сімвалу патрэбны яго тэкст: `KeyEvent("n", "n")`.

Падзеі, адпраўленыя з аднаго выклікальнага аб'екта, трапляюць у адзін пакет — так і правяраецца «адзін кадр на
пакет». Выключэнне ў дзеянні праваліць тэст з гэтым выключэннем. `run_app` вяртае тое, што было перададзена ў
`app.exit(result)`.

## Чаканне працы ў патоку

`run_app` чакае адпраўленыя падзеі, але не працу, якую падзея толькі запусціла: чытанне файла, капіраванне, дыялог,
які запусціў апрацоўшчык. Чакайце вынік праз `Until`, ніколі не праз угаданую колькасць пустых крокаў.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): кожная задача, якую запусціў `spawn`, скончылася. Не для
  дыялогу, які застаўся адкрытым: ён ніколі не завершыцца сам.
- [`LISTED`](../../reference/navigator/testing.md#listed): спіс кожнай панэлі прачытаны. Выкарыстоўвайце пасля
  перамяшчэння панэлі, яе перасартавання або запаўнення вынікамі пошуку.
- `app.modal` — дыялог зверху або None.

## Кіраванне цыклам самастойна

Для больш доўгай размовы з праграмай запусціце `run_async()` ва ўласнай каруціне і чакайце з дапамогай
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) і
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

`handled(app)` чакае, пакуль кожная адпраўленая падзея не будзе апрацавана і намалявана: гэта тое, чаго варта
чакаць, калі клавіша не павінна змяніць нічога бачнага.

## Тэсціраванне віджэта або мадэлі напрамую

Без запушчанага цыкла чаргу рэактыўных эфектаў ніхто не разбірае. Тэст, які мяняе мадэль віджэта напрамую, выклікае
[`settle()`](../../reference/navigator/testing.md#settle) паміж дзеяннем і праверкай, як цыкл рабіў бы паміж
пакетамі:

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

Эфекты віджэта пачынаюцца ў `mounted()`, таму спачатку ён павінен быць у жывым дрэве: зрабіце яго каранёвым
віджэтам `Application` на фіктыўным тэрмінале.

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

Тэстам, якія праходзяць праз `run_app`, `settle()` ніколі не патрэбны. Каб выклікаць адзін асінхронны апрацоўшчык
напрамую, `awaited(coro)` выконвае яго да канца.

## Кадры або праходы рэндэрынгу

`FakeTerminal.frames` атрымлівае адзін запіс на кожны flush, які нешта запісаў; `FakeTerminal.painted` — усе яны
разам. Уласны лічыльнік рэндэрынгу віджэта — гэта колькасць праходаў малявання. Праход, які не змяняе ніводнай
ячэйкі, нічога не запісвае, таму гэтыя два лікі адрозніваюцца: правярайце той, які маеце на ўвазе.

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

`FakeTerminal` таксама запісвае, што праграма просіць у тэрмінала: `bells`, `clipboard`, `notifications`, `title`.

## База даных у тэстах

Кожны тэст атрымлівае пустую базу даных `:memory:` (фікстура `_fresh_database`; `Sandbox` робіць тое ж самае).
Мадэлі выкарыстоўваюцца як у праграме, праз іх клас:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Нічога з таго, што піша тэст, не трапляе ў `~/.local/state/navigator/navigator.db`; файл адкрывае толькі `main()`.

## Выяўленне гонак

Дзве зменныя асяроддзя робяць час патокаў варожым, і тэст, які разлічвае на поспех, не праходзіць кожны раз, а не
адзін раз на сто запускаў:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` затрымлівае ўсё, што адпраўляецца ў пул патокаў (`asyncio.to_thread`,
  `Background`), і кожны паток navkit, navml або Navigator. Запускайце з ёй пасля напісання тэсту, які нешта
  адкрывае, чытае, захоўвае або пералічвае.
- `NAVIGATOR_SLOW_SCANS=1` дадае сканаванне тэчак панэлямі. Тэсту, які не праходзіць толькі з ёй, патрэбны `LISTED`.

## На сапраўдным тэрмінале

Тое, чаго фіктыўны тэрмінал паказаць не можа (рэжым raw, escape-паслядоўнасці, якія сапраўды адпраўляюцца,
`SIGWINCH`), тэсціруецца запускам `python -m navigator` на pty. `tests/test_pty_end_to_end.py` робіць гэта і
прапускаецца, калі гэтага не папрасіць:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Схема: fork на pty, задаць яго памер, запісаць байты клавіш, прачытаць тое, што вяртаецца, і перадаць гэта ў `pyte`.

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

Дайце даччынаму працэсу ўласныя `--database` і `--config`, а таксама асяроддзе, у якім `HOME` і `XDG_*` паказваюць
у часовую тэчку, каб ён не закрануў нічога вашага.
