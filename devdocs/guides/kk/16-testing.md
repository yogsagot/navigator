<!-- source: f02053352a6d -->
# Тестілеу

Navigator тесттері нақты қолданбаны экрансыз (headless) іске қосады: жалған терминал не сызылатын еді, соны жазып алады, ал оқиғалар терілмей, циклге жіберіледі. Мұндағының бәрі [`navigator.testing`](../../reference/navigator/testing.md) ішінде; оны `tests/conftest.py` қайта экспорттайды, ал плагиндер тікелей импорттайды.

## Тесттерді іске қосу

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` нәтижеге қарамастан 0 кодымен аяқталады: қорытынды жолды оқыңыз.

## Экрансыз Navigator

`Navigator` данасын [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) арқылы құрып, оны әрекеттер тізімімен бірге [`run_app()`](../../reference/navigator/testing.md#run_app) функциясына беріңіз. `run_app` циклді іске қосады, әрекеттерді ретімен орындайды, содан кейін қолданбадан шығып, қайтады.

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

Navigator-дың өз тесттер жинағында `tests/conftest.py` ішіндегі autouse фикстуралары `Sandbox` істейтінді әлдеқашан орындайды (бос `:memory:` дерекқоры, әдепкі баптаулар, `tmp_path` астындағы XDG бумалары, хук жазылушылары жоқ), сондықтан ондағы тест тек қолданбаны құрады:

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

## Әрекеттер

Әр әрекет мыналардың бірі:

| Әрекет | `run_app` не істейді |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | оны жібереді, содан кейін ол өңделіп, сызылғанша күтеді |
| қолданбаны қабылдайтын шақырылатын нысан (callable) | оны циклде шақырады, содан кейін дәл солай күтеді |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` орындалғанша күтеді; уақыт біткен соң тест сәтсіз аяқталады |

Пернелер пернелер кестелеріндегідей аталады: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Терілген таңбаға оның мәтіні керек: `KeyEvent("n", "n")`.

Бір шақырылатын нысаннан жіберілген оқиғалар бір топтамаға түседі, «бір топтамаға бір кадр» осылай тексеріледі. Әрекеттегі ерекше жағдай тестті сол ерекше жағдаймен сәтсіз аяқтайды. `run_app` `app.exit(result)` функциясына не берілсе, соны қайтарады.

## Ағындағы жұмысты күту

`run_app` жіберілген оқиғаларды күтеді, оқиға тек бастаған жұмысты емес: файлды оқу, көшіру, өңдеуіш іске қосқан диалог. Нәтижені `Until` арқылы күтіңіз, ешқашан болжап алынған бос қадамдар санымен емес.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` бастаған әр тапсырма аяқталды. Ашық қалған диалог үшін емес, ол өздігінен ешқашан аяқталмайды.
- [`LISTED`](../../reference/navigator/testing.md#listed): әр панельдің тізімі келіп жетті. Оны панельді жылжытқаннан, қайта сұрыптағаннан немесе іздеу нәтижесімен толтырғаннан кейін қолданыңыз.
- `app.modal` — ең үстіндегі диалог немесе None.

## Циклді өзіңіз басқару

Қолданбамен ұзағырақ «әңгіме» үшін `run_async()` функциясын өз корутинаңызда іске қосып, [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) және [`handled()`](../../reference/navigator/testing.md#handled) арқылы күтіңіз:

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

`handled(app)` әр жіберілген оқиға өңделіп, сызылғанша күтеді: перне көрінетін ештеңені өзгертпеуі керек болғанда соны күту керек.

## Виджетті немесе модельді тікелей тестілеу

Жұмыс істеп тұрған цикл болмаса, реактивті эффектілер кезегін ешнәрсе босатпайды. Виджеттің моделін тікелей өзгертетін тест, цикл топтамалар арасында істейтіндей, әрекет пен тексерудің арасында [`settle()`](../../reference/navigator/testing.md#settle) шақырады:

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

Виджеттің эффектілері `mounted()` ішінде басталады, сондықтан ол алдымен тірі ағашта болуы керек: оны жалған терминалдағы `Application` түбірі етіңіз.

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

`run_app` арқылы өтетін тесттерге `settle()` ешқашан керек емес. Бір async өңдеуішті тікелей шақыру үшін `awaited(coro)` оны соңына дейін орындайды.

## Кадрлар немесе рендерлер

`FakeTerminal.frames` бір нәрсе жазған әр flush үшін бір жазба алады; `FakeTerminal.painted` — олардың бәрінің біріктірілгені. Виджеттің өз рендер саны — сызу өтулерінің саны. Бірде-бір ұяшықты өзгертпейтін өту ештеңе жазбайды, сондықтан екеуі әр түрлі болады: өзіңіз меңзеп отырғанын тексеріңіз.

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

`FakeTerminal` сондай-ақ қолданбаның терминалдан не сұрайтынын жазып алады: `bells`, `clipboard`, `notifications`, `title`.

## Тесттердегі дерекқор

Әр тест бос `:memory:` дерекқорын алады (`_fresh_database` фикстурасы; `Sandbox` та солай істейді). Модельдер қолданбадағыдай, класы арқылы қолданылады:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Тест жазған ештеңе `~/.local/state/navigator/navigator.db` файлына жетпейді; файлды тек `main()` ашады.

## Жарыс жағдайларын анықтау

Екі орта айнымалысы ағындардың уақытын қолайсыз етеді, сондықтан сәттілікке сенетін тест жүз рет іске қосудың бірінде емес, әр жолы сәтсіз аяқталады:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` ағындар пулына жіберілгеннің бәрін (`asyncio.to_thread`, `Background`) және navkit, navml немесе Navigator ағындарының әрқайсысын кідіртеді. Оны бір нәрсені ашатын, оқитын, сақтайтын немесе тізімдейтін тест жазғаннан кейін іске қосыңыз.
- `NAVIGATOR_SLOW_SCANS=1` панельдердің бумаларды сканерлеуін қосады. Тек сонымен сәтсіз аяқталатын тестке `LISTED` керек.

## Нақты терминалда

Жалған терминал көрсете алмайтынды (raw режимі, шын мәнінде жіберілетін escape-кодтар, `SIGWINCH`) `python -m navigator` командасын pty-да іске қосу арқылы тестілейді. `tests/test_pty_end_to_end.py` осыны істейді және арнайы сұралмаса өткізіліп жіберіледі:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Үлгі: pty-да fork жасау, оның өлшемін орнату, перне байттарын жазу, қайтып келгенді оқып, оны `pyte`-ке беру.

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

Еншілес процеске өзінің `--database` және `--config` мәндерін және `HOME` пен `XDG_*` уақытша бумаға бағытталған ортаны беріңіз, сонда ол сіздікіне ештеңе тигізбейді.
