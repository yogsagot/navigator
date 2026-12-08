<!-- source: f02053352a6d -->
# Testiranje

Navigatorjevi testi poganjajo pravo aplikacijo brez zaslona: lažni terminal zapiše, kar bi bilo izrisano, dogodki pa
se namesto tipkanja pošiljajo v zanko. Vse tukaj je v [`navigator.testing`](../../reference/navigator/testing.md), ki
ga `tests/conftest.py` ponovno izvaža, vtičniki pa ga uvozijo neposredno.

## Poganjanje testov

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` vrne izhodno kodo 0 ne glede na rezultat: preberite povzetno vrstico.

## Navigator brez zaslona

Zgradite `Navigator` s [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) in ga predajte
[`run_app()`](../../reference/navigator/testing.md#run_app) s seznamom dejanj. `run_app` zažene zanko, po vrsti izvede
dejanja, nato zapre aplikacijo in vrne.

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

V Navigatorjevem lastnem naboru testov samodejni fixturi (autouse) v `tests/conftest.py` že naredijo, kar naredi
`Sandbox` (prazna podatkovna zbirka `:memory:`, privzete nastavitve, mape XDG pod `tmp_path`, brez naročnikov na
kavlje), zato test tam le zgradi aplikacijo:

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

## Dejanja

Vsako dejanje je eno od:

| Dejanje | Kaj naredi `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | ga pošlje, nato počaka, da je obravnavan in izrisan |
| klicljiv objekt, ki sprejme aplikacijo | ga pokliče v zanki, nato počaka enako |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | počaka, da velja `predicate(app)`; po preteku časa test spodleti |

Tipke se imenujejo kot v tabelah tipk: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Natipkan znak potrebuje svoje besedilo: `KeyEvent("n", "n")`.

Dogodki, poslani iz enega klicljivega objekta, pristanejo v enem paketu, s čimer se testira „ena sličica na paket“.
Izjema v dejanju povzroči neuspeh testa s to izjemo. `run_app` vrne, kar je bilo podano `app.exit(result)`.

## Čakanje na delo v niti

`run_app` čaka na poslane dogodke, ne pa na delo, ki ga je dogodek le začel: branje datoteke, kopiranje, pogovorno
okno, ki ga je zagnal obravnavalnik. Na rezultat počakajte z `Until`, nikoli z ugibanim številom praznih korakov.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): vsako opravilo, ki ga je začel `spawn`, se je končalo. Ni za
  pogovorno okno, ki ostane odprto in se samo nikoli ne konča.
- [`LISTED`](../../reference/navigator/testing.md#listed): seznam vsake plošče je prispel. Uporabite ga po premiku
  plošče, ponovnem razvrščanju ali polnjenju z iskanjem.
- `app.modal` je pogovorno okno na vrhu ali None.

## Lastno poganjanje zanke

Za daljši pogovor z aplikacijo poženite `run_async()` v lastni korutini in čakajte s
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
in [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` počaka, da je vsak poslan dogodek obravnavan in izrisan: na to čakajte, ko naj tipka ne spremeni
ničesar vidnega.

## Neposredno testiranje gradnika ali modela

Brez delujoče zanke ničesar ne izprazni vrste reaktivnih učinkov. Test, ki neposredno spremeni model gradnika, med
dejanjem in preverjanjem pokliče [`settle()`](../../reference/navigator/testing.md#settle), kot bi to naredila zanka
med paketi:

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

Učinki gradnika se začnejo v `mounted()`, zato mora biti najprej v živem drevesu: naredite ga za koren `Application`
na lažnem terminalu.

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

Testi, ki gredo skozi `run_app`, `settle()` nikoli ne potrebujejo. Za neposreden klic enega asinhronega
obravnavalnika ga `awaited(coro)` izvede do konca.

## Sličice ali izrisi

`FakeTerminal.frames` dobi en vnos za vsako praznjenje (flush), ki je kaj zapisalo; `FakeTerminal.painted` so vsi
skupaj. Gradnikovo lastno število izrisov je število prehodov izrisa. Prehod, ki ne spremeni nobene celice, ne zapiše
ničesar, zato se ti dve števili razlikujeta: preverjajte tisto, ki jo mislite.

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

`FakeTerminal` zapiše tudi, kaj aplikacija zahteva od terminala: `bells`, `clipboard`, `notifications`, `title`.

## Podatkovna zbirka v testih

Vsak test dobi prazno podatkovno zbirko `:memory:` (fixture `_fresh_database`; `Sandbox` naredi enako). Modeli se
uporabljajo kot v aplikaciji, prek svojega razreda:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nič, kar test zapiše, ne doseže `~/.local/state/navigator/navigator.db`; datoteko odpre le `main()`.

## Razkrivanje tekmovalnih stanj

Dve okoljski spremenljivki naredita časovni potek niti sovražen, zato test, ki računa na srečo, spodleti vsakič namesto
enkrat na sto zagonov:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` zakasni vse, kar je poslano v bazen niti (`asyncio.to_thread`, `Background`), in
  vsako nit navkita, navml ali Navigatorja. Poženite ga, ko napišete test, ki kaj odpre, prebere, shrani ali izpiše.
- `NAVIGATOR_SLOW_SCANS=1` doda branja map na ploščah. Test, ki spodleti le z njo, potrebuje `LISTED`.

## Na pravem terminalu

Kar lažni terminal ne more pokazati (surovi način, dejansko poslana ubežna zaporedja, `SIGWINCH`), se testira z
zagonom `python -m navigator` na psevdoterminalu (pty). `tests/test_pty_end_to_end.py` to počne in se preskoči, razen
če ga zahtevate:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Vzorec: fork na pty, nastavite njegovo velikost, pišite bajte tipk, preberite, kar se vrne, in to podajte `pyte`.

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

Otroškemu procesu dajte lastna `--database` in `--config` ter okolje, katerega `HOME` in `XDG_*` kažejo v začasno
mapo, da se ne dotakne ničesar vašega.
