<!-- source: f02053352a6d -->
# Prófanir

Prófanir Navigator keyra raunverulega forritið skjálaust (headless): gerviútstöð skráir það sem yrði teiknað, og
atburðir eru sendir á lykkjuna í stað þess að vera slegnir inn. Allt hér er í
[`navigator.testing`](../../reference/navigator/testing.md), sem `tests/conftest.py` endurútflytur og viðbætur flytja
inn beint.

## Að keyra prófanirnar

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` skilar 0 hver sem niðurstaðan er: lestu samantektarlínuna.

## Skjálaus Navigator

Smíðaðu `Navigator` með [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) og afhentu það
[`run_app()`](../../reference/navigator/testing.md#run_app) ásamt lista af aðgerðum. `run_app` ræsir lykkjuna,
framkvæmir aðgerðirnar í röð, lokar síðan forritinu og skilar.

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

Innan prófanasafns Navigator sjálfs gera sjálfvirku fixture-föllin í `tests/conftest.py` nú þegar það sem `Sandbox`
gerir (tóman `:memory:`-gagnagrunn, sjálfgefnar stillingar, XDG-möppur undir `tmp_path`, enga áskrifendur að
krókum), svo prófun þar smíðar aðeins forritið:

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

## Aðgerðir

Hver aðgerð er eitt af þessu:

| Aðgerð | Það sem `run_app` gerir |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | sendir hann, bíður síðan þar til hann er meðhöndlaður og teiknaður |
| fall sem tekur við forritinu | kallar á það á lykkjunni, bíður síðan á sama hátt |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | bíður þar til `predicate(app)` er satt; prófunin mistekst eftir tímamörkin |

Lyklar eru nefndir eins og í lyklatöflum: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Innsleginn stafur þarf texta sinn: `KeyEvent("n", "n")`.

Atburðir sem eru sendir úr einu falli lenda í einni runu, og þannig er „einn rammi á runu“ prófað. Undantekning í
aðgerð lætur prófunina mistakast með þeirri undantekningu. `run_app` skilar því sem `app.exit(result)` fékk.

## Að bíða eftir vinnu á þræði

`run_app` bíður eftir sendum atburðum, ekki eftir vinnu sem atburður aðeins hóf: lestri skrár, afritun, svarglugga
sem meðhöndlari ræsti. Bíddu eftir niðurstöðunni með `Until`, aldrei með ágiskuðum fjölda tómra skrefa.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): öll verk sem `spawn` ræsti hafa lokið. Ekki fyrir svarglugga sem
  er skilinn eftir opinn, því hann lýkur aldrei af sjálfu sér.
- [`LISTED`](../../reference/navigator/testing.md#listed): listi hvers spjalds er kominn. Notaðu það eftir að spjald er
  fært, endurraðað eða fyllt með leit.
- `app.modal` er svarglugginn efst, eða None.

## Að stýra lykkjunni sjálfur

Fyrir lengri samskipti við forritið skaltu keyra `run_async()` í eigin coroutine og bíða með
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

`handled(app)` bíður þar til hver sendur atburður er meðhöndlaður og teiknaður: það sem á að bíða eftir þegar lykill á
ekki að breyta neinu sem sést.

## Að prófa viðmótshluta eða líkan beint

Án keyrandi lykkju tæmir ekkert biðröð hvarfgjarnra áhrifafalla. Prófun sem breytir líkani viðmótshluta beint kallar á
[`settle()`](../../reference/navigator/testing.md#settle) milli aðgerðar og staðhæfingar, eins og lykkjan myndi gera
milli runa:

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

Áhrifaföll viðmótshluta hefjast í `mounted()`, svo hann þarf fyrst að vera í lifandi tré: gerðu hann að rót
`Application` á gerviútstöð.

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

Prófanir sem fara í gegnum `run_app` þurfa aldrei `settle()`. Til að kalla beint á einn ósamstilltan (async)
meðhöndlara keyrir `awaited(coro)` hann til enda.

## Rammar eða teikningar

`FakeTerminal.frames` fær eina færslu fyrir hverja tæmingu (flush) sem skrifaði eitthvað; `FakeTerminal.painted` er
þær allar skeyttar saman. Eigin teikningafjöldi viðmótshluta er fjöldi teikniumferða. Umferð sem breytir engum reit
skrifar ekkert, svo þetta tvennt er ólíkt: staðhæfðu um það sem þú átt við.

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

`FakeTerminal` skráir líka það sem forrit biður útstöð um: `bells`, `clipboard`, `notifications`, `title`.

## Gagnagrunnurinn í prófunum

Hver prófun fær tóman `:memory:`-gagnagrunn (fixture-fallið `_fresh_database`; `Sandbox` gerir það sama). Líkön eru
notuð eins og í forritinu, í gegnum klasann sinn:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Ekkert sem prófun skrifar nær í `~/.local/state/navigator/navigator.db`; aðeins `main()` opnar skrá.

## Að afhjúpa kapphlaup (race conditions)

Tvær umhverfisbreytur gera tímasetningu þráða fjandsamlega, svo prófun sem treystir á heppni mistekst í hvert sinn í
stað einu sinni í hundrað keyrslum:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` seinkar öllu sem er sent í þráðasafn (`asyncio.to_thread`, `Background`) og hverjum
  þræði navkit, navml eða Navigator. Keyrðu það eftir að þú skrifar prófun sem opnar, les, vistar eða listar eitthvað.
- `NAVIGATOR_SLOW_SCANS=1` bætir við möppuskönnunum spjaldanna. Prófun sem mistekst aðeins með því þarf `LISTED`.

## Á raunverulegri útstöð

Það sem gerviútstöð getur ekki sýnt (hráhamur, stýriraðirnar sem eru raunverulega sendar, `SIGWINCH`) er prófað með því
að keyra `python -m navigator` á pty. `tests/test_pty_end_to_end.py` gerir það og er sleppt nema beðið sé um það:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Mynstrið: kvíslaðu (fork) á pty, stilltu stærð hennar, skrifaðu lyklabæti, lestu það sem kemur til baka og sendu það
til `pyte`.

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

Gefðu barnaferlinu eigin `--database` og `--config`, og umhverfi þar sem `HOME` og `XDG_*` vísa í tímabundna möppu,
svo það snerti ekkert af þínu.
