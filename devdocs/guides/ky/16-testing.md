<!-- source: f02053352a6d -->
# Тестирлөө

Navigator'дун тесттери чыныгы тиркемени экрансыз (headless) иштетет: жасалма терминал эмне тартыла турганын жазып
алат, ал эми окуялар терилбейт, циклге жөнөтүлөт. Бул жердегинин баары
[`navigator.testing`](../../reference/navigator/testing.md) ичинде; аны `tests/conftest.py` кайра экспорттойт,
плагиндер түз импорттойт.

## Тесттерди иштетүү

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` натыйжага карабастан 0 менен чыгат: жыйынтык сабын окуңуз.

## Экрансыз Navigator

`Navigator` классын [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) менен түзүп, аны аракеттердин
тизмеси менен [`run_app()`](../../reference/navigator/testing.md#run_app) функциясына бериңиз. `run_app` циклди
иштетет, аракеттерди ирети менен аткарат, андан кийин тиркемеден чыгып, кайтат.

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

Navigator'дун өз тесттер топтомунда `tests/conftest.py` ичиндеги autouse фикстуралары `Sandbox` кылган нерсени
мурунтан эле аткарат (бош `:memory:` маалымат базасы, демейки жөндөөлөр, `tmp_path` ичиндеги XDG папкалары, хуктардын
жазылуучулары жок), ошондуктан ал жердеги тест тиркемени гана түзөт:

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

## Аракеттер

Ар бир аракет төмөнкүлөрдүн бири:

| Аракет | `run_app` эмне кылат |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | аны жөнөтөт, андан кийин ал иштетилип, тартылганча күтөт |
| тиркемени аргумент катары алган чакырылуучу объект | аны циклде чакырат, андан кийин ошондой эле күтөт |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` аткарылганча күтөт; убакыт чеги өткөндөн кийин тест кулайт |

Баскычтар баскычтар таблицаларындагыдай аталат: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Терилген белгиге анын тексти керек: `KeyEvent("n", "n")`.

Бир чакырылуучу объекттен жөнөтүлгөн окуялар бир пакетке түшөт, «бир пакетке бир кадр» ушундайча текшерилет.
Аракеттеги өзгөчө кырдаал тестти ошол өзгөчө кырдаал менен кулатат. `run_app` `app.exit(result)` чакыруусуна
берилген маанини кайтарат.

## Агымдагы ишти күтүү

`run_app` жөнөтүлгөн окуяларды күтөт, окуя баштап гана койгон ишти эмес: файлды окуу, көчүрүү, иштеткич ишке
киргизген диалог. Натыйжаны `Until` менен күтүңүз, эч качан божомолдонгон бош кадамдардын саны менен эмес.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` баштаган ар бир тапшырма бүттү. Ачык калган диалог
  үчүн эмес, ал өзүнөн өзү эч качан бүтпөйт.
- [`LISTED`](../../reference/navigator/testing.md#listed): ар бир панелдин тизмеси келди. Аны панелди жылдыргандан,
  кайра сорттогондон же издөө менен толтургандан кийин колдонуңуз.
- `app.modal` -- эң үстүндөгү диалог же None.

## Циклди өзүңүз башкаруу

Тиркеме менен узагыраак «сүйлөшүү» үчүн `run_async()` методун өз корутинаңызда иштетип,
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) жана
[`handled()`](../../reference/navigator/testing.md#handled) менен күтүңүз:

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

`handled(app)` ар бир жөнөтүлгөн окуя иштетилип, тартылганча күтөт: баскыч көрүнгөн эч нерсени өзгөртпөшү керек
болгондо ушуну күтүү керек.

## Виджетти же моделди түз тестирлөө

Иштеп жаткан цикл болбосо, реактивдүү эффекттердин кезегин эч ким бошотпойт. Виджеттин моделин түз өзгөрткөн тест
аракет менен текшерүүнүн ортосунда [`settle()`](../../reference/navigator/testing.md#settle) чакырат, цикл пакеттердин
ортосунда кылгандай:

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

Виджеттин эффекттери `mounted()` ичинде башталат, ошондуктан ал алгач жандуу даракта болушу керек: аны жасалма
терминалдагы `Application` тиркемесинин тамыры кылыңыз.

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

`run_app` аркылуу өткөн тесттерге `settle()` эч качан керек эмес. Бир async иштеткичти түз чакыруу үчүн
`awaited(coro)` аны аягына чейин аткарат.

## Кадрлар же рендерлер

`FakeTerminal.frames` бир нерсе жазган ар бир flush үчүн бир жазуу алат; `FakeTerminal.painted` -- алардын баары
бириктирилген. Виджеттин өз рендер санагы -- тартуу өтүүлөрүнүн саны. Бир да уячаны өзгөртпөгөн өтүү эч нерсе
жазбайт, ошондуктан экөө айырмаланат: өзүңүз айткыңыз келгенин текшериңиз.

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

`FakeTerminal` тиркеме терминалдан эмне сураганын да жазып алат: `bells`, `clipboard`, `notifications`, `title`.

## Тесттердеги маалымат базасы

Ар бир тест бош `:memory:` маалымат базасын алат (`_fresh_database` фикстурасы; `Sandbox` да ошону кылат). Моделдер
тиркемедегидей, класстары аркылуу колдонулат:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Тест жазган эч нерсе `~/.local/state/navigator/navigator.db` файлына жетпейт; файлды `main()` гана ачат.

## Жарыштарды табуу

Эки чөйрө өзгөрмөсү агымдардын убактысын душмандай кылат, ошондо ийгиликке таянган тест жүз иштетүүнүн биринде
эмес, ар дайым кулайт:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` агымдар пулуна жөнөтүлгөндүн баарын (`asyncio.to_thread`, `Background`) жана
  navkit'тин, navml'дин же Navigator'дун ар бир агымын кечиктирет. Аны бир нерсени ачкан, окуган, сактаган же
  тизмелеген тест жазгандан кийин иштетиңиз.
- `NAVIGATOR_SLOW_SCANS=1` панелдердин папкаларды сканерлөөсүн да кошот. Ушуну менен гана кулаган тестке `LISTED`
  керек.

## Чыныгы терминалда

Жасалма терминал көрсөтө албаган нерсе (raw режими, чындап жөнөтүлгөн escape-коддор, `SIGWINCH`) pty'да
`python -m navigator` иштетүү менен текшерилет. `tests/test_pty_end_to_end.py` ушуну кылат жана суралбаса өткөрүп
жиберилет:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Үлгү: pty'да fork кылуу, анын өлчөмүн коюу, баскычтардын байттарын жазуу, кайтып келгенди окуп, `pyte` ичине берүү.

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

Балага өзүнүн `--database` жана `--config` параметрлерин, ошондой эле `HOME` жана `XDG_*` убактылуу папканы
көрсөткөн чөйрөнү бериңиз, ошондо ал сиздин эч нерсеңизге тийбейт.
