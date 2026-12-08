<!-- source: f02053352a6d -->
# Testimi

Testet e Navigator-it ekzekutojnë aplikacionin e vërtetë pa ekran (headless): një terminal i rremë regjistron atë që do të vizatohej, dhe ngjarjet i dërgohen ciklit në vend që të shtypen. Gjithçka këtu ndodhet në [`navigator.testing`](../../reference/navigator/testing.md), të cilin `tests/conftest.py` e rieksporton dhe shtojcat e importojnë drejtpërdrejt.

## Ekzekutimi i testeve

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` del me 0 cilido qoftë rezultati: lexoni rreshtin përmbledhës.

## Një Navigator pa ekran

Ndërtojeni `Navigator` me një [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) dhe jepjani [`run_app()`](../../reference/navigator/testing.md#run_app) me një listë veprimesh. `run_app` nis ciklin, zbaton veprimet me radhë, pastaj mbyll aplikacionin dhe kthehet.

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

Brenda suitës së vetë Navigator-it, fixture-at autouse në `tests/conftest.py` bëjnë tashmë atë që bën `Sandbox` (një bazë të dhënash bosh `:memory:`, cilësimet e parazgjedhura, dosjet XDG nën `tmp_path`, asnjë abonent hook-u), kështu që një test atje vetëm ndërton aplikacionin:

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

## Veprimet

Çdo veprim është një nga këto:

| Veprimi | Çfarë bën `run_app` |
|---|---|
| një `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | e dërgon, pastaj pret derisa të trajtohet dhe të vizatohet |
| një objekt i thirrshëm që merr aplikacionin | e thërret në cikël, pastaj pret në të njëjtën mënyrë |
| një [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | pret derisa `predicate(app)` të jetë i vërtetë; e rrëzon testin pas afatit |

Tastet emërtohen si në tabelat e tasteve: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Një shkronjë e shtypur ka nevojë për tekstin e saj: `KeyEvent("n", "n")`.

Ngjarjet e dërguara nga një objekt i thirrshëm bien në një paketë të vetme, dhe kështu testohet «një kuadër për paketë». Një përjashtim në një veprim e rrëzon testin me atë përjashtim. `run_app` kthen atë që iu dha `app.exit(result)`.

## Pritja e punës në një fill

`run_app` pret ngjarjet e dërguara, jo punën që një ngjarje vetëm e nisi: leximin e një skedari, një kopjim, një kuti dialogu që nisi një trajtues. Pritni rezultatin me `Until`, kurrë me një numër të hamendësuar hapash bosh.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): çdo detyrë që nisi `spawn` ka përfunduar. Jo për një kuti dialogu të lënë hapur, e cila nuk përfundon kurrë vetvetiu.
- [`LISTED`](../../reference/navigator/testing.md#listed): lista e çdo paneli ka mbërritur. Përdoreni pasi zhvendosni një panel, e rirenditni ose e mbushni me një kërkim.
- `app.modal` është kutia e dialogut në krye, ose None.

## Drejtimi i ciklit vetë

Për një bisedë më të gjatë me aplikacionin, ekzekutoni `run_async()` në korutinën tuaj dhe pritni me [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) dhe [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` pret derisa çdo ngjarje e dërguar të trajtohet dhe të vizatohet: kjo është ajo që duhet pritur kur një tast nuk duhet të ndryshojë asgjë të dukshme.

## Testimi i drejtpërdrejtë i një widget-i ose modeli

Pa një cikël që punon, asgjë nuk e zbraz radhën e efekteve reaktive. Një test që ndryshon drejtpërdrejt modelin e një widget-i thërret [`settle()`](../../reference/navigator/testing.md#settle) mes veprimit dhe pohimit, siç do të bënte cikli mes paketave:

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

Efektet e një widget-i nisin në `mounted()`, kështu që ai duhet të jetë fillimisht në një pemë të gjallë: bëjeni rrënjën e një `Application` mbi një terminal të rremë.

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

Testet që kalojnë përmes `run_app` nuk kanë kurrë nevojë për `settle()`. Për të thirrur drejtpërdrejt një trajtues asinkron, `awaited(coro)` e ekzekuton deri në fund.

## Kuadrot apo vizatimet

`FakeTerminal.frames` merr një element për çdo shkarkim (flush) që shkroi diçka; `FakeTerminal.painted` është të gjitha bashkë. Numri i vizatimeve i një widget-i është numri i kalimeve të vizatimit. Një kalim që nuk ndryshon asnjë qelizë nuk shkruan asgjë, kështu që të dy ndryshojnë: pohoni atë që keni parasysh.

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

`FakeTerminal` regjistron gjithashtu atë që një aplikacion i kërkon terminalit: `bells`, `clipboard`, `notifications`, `title`.

## Baza e të dhënave në teste

Çdo test merr një bazë të dhënash bosh `:memory:` (fixture-i `_fresh_database`; `Sandbox` bën të njëjtën gjë). Modelet përdoren si në aplikacion, përmes klasës së tyre:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Asgjë që shkruan një test nuk arrin te `~/.local/state/navigator/navigator.db`; vetëm `main()` hap një skedar.

## Nxjerrja në dritë e garave (race conditions)

Dy ndryshore mjedisi e bëjnë kohën e fijeve armiqësore, kështu që një test që mbështetet te fati dështon çdo herë në vend të një herë në njëqind ekzekutime:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` vonon gjithçka që i dërgohet një grupi fijesh (`asyncio.to_thread`, `Background`) dhe çdo fill të navkit, navml ose Navigator-it. Ekzekutojeni pasi të shkruani një test që hap, lexon, ruan ose liston diçka.
- `NAVIGATOR_SLOW_SCANS=1` shton skanimet e dosjeve nga panelet. Një test që dështon vetëm me të ka nevojë për një `LISTED`.

## Në një terminal të vërtetë

Ajo që një terminal i rremë nuk mund ta tregojë (modaliteti raw, kodet escape të dërguara vërtet, `SIGWINCH`) testohet duke ekzekutuar `python -m navigator` në një pty. `tests/test_pty_end_to_end.py` e bën këtë dhe kapërcehet nëse nuk kërkohet:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Modeli: fork në një pty, caktoni përmasat e tij, shkruani bajtet e tasteve, lexoni atë që kthehet dhe jepjani `pyte`.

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

Jepini procesit fëmijë `--database` dhe `--config` të vetat, dhe një mjedis ku `HOME` dhe `XDG_*` tregojnë brenda një dosjeje të përkohshme, që të mos prekë asgjë tuajën.
