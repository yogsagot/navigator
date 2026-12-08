<!-- source: f02053352a6d -->
# Testiranje

Navigatorovi testovi pokreću pravu aplikaciju bez zaslona (headless): lažni terminal bilježi ono što bi bilo
iscrtano, a događaji se šalju petlji umjesto da se tipkaju. Sve ovdje opisano nalazi se u
[`navigator.testing`](../../reference/navigator/testing.md), koji `tests/conftest.py` ponovno izvozi, a dodaci ga
uvoze izravno.

## Pokretanje testova

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` završava s kodom 0 bez obzira na rezultat: pročitajte redak sa sažetkom.

## Navigator bez zaslona

Stvorite `Navigator` s [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) i predajte ga funkciji
[`run_app()`](../../reference/navigator/testing.md#run_app) zajedno s popisom radnji. `run_app` pokreće petlju,
primjenjuje radnje redom, zatim zatvara aplikaciju i vraća se.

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

Unutar Navigatorova vlastitog skupa testova autouse fixturei u `tests/conftest.py` već rade ono što radi `Sandbox`
(prazna baza `:memory:`, zadane postavke, XDG mape unutar `tmp_path`, nijedan pretplatnik na kuke), pa test ondje samo
stvara aplikaciju:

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

## Radnje

Svaka je radnja jedno od sljedećeg:

| Radnja | Što `run_app` radi |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | šalje ga, a zatim čeka dok ne bude obrađen i iscrtan |
| poziv koji prima aplikaciju | poziva ga na petlji, a zatim čeka na isti način |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | čeka dok `predicate(app)` ne bude istinit; nakon isteka vremena test ne prolazi |

Tipke se imenuju kao u tablicama tipki: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Upisani znak treba svoj tekst: `KeyEvent("n", "n")`.

Događaji poslani iz jednog poziva završavaju u jednoj skupini (batch), i tako se testira „jedan okvir po skupini“.
Iznimka u radnji ruši test s tom iznimkom. `run_app` vraća ono što je dobio `app.exit(result)`.

## Čekanje na posao u zasebnoj niti

`run_app` čeka na poslane događaje, a ne na posao koji je događaj samo pokrenuo: čitanje datoteke, kopiranje,
dijaloški okvir koji je pokrenuo rukovatelj. Na rezultat čekajte pomoću `Until`, nikad pomoću nagađanog broja
praznih koraka.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): svaki zadatak koji je pokrenuo `spawn` završio je. Nije za
  dijaloški okvir ostavljen otvorenim, koji nikad ne završava sam od sebe.
- [`LISTED`](../../reference/navigator/testing.md#listed): popis svake ploče je stigao. Koristite ga nakon premještanja
  ploče, ponovnog razvrstavanja ili popunjavanja rezultatima pretraživanja.
- `app.modal` je dijaloški okvir na vrhu ili None.

## Samostalno upravljanje petljom

Za dulji razgovor s aplikacijom pokrenite `run_async()` u vlastitoj korutini i čekajte pomoću
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
i [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` čeka dok svaki poslani događaj ne bude obrađen i iscrtan: na to čekajte kad tipka ne bi trebala
promijeniti ništa što se vidi.

## Izravno testiranje widgeta ili modela

Bez pokrenute petlje ništa ne prazni red reaktivnih efekata. Test koji izravno mijenja model widgeta poziva
[`settle()`](../../reference/navigator/testing.md#settle) između radnje i provjere, kao što bi to petlja učinila
između skupina:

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

Efekti widgeta počinju u `mounted()`, pa on najprije mora biti u živom stablu: učinite ga korijenom aplikacije
`Application` na lažnom terminalu.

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

Testovi koji idu kroz `run_app` nikad ne trebaju `settle()`. Za izravni poziv jednog asinkronog rukovatelja
`awaited(coro)` ga izvodi do kraja.

## Okviri ili iscrtavanja

`FakeTerminal.frames` dobiva jedan unos po pražnjenju međuspremnika koje je nešto zapisalo; `FakeTerminal.painted` su
svi oni spojeni. Vlastiti brojač iscrtavanja widgeta je broj prolaza iscrtavanja. Prolaz koji ne mijenja nijednu
ćeliju ne zapisuje ništa, pa se to dvoje razlikuje: provjeravajte ono na što mislite.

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

`FakeTerminal` također bilježi što aplikacija traži od terminala: `bells`, `clipboard`, `notifications`, `title`.

## Baza podataka u testovima

Svaki test dobiva praznu bazu `:memory:` (fixture `_fresh_database`; `Sandbox` radi isto). Modeli se koriste kao u
aplikaciji, kroz svoju klasu:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ništa što test zapiše ne stiže do `~/.local/state/navigator/navigator.db`; samo `main()` otvara datoteku.

## Otkrivanje utrka

Dvije varijable okruženja čine vremenske odnose niti neprijateljskima, pa test koji računa na sreću ne prolazi
svaki put umjesto jednom u stotinu pokretanja:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` odgađa sve što je poslano u bazen niti (`asyncio.to_thread`, `Background`) i
  svaku nit navkita, navml-a ili Navigatora. Koristite je nakon što napišete test koji išta otvara, čita, sprema ili
  ispisuje.
- `NAVIGATOR_SLOW_SCANS=1` dodaje i čitanja mapa na pločama. Test koji ne prolazi samo s njom treba `LISTED`.

## Na pravom terminalu

Ono što lažni terminal ne može pokazati (sirovi način rada, stvarno poslane escape sekvence, `SIGWINCH`) testira se
pokretanjem `python -m navigator` na pty-ju. `tests/test_pty_end_to_end.py` to radi i preskače se ako se izričito ne
zatraži:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Obrazac: fork na pty-ju, postavljanje njegove veličine, upisivanje bajtova tipki, čitanje onoga što se vrati i
predavanje toga `pyte`-u.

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

Djetetu dajte vlastiti `--database` i `--config` te okruženje čiji `HOME` i `XDG_*` pokazuju u privremenu mapu, kako
ne bi diralo ništa vaše.
