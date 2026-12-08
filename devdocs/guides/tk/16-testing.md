<!-- source: f02053352a6d -->
# Testirlemek

Navigator-yň testleri hakyky programmany ekransyz (headless) işledýär: ýasama terminal çyzyljak zady ýazga alýar, wakalar bolsa ýazylman, sikle iberilýär. Bu ýerdäki ähli zat [`navigator.testing`](../../reference/navigator/testing.md) içinde, ony `tests/conftest.py` gaýtadan eksport edýär, plaginler bolsa gönüden-göni import edýär.

## Testleri işletmek

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` netije nähili bolsa-da 0 bilen çykýar: jemleýji setiri okaň.

## Ekransyz Navigator

`Navigator`-y [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) bilen guruň we ony hereketleriň sanawy bilen [`run_app()`](../../reference/navigator/testing.md#run_app) funksiýasyna beriň. `run_app` sikli işe girizýär, hereketleri tertip boýunça ýerine ýetirýär, soňra programmadan çykýar we yzyna gaýdýar.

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

Navigator-yň öz test toplumynda `tests/conftest.py` içindäki awtomatik fiksturalar `Sandbox`-yň edýän işini eýýäm edýär (boş `:memory:` maglumat bazasy, adaty sazlamalar, `tmp_path` astyndaky XDG bukjalary, ilgeklere ýazylan ýok), şonuň üçin ol ýerdäki test diňe programmany gurýar:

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

## Hereketler

Her hereket şularyň biridir:

| Hereket | `run_app` näme edýär |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | ony iberýär, soňra işlenýänçä we çyzylýança garaşýar |
| programmany alýan çagyrylýan obýekt | ony siklde çagyrýar, soňra şol bir görnüşde garaşýar |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` dogry bolýança garaşýar; wagt gutarandan soň testi şowsuz edýär |

Düwmeler düwme tablisalaryndaky ýaly atlandyrylýar: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Ýazylan nyşana onuň teksti gerek: `KeyEvent("n", "n")`.

Bir çagyrylýan obýektden iberilen wakalar bir toplumda düşýär, «bir toplum üçin bir kadr» şeýdip barlanýar. Hereketdäki kadadan çykma testi şol kadadan çykma bilen şowsuz edýär. `run_app` `app.exit(result)`-a näme berlen bolsa, şony gaýtarýar.

## Akymdaky işe garaşmak

`run_app` iberilen wakalara garaşýar, waka diňe başladan işe däl: faýly okamak, göçürmek, işleýjiniň işe giren dialog penjiresi. Netijä `Until` bilen garaşyň, hiç haçan çaklanan sanly boş ädim bilen däl.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn`-yň başladan her ýumuşy (task) gutardy. Açyk galdyrylan dialog penjiresi üçin däl, ol özbaşdak hiç haçan gutarmaýar.
- [`LISTED`](../../reference/navigator/testing.md#listed): her paneliň sanawy geldi. Ony paneli süýşürenden, tertibini üýtgedenden ýa-da gözleg bilen dolduranyňyzdan soň ulanyň.
- `app.modal` ýokardaky dialog penjiresi ýa-da None.

## Sikli özüňiz dolandyrmak

Programma bilen has uzak gepleşik üçin `run_async()`-i öz korutinaňyzda işlediň we [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) we [`handled()`](../../reference/navigator/testing.md#handled) bilen garaşyň:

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

`handled(app)` iberilen her waka işlenýänçä we çyzylýança garaşýar: düwme görünýän hiç zady üýtgetmeli däl bolsa, garaşmaly zat şudur.

## Widjeti ýa-da modeli gönüden-göni synamak

Işleýän sikl bolmasa, reaktiw effektleriň nobatyny hiç zat boşatmaýar. Widjetiň modelini gönüden-göni üýtgedýän test, sikliň toplumlaryň arasynda edişi ýaly, hereket bilen barlagyň arasynda [`settle()`](../../reference/navigator/testing.md#settle) çagyrýar:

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

Widjetiň effektleri `mounted()` içinde başlaýar, şonuň üçin ol ilki janly agaçda bolmaly: ony ýasama terminaldaky `Application`-yň köki ediň.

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

`run_app` arkaly geçýän testlere `settle()` hiç haçan gerek däl. Bir asinhron işleýjini gönüden-göni çagyrmak üçin `awaited(coro)` ony ahyryna çenli işledýär.

## Kadrlar ýa-da çyzyşlar

`FakeTerminal.frames` bir zat ýazan her flush üçin bir ýazgy alýar; `FakeTerminal.painted` olaryň hemmesiniň birleşmesidir. Widjetiň öz çyzyş sanagy çyzyş geçişleriniň sanydyr. Hiç bir öýjügi üýtgetmeýän geçiş hiç zat ýazmaýar, şonuň üçin ikisi tapawutlanýar: göz öňünde tutýanyňyzy barlaň.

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

`FakeTerminal` programmanyň terminaldan näme soraýandygyny hem ýazga alýar: `bells`, `clipboard`, `notifications`, `title`.

## Testlerde maglumat bazasy

Her test boş `:memory:` maglumat bazasyny alýar (`_fresh_database` fiksturasy; `Sandbox` hem şony edýär). Modeller programmadaky ýaly, klas arkaly ulanylýar:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Testiň ýazýan hiç zady `~/.local/state/navigator/navigator.db` faýlyna ýetmeýär; faýly diňe `main()` açýar.

## Ýaryşlary (race) ýüze çykarmak

Iki gurşaw üýtgeýjisi akymlaryň wagtyny duşmançylykly edýär, şonuň üçin şowluga bil baglaýan test ýüz gezekden bir gezek däl-de, her gezek şowsuz bolýar:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` akym howzuna iberilen her zady (`asyncio.to_thread`, `Background`) we navkit-iň, navml-iň ýa-da Navigator-yň her akymyny gijikdirýär. Bir zady açýan, okaýan, ýazdyrýan ýa-da sanawlaýan testi ýazandan soň ony işlediň.
- `NAVIGATOR_SLOW_SCANS=1` panelleriň bukja skanirlemelerini hem goşýar. Diňe şonuň bilen şowsuz bolýan teste `LISTED` gerek.

## Hakyky terminalda

Ýasama terminalyň görkezip bilmeýän zady (raw mode, hakykatdan iberilýän escape kodlary, `SIGWINCH`) `python -m navigator` pty-da işledilip synalýar. `tests/test_pty_end_to_end.py` muny edýär we soralmasa geçirilip goýulýar:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Nusga: pty-da fork ediň, onuň ölçegini goýuň, düwme baýtlaryny ýazyň, yzyna geleni okaň we `pyte`-e beriň.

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

Çaga prosese öz `--database` we `--config` bahalaryny we `HOME` hem-de `XDG_*` üýtgeýjileri wagtlaýyn bukjany görkezýän gurşawy beriň, şonda ol siziň hiç zadyňyza degmez.
