<!-- source: f02053352a6d -->
# Tesztelés

A Navigator tesztjei a valódi alkalmazást képernyő nélkül (headless) futtatják: egy hamis terminál rögzíti, mi rajzolódna ki, az eseményeket pedig gépelés helyett az eseményhurokba küldik. Minden itt leírt a [`navigator.testing`](../../reference/navigator/testing.md) modulban van, amelyet a `tests/conftest.py` újraexportál, a bővítmények pedig közvetlenül importálnak.

## A tesztek futtatása

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

A `pytest | tail` az eredménytől függetlenül 0 állapottal lép ki: olvassa el az összegző sort.

## Képernyő nélküli Navigator

Hozza létre a `Navigator` példányt egy [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) terminállal, és adja át a [`run_app()`](../../reference/navigator/testing.md#run_app) függvénynek egy műveletlistával együtt. A `run_app` elindítja az eseményhurkot, sorban végrehajtja a műveleteket, majd kilépteti az alkalmazást, és visszatér.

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

A Navigator saját tesztkészletén belül a `tests/conftest.py` autouse fixture-jei már elvégzik azt, amit a `Sandbox` (üres `:memory:` adatbázis, alapértelmezett beállítások, XDG-könyvtárak a `tmp_path` alatt, hook-feliratkozók nélkül), így ott egy teszt csak felépíti az alkalmazást:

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

## Műveletek

Minden művelet a következők egyike:

| Művelet | Mit tesz a `run_app` |
|---|---|
| egy `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | elküldi, majd megvárja, amíg kezelik és kirajzolják |
| az alkalmazást argumentumként kapó hívható objektum | meghívja az eseményhurkon, majd ugyanígy vár |
| egy [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | addig vár, amíg a `predicate(app)` teljesül; az időkorlát után a teszt elbukik |

A billentyűk neve ugyanaz, mint a billentyűtáblákban: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. A begépelt karakterhez a szövege is kell: `KeyEvent("n", "n")`.

Az egyetlen hívható objektumból küldött események egy kötegbe kerülnek, így tesztelhető a „kötegenként egy képkocka” viselkedés. Egy műveletben keletkezett kivétel ezzel a kivétellel buktatja el a tesztet. A `run_app` azt adja vissza, amit az `app.exit(result)` kapott.

## Várakozás egy szálon futó munkára

A `run_app` a küldött eseményekre vár, nem arra a munkára, amelyet egy esemény csak elindított: egy fájl beolvasására, egy másolásra, egy kezelő által elindított párbeszédablakra. Az eredményre várjon az `Until` segítségével, soha ne egy saccolt számú üres lépéssel.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): minden feladat, amelyet a `spawn` indított, befejeződött. Nem nyitva hagyott párbeszédablakra való, amely magától sosem fejeződik be.
- [`LISTED`](../../reference/navigator/testing.md#listed): minden panel listája megérkezett. Egy panel áthelyezése, újrarendezése vagy keresési eredménnyel való feltöltése után használja.
- Az `app.modal` a legfelső párbeszédablak, vagy None.

## Az eseményhurok saját kezű vezérlése

Az alkalmazással folytatott hosszabb párbeszédhez futtassa a `run_async()` metódust a saját korutinjában, és várjon a [`started()`](../../reference/navigator/testing.md#started), a [`wait_until()`](../../reference/navigator/testing.md#wait_until) és a [`handled()`](../../reference/navigator/testing.md#handled) segítségével:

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

A `handled(app)` addig vár, amíg minden küldött eseményt kezeltek és kirajzoltak: erre kell várni, ha egy billentyűnek a várakozás szerint semmi láthatót nem szabad megváltoztatnia.

## Widget vagy modell közvetlen tesztelése

Futó eseményhurok nélkül semmi sem üríti a reaktív effektek sorát. Az a teszt, amely közvetlenül módosítja egy widget modelljét, a cselekvés és az ellenőrzés között meghívja a [`settle()`](../../reference/navigator/testing.md#settle) függvényt, ahogy az eseményhurok tenné a kötegek között:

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

Egy widget effektjei a `mounted()` metódusban indulnak, ezért előbb élő fában kell lennie: tegye egy hamis terminálon futó `Application` gyökerévé.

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

A `run_app` segítségével futó teszteknek sosincs szükségük a `settle()` hívásra. Egyetlen aszinkron kezelő közvetlen meghívásához az `awaited(coro)` végigfuttatja azt.

## Képkockák vagy renderelések

A `FakeTerminal.frames` minden olyan kiürítéskor kap egy bejegyzést, amely írt valamit; a `FakeTerminal.painted` ezek összefűzése. Egy widget saját renderelésszámlálója a rajzolási menetek száma. Az a menet, amely egyetlen cellát sem változtat, semmit sem ír, így a kettő eltér: arra vonatkozóan ellenőrizzen, amelyikre gondol.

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

A `FakeTerminal` azt is rögzíti, mit kér egy alkalmazás a termináltól: `bells`, `clipboard`, `notifications`, `title`.

## Az adatbázis a tesztekben

Minden teszt egy üres `:memory:` adatbázist kap (a `_fresh_database` fixture; a `Sandbox` ugyanezt teszi). A modelleket ugyanúgy használják, mint az alkalmazásban, az osztályukon keresztül:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Semmi, amit egy teszt ír, nem jut el a `~/.local/state/navigator/navigator.db` fájlig; csak a `main()` nyit meg fájlt.

## Versenyhelyzetek felderítése

Két környezeti változó ellenségessé teszi a szálak időzítését, így a szerencsére hagyatkozó teszt minden alkalommal elbukik, nem pedig százból egyszer:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- A `NAVIGATOR_SLOW_THREADS=SECONDS` késlelteti mindazt, ami szálkészletbe kerül (`asyncio.to_thread`, `Background`), és a navkit, a navml vagy a Navigator minden szálát. Futtassa, miután olyan tesztet írt, amely bármit megnyit, beolvas, ment vagy listáz.
- A `NAVIGATOR_SLOW_SCANS=1` a panelek könyvtárolvasásait is hozzáveszi. Az a teszt, amely csak ezzel bukik el, egy `LISTED` várakozást igényel.

## Valódi terminálon

Amit egy hamis terminál nem tud megmutatni (nyers mód, a ténylegesen elküldött escape-kódok, `SIGWINCH`), azt a `python -m navigator` egy pty-n való futtatásával tesztelik. A `tests/test_pty_end_to_end.py` ezt teszi, és kihagyásra kerül, hacsak nem kérik kifejezetten:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

A minta: fork egy pty-n, a méretének beállítása, billentyűbájtok írása, a visszaérkező adat kiolvasása és átadása a `pyte` számára.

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

Adjon a gyermekfolyamatnak saját `--database` és `--config` értéket, valamint olyan környezetet, amelynek `HOME` és `XDG_*` változói egy ideiglenes könyvtárba mutatnak, így semmihez sem nyúl, ami az Öné.
