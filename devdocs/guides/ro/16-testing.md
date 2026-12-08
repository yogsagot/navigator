<!-- source: f02053352a6d -->
# Testare

Testele lui Navigator rulează aplicația reală fără ecran (headless): un terminal fals înregistrează ce ar fi desenat,
iar evenimentele sunt trimise buclei în loc să fie tastate. Tot ce apare aici se află în
[`navigator.testing`](../../reference/navigator/testing.md), pe care `tests/conftest.py` îl reexportă și pe care
pluginurile îl importă direct.

## Rularea testelor

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` iese cu 0 oricare ar fi rezultatul: citiți linia de rezumat.

## Un Navigator fără ecran

Construiți `Navigator` cu un [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) și dați-l lui
[`run_app()`](../../reference/navigator/testing.md#run_app) cu o listă de acțiuni. `run_app` pornește bucla, aplică
acțiunile în ordine, apoi închide aplicația și revine.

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

În suita proprie a lui Navigator, fixture-urile autouse din `tests/conftest.py` fac deja ce face `Sandbox` (o bază de
date `:memory:` goală, setări implicite, directoare XDG sub `tmp_path`, niciun abonat la hook-uri), așa că un test de
acolo doar construiește aplicația:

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

## Acțiuni

Fiecare acțiune este una dintre:

| Acțiune | Ce face `run_app` |
|---|---|
| un `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | îl trimite, apoi așteaptă până când este tratat și desenat |
| un apelabil care primește aplicația | îl apelează pe buclă, apoi așteaptă la fel |
| un [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | așteaptă până când `predicate(app)` este adevărat; după expirarea timpului testul eșuează |

Tastele sunt numite ca în tabelele de taste: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Un caracter tastat are nevoie de textul său: `KeyEvent("n", "n")`.

Evenimentele trimise dintr-un singur apelabil ajung într-un singur lot, așa se testează „un cadru pe lot”. O excepție
într-o acțiune face testul să eșueze cu acea excepție. `run_app` întoarce ce a primit `app.exit(result)`.

## Așteptarea lucrului de pe un fir

`run_app` așteaptă evenimentele trimise, nu lucrul pe care un eveniment doar l-a pornit: citirea unui fișier, o
copiere, o casetă de dialog lansată de un handler. Așteptați rezultatul cu `Until`, niciodată cu un număr ghicit de
pași goi.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): fiecare task pornit de `spawn` s-a încheiat. Nu pentru o casetă
  de dialog lăsată deschisă, care nu se încheie niciodată singură.
- [`LISTED`](../../reference/navigator/testing.md#listed): listarea fiecărui panou a sosit. Folosiți-l după mutarea
  unui panou, resortarea lui sau umplerea lui cu o căutare.
- `app.modal` este caseta de dialog de deasupra, sau None.

## Conducerea buclei de către dumneavoastră

Pentru o conversație mai lungă cu aplicația, rulați `run_async()` în propria corutină și așteptați cu
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
și [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` așteaptă până când fiecare eveniment trimis este tratat și desenat: ce trebuie așteptat când o tastă nu
are voie să schimbe nimic din ce se vede.

## Testarea directă a unui widget sau a unui model

Fără o buclă care rulează, nimic nu golește coada efectelor reactive. Un test care schimbă direct modelul unui widget
apelează [`settle()`](../../reference/navigator/testing.md#settle) între acțiune și verificare, cum ar face bucla între
loturi:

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

Efectele unui widget pornesc în `mounted()`, deci el trebuie să fie mai întâi într-un arbore viu: faceți-l rădăcina
unei `Application` pe un terminal fals.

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

Testele care trec prin `run_app` nu au nevoie niciodată de `settle()`. Pentru a apela direct un handler asincron,
`awaited(coro)` îl rulează până la capăt.

## Cadre sau randări

`FakeTerminal.frames` primește o intrare pentru fiecare golire (flush) care a scris ceva; `FakeTerminal.painted` este
toate acestea lipite. Numărul de randări al unui widget este numărul de treceri de desenare. O trecere care nu schimbă
nicio celulă nu scrie nimic, așa că cele două diferă: verificați-l pe cel la care vă referiți.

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

`FakeTerminal` înregistrează și ce cere o aplicație unui terminal: `bells`, `clipboard`, `notifications`, `title`.

## Baza de date în teste

Fiecare test primește o bază de date `:memory:` goală (fixture-ul `_fresh_database`; `Sandbox` face același lucru).
Modelele se folosesc ca în aplicație, prin clasa lor:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nimic din ce scrie un test nu ajunge în `~/.local/state/navigator/navigator.db`; doar `main()` deschide un fișier.

## Scoaterea la iveală a condițiilor de cursă

Două variabile de mediu fac sincronizarea firelor ostilă, astfel încât un test care se bazează pe noroc eșuează de
fiecare dată în loc de o dată la o sută de rulări:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` întârzie tot ce este trimis unui pool de fire (`asyncio.to_thread`, `Background`)
  și fiecare fir al lui navkit, navml sau Navigator. Rulați-l după ce scrieți un test care deschide, citește, salvează
  sau listează ceva.
- `NAVIGATOR_SLOW_SCANS=1` adaugă scanările de directoare ale panourilor. Un test care eșuează doar cu ea are nevoie de
  un `LISTED`.

## Pe un terminal real

Ce nu poate arăta un terminal fals (modul raw, secvențele escape trimise efectiv, `SIGWINCH`) se testează rulând
`python -m navigator` pe un pty. `tests/test_pty_end_to_end.py` face asta și este omis dacă nu este cerut explicit:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Modelul: fork pe un pty, setați-i dimensiunea, scrieți octeții tastelor, citiți ce se întoarce și dați-l lui `pyte`.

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

Dați procesului copil propriile `--database` și `--config`, și un mediu ale cărui `HOME` și `XDG_*` indică într-un
director temporar, ca să nu atingă nimic din ce este al dumneavoastră.
