<!-- source: f02053352a6d -->
# Test

Navigators tests kører det rigtige program headless (uden skærm): en falsk terminal optager, hvad der ville være
blevet tegnet, og hændelser sendes til løkken i stedet for at blive tastet. Alt her findes i
[`navigator.testing`](../../reference/navigator/testing.md), som `tests/conftest.py` videreeksporterer, og som plugins
importerer direkte.

## Kørsel af testene

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` afslutter med 0 uanset resultatet: læs opsummeringslinjen.

## En headless Navigator

Byg `Navigator` med en [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal), og giv den til
[`run_app()`](../../reference/navigator/testing.md#run_app) med en liste af handlinger. `run_app` starter løkken,
udfører handlingerne i rækkefølge, afslutter derefter applikationen og returnerer.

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

I Navigators egen testsuite gør autouse-fixtures i `tests/conftest.py` allerede det, `Sandbox` gør (en tom
`:memory:`-database, standardindstillinger, XDG-mapper under `tmp_path`, ingen abonnenter på hooks), så en test dér
blot bygger applikationen:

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

## Handlinger

Hver handling er en af disse:

| Handling | Hvad `run_app` gør |
|---|---|
| en `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | sender den og venter derefter, til den er håndteret og tegnet |
| en callable, der tager applikationen | kalder den på løkken og venter derefter på samme måde |
| en [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | venter, til `predicate(app)` gælder; får testen til at fejle efter tidsgrænsen |

Taster navngives som i tastetabeller: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Et
tastet tegn skal have sin tekst: `KeyEvent("n", "n")`.

Hændelser sendt fra én callable lander i én batch, og det er sådan, "én frame pr. batch" testes. En undtagelse i en
handling får testen til at fejle med den undtagelse. `run_app` returnerer det, `app.exit(result)` fik.

## Ventetid på arbejde i en tråd

`run_app` venter på sendte hændelser, ikke på arbejde, som en hændelse kun har startet: en fillæsning, en kopiering,
en dialogboks, som en handler har startet. Vent på selve resultatet med `Until`, aldrig med et gættet antal tomme
trin.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): hver opgave, `spawn` har startet, er afsluttet. Ikke til en
  dialogboks, der står åben, for den slutter aldrig af sig selv.
- [`LISTED`](../../reference/navigator/testing.md#listed): hvert panels liste er kommet på plads. Brug den efter at
  have flyttet et panel, sorteret det om eller fyldt det med en søgning.
- `app.modal` er den øverste dialogboks, eller None.

## Selv at styre løkken

Til en længere samtale med applikationen kører du `run_async()` i din egen coroutine og venter med
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
og [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` venter, til hver sendt hændelse er håndteret og tegnet: det, man skal vente på, når en tast ikke skal
ændre noget synligt.

## Direkte test af en widget eller en model

Uden en kørende løkke er der intet, der tømmer køen af reaktive effekter. En test, der ændrer en widgets model
direkte, kalder [`settle()`](../../reference/navigator/testing.md#settle) mellem handling og kontrol, som løkken ville
gøre mellem batches:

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

En widgets effekter starter i `mounted()`, så den skal først være i et levende træ: gør den til rod i en
`Application` på en falsk terminal.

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

Tests, der går gennem `run_app`, har aldrig brug for `settle()`. For at kalde en enkelt asynkron handler direkte kører
`awaited(coro)` den til ende.

## Frames eller renders

`FakeTerminal.frames` får én post pr. flush, der skrev noget; `FakeTerminal.painted` er dem alle sat sammen. En
widgets eget render-antal er antallet af tegnegennemløb. Et gennemløb, der ikke ændrer nogen celle, skriver intet, så
de to er forskellige: kontrollér det, du mener.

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

`FakeTerminal` optager også, hvad en applikation beder en terminal om: `bells`, `clipboard`, `notifications`, `title`.

## Databasen i tests

Hver test får en tom `:memory:`-database (fixturen `_fresh_database`; `Sandbox` gør det samme). Modeller bruges som i
applikationen, gennem deres klasse:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Intet, en test skriver, når frem til `~/.local/state/navigator/navigator.db`; kun `main()` åbner en fil.

## At fange kapløbstilstande

To miljøvariabler gør trådenes timing fjendtlig, så en test, der regner med held, fejler hver gang i stedet for én
gang ud af hundrede kørsler:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` forsinker alt, der sendes til en trådpulje (`asyncio.to_thread`, `Background`), og
  hver tråd fra navkit, navml eller Navigator. Kør den, efter du har skrevet en test, der åbner, læser, gemmer eller
  oplister noget.
- `NAVIGATOR_SLOW_SCANS=1` tilføjer panelernes mappeskanninger. En test, der kun fejler med den, mangler en `LISTED`.

## På en rigtig terminal

Det, en falsk terminal ikke kan vise (rå tilstand, de escape-koder, der faktisk sendes, `SIGWINCH`), testes ved at
køre `python -m navigator` på en pty. `tests/test_pty_end_to_end.py` gør det og springes over, medmindre man beder om
det:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Mønstret: fork på en pty, sæt dens størrelse, skriv tastebytes, læs, hvad der kommer tilbage, og giv det til `pyte`.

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

Giv barneprocessen sin egen `--database` og `--config` og et miljø, hvis `HOME` og `XDG_*` peger ind i en midlertidig
mappe, så den ikke rører noget af dit.
