<!-- source: f02053352a6d -->
# Testen

De tests van Navigator draaien de echte applicatie headless: een nepterminal legt vast wat er getekend zou worden, en
events worden naar de loop gestuurd in plaats van getypt. Alles hier staat in [`navigator.testing`](../../reference/navigator/testing.md),
dat `tests/conftest.py` opnieuw exporteert en dat plugins rechtstreeks importeren.

## De tests draaien

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` eindigt met 0, wat het resultaat ook is: lees de samenvattingsregel.

## Een headless Navigator

Bouw `Navigator` met een [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) en geef hem aan
[`run_app()`](../../reference/navigator/testing.md#run_app) met een lijst acties. `run_app` start de loop, past de
acties op volgorde toe, sluit daarna de applicatie af en keert terug.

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

Binnen de eigen testsuite van Navigator doen de autouse-fixtures in `tests/conftest.py` al wat `Sandbox` doet (een
lege `:memory:`-database, standaardinstellingen, XDG-mappen onder `tmp_path`, geen hook-abonnees), dus een test daar
bouwt alleen de app:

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

## Acties

Elke actie is een van:

| Actie | Wat `run_app` doet |
|---|---|
| een `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | stuurt het, en wacht dan tot het is afgehandeld en getekend |
| een callable die de app meekrijgt | roept die aan op de loop, en wacht dan op dezelfde manier |
| een [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | wacht tot `predicate(app)` geldt; laat de test na de time-out mislukken |

Toetsen worden genoemd zoals in toetsentabellen: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Een getypt teken heeft zijn tekst nodig: `KeyEvent("n", "n")`.

Events die vanuit één callable worden gestuurd, komen in één batch terecht, en zo wordt "één frame per batch" getest.
Een exceptie in een actie laat de test mislukken met die exceptie. `run_app` geeft terug wat aan `app.exit(result)`
is meegegeven.

## Wachten op werk op een thread

`run_app` wacht op gestuurde events, niet op werk dat een event alleen in gang zet: het lezen van een bestand, een
kopie, een dialoogvenster dat een handler heeft gestart. Wacht op het resultaat met `Until`, nooit met een geschat
aantal lege stappen.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): elke taak die `spawn` startte, is afgelopen. Niet voor een
  dialoogvenster dat open blijft, want dat eindigt nooit vanzelf.
- [`LISTED`](../../reference/navigator/testing.md#listed): de lijst van elk paneel is binnen. Gebruik het na het
  verplaatsen van een paneel, het opnieuw sorteren ervan of het vullen met een zoekopdracht.
- `app.modal` is het bovenste dialoogvenster, of None.

## Zelf de loop aansturen

Voor een langer gesprek met de app draait u `run_async()` in uw eigen coroutine en wacht u met
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
en [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` wacht tot elk gestuurd event is afgehandeld en getekend: daarop wacht u wanneer een toets niets
zichtbaars hoort te veranderen.

## Een widget of een model rechtstreeks testen

Zonder draaiende loop leegt niets de wachtrij van reactieve effecten. Een test die het model van een widget
rechtstreeks wijzigt, roept tussen handelen en controleren [`settle()`](../../reference/navigator/testing.md#settle)
aan, zoals de loop dat tussen batches zou doen:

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

De effecten van een widget starten in `mounted()`, dus hij moet eerst in een levende boom zitten: maak hem de root
van een `Application` op een nepterminal.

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

Tests die via `run_app` lopen, hebben `settle()` nooit nodig. Om één async handler rechtstreeks aan te roepen, voert
`awaited(coro)` hem uit tot hij klaar is.

## Frames of renders

`FakeTerminal.frames` krijgt één item per flush die iets schreef; `FakeTerminal.painted` is ze allemaal samengevoegd.
Het eigen aantal renders van een widget is het aantal tekenrondes. Een ronde die geen cel verandert, schrijft niets,
dus de twee verschillen: controleer op het getal dat u bedoelt.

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

`FakeTerminal` legt ook vast wat een applicatie van een terminal vraagt: `bells`, `clipboard`, `notifications`,
`title`.

## De database in tests

Elke test krijgt een lege `:memory:`-database (de fixture `_fresh_database`; `Sandbox` doet hetzelfde). Modellen
worden gebruikt zoals in de applicatie, via hun klasse:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Niets wat een test schrijft, komt in `~/.local/state/navigator/navigator.db` terecht; alleen `main()` opent een
bestand.

## Races opsporen

Twee omgevingsvariabelen maken de timing van threads vijandig, zodat een test die op geluk rekent elke keer mislukt in
plaats van één keer op de honderd runs:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` vertraagt alles wat naar een threadpool gaat (`asyncio.to_thread`, `Background`)
  en elke thread van navkit, navml of Navigator. Draai het na het schrijven van een test die iets opent, leest,
  opslaat of opsomt.
- `NAVIGATOR_SLOW_SCANS=1` voegt daar het inlezen van mappen door de panelen aan toe. Een test die alleen daarmee
  mislukt, heeft een `LISTED` nodig.

## Op een echte terminal

Wat een nepterminal niet kan laten zien (raw mode, de escapecodes die werkelijk worden verstuurd, `SIGWINCH`), wordt
getest door `python -m navigator` op een pty te draaien. `tests/test_pty_end_to_end.py` doet dat en wordt
overgeslagen tenzij erom wordt gevraagd:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Het patroon: fork op een pty, stel de grootte in, schrijf toetsbytes, lees wat terugkomt en geef het aan `pyte`.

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

Geef het kindproces zijn eigen `--database` en `--config`, en een omgeving waarvan `HOME` en `XDG_*` naar een
tijdelijke map wijzen, zodat het niets van u aanraakt.
