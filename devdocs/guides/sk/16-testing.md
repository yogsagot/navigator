<!-- source: f02053352a6d -->
# Testovanie

Testy Navigatora spúšťajú skutočnú aplikáciu bez obrazovky (headless): falošný terminál zaznamenáva, čo by sa
vykreslilo, a udalosti sa namiesto písania na klávesnici posielajú do slučky. Všetko opísané tu je v
[`navigator.testing`](../../reference/navigator/testing.md), ktorý `tests/conftest.py` reexportuje a zásuvné moduly
importujú priamo.

## Spúšťanie testov

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` skončí s kódom 0 bez ohľadu na výsledok: prečítajte si súhrnný riadok.

## Navigator bez obrazovky

Vytvorte `Navigator` s [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) a odovzdajte ho funkcii
[`run_app()`](../../reference/navigator/testing.md#run_app) so zoznamom akcií. `run_app` spustí slučku, vykoná akcie
v poradí, potom aplikáciu ukončí a vráti sa.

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

Vo vlastnej sade testov Navigatora už fixtures autouse v `tests/conftest.py` robia to, čo `Sandbox` (prázdna
databáza `:memory:`, predvolené nastavenia, adresáre XDG pod `tmp_path`, žiadni odberatelia hookov), takže test tam
len vytvorí aplikáciu:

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

## Akcie

Každá akcia je jedno z:

| Akcia | Čo urobí `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | pošle ju a počká, kým sa obslúži a vykreslí |
| volateľný objekt, ktorý berie aplikáciu | zavolá ho v slučke a potom počká rovnako |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | čaká, kým platí `predicate(app)`; po uplynutí limitu test zlyhá |

Klávesy sa pomenúvajú ako v tabuľkách klávesov: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Napísaný znak potrebuje svoj text: `KeyEvent("n", "n")`.

Udalosti poslané z jedného volateľného objektu pristanú v jednej dávke, a tak sa testuje „jedna snímka na dávku“.
Výnimka v akcii spôsobí zlyhanie testu s touto výnimkou. `run_app` vráti to, čo dostalo `app.exit(result)`.

## Čakanie na prácu vo vlákne

`run_app` čaká na poslané udalosti, nie na prácu, ktorú udalosť len spustila: čítanie súboru, kopírovanie, dialógové
okno spustené obsluhou. Na výsledok čakajte cez `Until`, nikdy nie odhadnutým počtom prázdnych krokov.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): každá úloha spustená cez `spawn` skončila. Nie pre dialógové
  okno ponechané otvorené, ktoré samo nikdy neskončí.
- [`LISTED`](../../reference/navigator/testing.md#listed): výpis každého panela je načítaný. Použite ho po presunutí
  panela, jeho preradení alebo naplnení výsledkami hľadania.
- `app.modal` je dialógové okno navrchu, alebo None.

## Vlastné riadenie slučky

Pre dlhší rozhovor s aplikáciou spustite `run_async()` vo vlastnej korutine a čakajte pomocou
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
a [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` čaká, kým sa každá poslaná udalosť obslúži a vykreslí: na to treba čakať, keď kláves nemá zmeniť nič
viditeľné.

## Priame testovanie widgetu alebo modelu

Bez bežiacej slučky nič nevyprázdňuje frontu reaktívnych efektov. Test, ktorý mení model widgetu priamo, volá
[`settle()`](../../reference/navigator/testing.md#settle) medzi akciou a overením, ako by to robila slučka medzi
dávkami:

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

Efekty widgetu sa spúšťajú v `mounted()`, takže widget musí byť najprv v živom strome: urobte z neho koreň
`Application` na falošnom termináli.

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

Testy, ktoré idú cez `run_app`, nikdy nepotrebujú `settle()`. Ak chcete priamo zavolať jednu asynchrónnu obsluhu,
`awaited(coro)` ju vykoná do konca.

## Snímky alebo vykreslenia

`FakeTerminal.frames` dostane jeden záznam za každé vyprázdnenie výstupu, ktoré niečo zapísalo; `FakeTerminal.painted`
je ich spojenie. Vlastný počet vykreslení widgetu je počet prechodov vykresľovania. Prechod, ktorý nezmení žiadnu
bunku, nič nezapíše, takže sa tieto dve čísla líšia: overujte to, ktoré máte na mysli.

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

`FakeTerminal` zaznamenáva aj to, čo aplikácia od terminálu žiada: `bells`, `clipboard`, `notifications`, `title`.

## Databáza v testoch

Každý test dostane prázdnu databázu `:memory:` (fixture `_fresh_database`; `Sandbox` robí to isté). Modely sa
používajú ako v aplikácii, cez svoju triedu:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nič, čo test zapíše, sa nedostane do `~/.local/state/navigator/navigator.db`; súbor otvára len `main()`.

## Odhaľovanie súbehov

Dve premenné prostredia urobia časovanie vlákien nepriateľským, takže test, ktorý spolieha na šťastie, zlyhá zakaždým,
a nie raz zo sto behov:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` oneskorí všetko, čo sa posiela do fondu vlákien (`asyncio.to_thread`,
  `Background`), a každé vlákno navkit, navml alebo Navigatora. Spustite to po napísaní testu, ktorý čokoľvek
  otvára, číta, ukladá alebo vypisuje.
- `NAVIGATOR_SLOW_SCANS=1` pridá prehľadávanie adresárov panelov. Test, ktorý zlyhá len s ním, potrebuje `LISTED`.

## Na skutočnom termináli

To, čo falošný terminál ukázať nedokáže (raw režim, skutočne odoslané riadiace sekvencie, `SIGWINCH`), sa testuje
spustením `python -m navigator` na pty. Robí to `tests/test_pty_end_to_end.py`, ktorý sa preskočí, pokiaľ sa o to
výslovne nepožiada:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Postup: fork na pty, nastavenie jeho veľkosti, zápis bajtov klávesov, čítanie toho, čo sa vráti, a odovzdanie
do `pyte`.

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

Dajte potomkovi vlastné `--database` a `--config` a prostredie, ktorého `HOME` a `XDG_*` ukazujú do dočasného
adresára, aby sa nedotkol ničoho vášho.
