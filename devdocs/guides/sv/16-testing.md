<!-- source: f02053352a6d -->
# Testning

Navigators tester kör det riktiga programmet utan skärm (headless): en låtsasterminal spelar in det som skulle ha
ritats, och händelser postas till loopen i stället för att skrivas. Allt här finns i
[`navigator.testing`](../../reference/navigator/testing.md), som `tests/conftest.py` exporterar vidare och
insticksprogram importerar direkt.

## Köra testerna

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` avslutar med 0 oavsett resultat: läs sammanfattningsraden.

## En Navigator utan skärm

Bygg `Navigator` med en [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) och lämna den till
[`run_app()`](../../reference/navigator/testing.md#run_app) med en lista över åtgärder. `run_app` startar loopen,
tillämpar åtgärderna i ordning, avslutar sedan programmet och återvänder.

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

I Navigators egen testsvit gör autouse-fixturerna i `tests/conftest.py` redan det som `Sandbox` gör (en tom
`:memory:`-databas, standardinställningar, XDG-kataloger under `tmp_path`, inga prenumeranter på krokar), så ett test
där bygger bara programmet:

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

## Åtgärder

Varje åtgärd är något av:

| Åtgärd | Vad `run_app` gör |
|---|---|
| en `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | postar den och väntar sedan tills den är hanterad och ritad |
| ett anropbart objekt som tar programmet | anropar det på loopen och väntar sedan på samma sätt |
| en [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | väntar tills `predicate(app)` gäller; underkänner testet efter tidsgränsen |

Tangenter namnges som i tangenttabeller: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Ett
skrivet tecken behöver sin text: `KeyEvent("n", "n")`.

Händelser som postas från ett och samma anropbara objekt hamnar i en omgång (batch), och det är så ”en bildruta per
omgång” testas. Ett undantag i en åtgärd underkänner testet med det undantaget. `run_app` returnerar det som
`app.exit(result)` fick.

## Vänta på arbete på en tråd

`run_app` väntar på postade händelser, inte på arbete som en händelse bara startade: en filläsning, en kopiering, en
dialogruta som en hanterare startade. Vänta på resultatet med `Until`, aldrig med ett gissat antal tomma steg.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): varje uppgift som `spawn` startade har avslutats. Inte för en
  dialogruta som lämnats öppen, eftersom den aldrig avslutas av sig själv.
- [`LISTED`](../../reference/navigator/testing.md#listed): varje panels listning har kommit fram. Använd det efter att ha
  flyttat en panel, sorterat om den eller fyllt den med en sökning.
- `app.modal` är dialogrutan överst, eller None.

## Driva loopen själv

För en längre konversation med programmet kör du `run_async()` i en egen korutin och väntar med
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
och [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` väntar tills varje postad händelse är hanterad och ritad: det du ska vänta på när en tangent är tänkt att
inte ändra något synligt.

## Testa en widget eller en modell direkt

Utan en körande loop är det inget som tömmer kön av reaktiva effekter. Ett test som ändrar en widgets modell direkt
anropar [`settle()`](../../reference/navigator/testing.md#settle) mellan handling och kontroll, som loopen skulle ha gjort
mellan omgångar:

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

En widgets effekter startar i `mounted()`, så den måste först finnas i ett levande träd: gör den till roten i ett
`Application` på en låtsasterminal.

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

Tester som går genom `run_app` behöver aldrig `settle()`. För att anropa en asynkron hanterare direkt kör
`awaited(coro)` den till slut.

## Bildrutor eller renderingar

`FakeTerminal.frames` får en post per tömning (flush) som skrev något; `FakeTerminal.painted` är alla sammanfogade. En
widgets egen renderingsräknare är antalet ritpass. Ett pass som inte ändrar någon cell skriver ingenting, så de två
skiljer sig åt: kontrollera det du menar.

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

`FakeTerminal` spelar också in vad ett program begär av en terminal: `bells`, `clipboard`, `notifications`, `title`.

## Databasen i tester

Varje test får en tom `:memory:`-databas (fixturen `_fresh_database`; `Sandbox` gör detsamma). Modeller används som i
programmet, genom sin klass:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Inget som ett test skriver når `~/.local/state/navigator/navigator.db`; bara `main()` öppnar en fil.

## Locka fram kapplöpningar

Två miljövariabler gör trådarnas timing fientlig, så att ett test som räknar med tur misslyckas varje gång i stället för
en gång på hundra körningar:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` fördröjer allt som skickas till en trådpool (`asyncio.to_thread`, `Background`) och
  varje tråd som tillhör navkit, navml eller Navigator. Kör det efter att ha skrivit ett test som öppnar, läser, sparar
  eller listar något.
- `NAVIGATOR_SLOW_SCANS=1` lägger till panelernas katalogläsningar. Ett test som bara misslyckas med det behöver ett
  `LISTED`.

## På en riktig terminal

Det som en låtsasterminal inte kan visa (raw-läge, de escape-koder som faktiskt skickas, `SIGWINCH`) testas genom att
köra `python -m navigator` på en pty. `tests/test_pty_end_to_end.py` gör det och hoppas över om det inte efterfrågas:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Mönstret: forka på en pty, ange dess storlek, skriv tangentbytes, läs det som kommer tillbaka och mata det till `pyte`.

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

Ge barnprocessen egna `--database` och `--config`, och en miljö vars `HOME` och `XDG_*` pekar in i en tillfällig
katalog, så att den inte rör något av ditt.
