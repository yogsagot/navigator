<!-- source: f02053352a6d -->
# Testimine

Navigatori testid käitavad päris rakendust ekraanita (headless): võltsterminal salvestab selle, mis oleks joonistatud,
ja sündmused postitatakse tsüklisse, mitte ei tipita. Kõik siin olev on moodulis
[`navigator.testing`](../../reference/navigator/testing.md), mida `tests/conftest.py` re-ekspordib ja pluginad otse
impordivad.

## Testide käivitamine

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` lõpetab koodiga 0 olenemata tulemusest: lugege kokkuvõtterida.

## Ekraanita Navigator

Ehitage `Navigator` koos [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal)-iga ja andke see
funktsioonile [`run_app()`](../../reference/navigator/testing.md#run_app) koos tegevuste loendiga. `run_app` käivitab
tsükli, rakendab tegevused järjekorras, seejärel lõpetab rakenduse ja naaseb.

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

Navigatori enda testikomplektis teevad `tests/conftest.py` automaatsed (autouse) fikstuurid juba ära selle, mida teeb
`Sandbox` (tühi `:memory:` andmebaas, vaikeseaded, XDG kataloogid `tmp_path` all, ühtegi konksu tellijat), nii et
seal ehitab test ainult rakenduse:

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

## Tegevused

Iga tegevus on üks järgmistest:

| Tegevus | Mida `run_app` teeb |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | postitab selle, seejärel ootab, kuni see on käsitletud ja joonistatud |
| väljakutsutav, mis võtab rakenduse | kutsub selle tsüklis välja, seejärel ootab samamoodi |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | ootab, kuni `predicate(app)` kehtib; ajalõpu järel kukutab testi läbi |

Klahvid nimetatakse nagu klahvitabelites: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Tipitud märk vajab oma teksti: `KeyEvent("n", "n")`.

Ühest väljakutsutavast postitatud sündmused satuvad ühte paketti, ja nii testitaksegi põhimõtet „üks kaader paketi
kohta“. Erind tegevuses kukutab testi selle erindiga läbi. `run_app` tagastab selle, mis anti `app.exit(result)`-ile.

## Lõimes tehtava töö ootamine

`run_app` ootab postitatud sündmusi, mitte tööd, mida sündmus ainult alustas: faili lugemist, kopeerimist,
dialoogiakent, mille käsitleja käivitas. Oodake tulemust `Until`-iga, mitte kunagi oletatud arvu tühjade sammudega.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): iga ülesanne, mille `spawn` käivitas, on lõppenud. Mitte avatuks
  jäetud dialoogiakna jaoks, mis ei lõpe kunagi iseenesest.
- [`LISTED`](../../reference/navigator/testing.md#listed): iga paneeli loend on kohale jõudnud. Kasutage seda pärast
  paneeli liigutamist, ümbersorteerimist või otsinguga täitmist.
- `app.modal` on pealmine dialoogiaken või None.

## Tsükli ise juhtimine

Pikemaks vestluseks rakendusega käivitage `run_async()` oma korutiinis ja oodake funktsioonidega
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
ja [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` ootab, kuni iga postitatud sündmus on käsitletud ja joonistatud: seda tasub oodata, kui klahv ei peaks
muutma midagi, mida näha võib.

## Vidina või mudeli otse testimine

Ilma töötava tsüklita ei tühjenda miski reaktiivsete efektide järjekorda. Test, mis muudab vidina mudelit otse,
kutsub tegevuse ja kontrollimise vahel välja [`settle()`](../../reference/navigator/testing.md#settle), nagu tsükkel
teeks pakettide vahel:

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

Vidina efektid algavad meetodis `mounted()`, nii et see peab esmalt olema elavas puus: tehke see võltsterminalil
oleva `Application`-i juureks.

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

Testid, mis käivad läbi `run_app`-i, ei vaja kunagi `settle()`-it. Ühe asünkroonse käsitleja otse väljakutsumiseks
käitab `awaited(coro)` selle lõpuni.

## Kaadrid või renderdused

`FakeTerminal.frames` saab ühe kirje iga väljastuse kohta, mis midagi kirjutas; `FakeTerminal.painted` on need kõik
kokku liidetuna. Vidina enda renderduste arv on joonistuskäikude arv. Käik, mis ühtegi lahtrit ei muuda, ei kirjuta
midagi, nii et need kaks erinevad: kontrollige seda, mida mõtlete.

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

`FakeTerminal` salvestab ka selle, mida rakendus terminalilt palub: `bells`, `clipboard`, `notifications`, `title`.

## Andmebaas testides

Iga test saab tühja `:memory:` andmebaasi (fikstuur `_fresh_database`; `Sandbox` teeb sama). Mudeleid kasutatakse
nagu rakenduses, nende klassi kaudu:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Miski, mida test kirjutab, ei jõua faili `~/.local/state/navigator/navigator.db`; faili avab ainult `main()`.

## Võidujooksude väljaselgitamine

Kaks keskkonnamuutujat muudavad lõimede ajastuse vaenulikuks, nii et test, mis loodab õnnele, kukub läbi iga kord,
mitte üks kord saja käivituse kohta:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` viivitab kõike, mis saadetakse lõimekogumisse (`asyncio.to_thread`, `Background`),
  ja iga navkiti, navml-i või Navigatori lõime. Käivitage see pärast testi kirjutamist, mis avab, loeb, salvestab või
  loetleb midagi.
- `NAVIGATOR_SLOW_SCANS=1` lisab paneelide kataloogide skaneerimise. Test, mis kukub läbi ainult sellega, vajab
  `LISTED`-it.

## Päris terminalil

Seda, mida võltsterminal näidata ei saa (toores režiim, tegelikult saadetud paojadad, `SIGWINCH`), testitakse
käivitades `python -m navigator` pty-l. `tests/test_pty_end_to_end.py` teeb seda ja jäetakse vahele, kui seda ei
paluta:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Muster: hargnege pty-l, seadke selle suurus, kirjutage klahvide baite, lugege tagasitulevat ja söötke see `pyte`-le.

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

Andke lapsprotsessile oma `--database` ja `--config` ning keskkond, mille `HOME` ja `XDG_*` osutavad ajutisse
kataloogi, nii et see ei puuduta midagi teie omast.
