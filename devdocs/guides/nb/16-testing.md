<!-- source: f02053352a6d -->
# Testing

Navigators tester kjører den ekte applikasjonen uten skjerm (headless): en falsk terminal registrerer hva som ville
blitt tegnet, og hendelser sendes til løkken i stedet for å tastes. Alt her ligger i
[`navigator.testing`](../../reference/navigator/testing.md), som `tests/conftest.py` eksporterer videre og utvidelser
importerer direkte.

## Kjøre testene

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` avslutter med 0 uansett resultat: les oppsummeringslinjen.

## En Navigator uten skjerm

Bygg `Navigator` med en [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) og gi den til
[`run_app()`](../../reference/navigator/testing.md#run_app) med en liste handlinger. `run_app` starter løkken, utfører
handlingene i rekkefølge, avslutter deretter applikasjonen og returnerer.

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

I Navigators egen testsamling gjør de automatiske fixturene (autouse) i `tests/conftest.py` allerede det `Sandbox`
gjør (en tom `:memory:`-database, standardinnstillinger, XDG-mapper under `tmp_path`, ingen abonnenter på kroker), så
en test der bare bygger applikasjonen:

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

Hver handling er en av:

| Handling | Hva `run_app` gjør |
|---|---|
| en `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | sender den, og venter så til den er behandlet og tegnet |
| et kallbart objekt som tar applikasjonen | kaller det på løkken, og venter så på samme måte |
| en [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | venter til `predicate(app)` gjelder; feiler testen etter tidsavbruddet |

Taster navngis som i tastetabeller: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Et
skrevet tegn trenger teksten sin: `KeyEvent("n", "n")`.

Hendelser sendt fra ett kallbart objekt havner i én bunt, og slik testes «ett bilde (frame) per bunt». Et unntak i en handling
får testen til å feile med det unntaket. `run_app` returnerer det `app.exit(result)` fikk.

## Vente på arbeid på en tråd

`run_app` venter på sendte hendelser, ikke på arbeid en hendelse bare startet: en fillesing, en kopiering, en
dialogboks en behandler startet. Vent på resultatet med `Until`, aldri med et gjettet antall tomme steg.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): hver oppgave `spawn` startet, er avsluttet. Ikke for en
  dialogboks som står åpen, den avsluttes aldri av seg selv.
- [`LISTED`](../../reference/navigator/testing.md#listed): hvert panels listing er kommet inn. Bruk den etter å ha
  flyttet et panel, sortert det på nytt eller fylt det med et søk.
- `app.modal` er dialogboksen øverst, eller None.

## Styre løkken selv

For en lengre samtale med applikasjonen kjører du `run_async()` i din egen korutine og venter med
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

`handled(app)` venter til hver sendte hendelse er behandlet og tegnet: det du skal vente på når en tast ikke skal endre
noe synlig.

## Teste en widget eller en modell direkte

Uten en kjørende løkke er det ingenting som tømmer køen av reaktive effekter. En test som endrer en widgets modell
direkte, kaller [`settle()`](../../reference/navigator/testing.md#settle) mellom handling og kontroll, slik løkken ville
gjort mellom buntene:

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

En widgets effekter starter i `mounted()`, så den må først være i et levende tre: gjør den til roten i en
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

Tester som går gjennom `run_app`, trenger aldri `settle()`. For å kalle én asynkron behandler direkte kjører
`awaited(coro)` den til den er ferdig.

## Bilder eller tegnepasseringer

`FakeTerminal.frames` får én oppføring per tømming (flush) som skrev noe; `FakeTerminal.painted` er alle sammen slått
sammen. En widgets egen tegneteller er antall tegnepasseringer. En passering som ikke endrer noen celle, skriver
ingenting, så de to er forskjellige: kontroller den du mener.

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

`FakeTerminal` registrerer også hva en applikasjon ber en terminal om: `bells`, `clipboard`, `notifications`, `title`.

## Databasen i tester

Hver test får en tom `:memory:`-database (fixturen `_fresh_database`; `Sandbox` gjør det samme). Modeller brukes som i
applikasjonen, gjennom klassen sin:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ingenting en test skriver, når `~/.local/state/navigator/navigator.db`; bare `main()` åpner en fil.

## Få frem kappløpsfeil

To miljøvariabler gjør tidsforløpet til trådene fiendtlig, så en test som stoler på flaks, feiler hver gang i stedet
for én gang av hundre kjøringer:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` forsinker alt som sendes til en trådpool (`asyncio.to_thread`, `Background`), og
  hver tråd som tilhører navkit, navml eller Navigator. Kjør den etter å ha skrevet en test som åpner, leser, lagrer
  eller lister noe.
- `NAVIGATOR_SLOW_SCANS=1` tar med panelenes mappeskanninger. En test som bare feiler med den, trenger en `LISTED`.

## På en ekte terminal

Det en falsk terminal ikke kan vise (rå modus, escape-kodene som faktisk sendes, `SIGWINCH`), testes ved å kjøre
`python -m navigator` på en pty. `tests/test_pty_end_to_end.py` gjør det og hoppes over med mindre det bes om:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Mønsteret: fork på en pty, sett størrelsen, skriv tastebytes, les det som kommer tilbake, og send det til `pyte`.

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

Gi barneprosessen sin egen `--database` og `--config`, og et miljø der `HOME` og `XDG_*` peker inn i en midlertidig
mappe, så den ikke berører noe av ditt.
