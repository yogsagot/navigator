<!-- source: f02053352a6d -->
# Probak

Navigatorren probek benetako aplikazioa pantailarik gabe exekutatzen dute: terminal faltsu batek margotuko litzatekeena erregistratzen du, eta gertaerak begiztara bidaltzen dira, idatzi ordez. Hemengo guztia [`navigator.testing`](../../reference/navigator/testing.md) moduluan dago; `tests/conftest.py` fitxategiak berriro esportatzen du, eta osagarriek zuzenean inportatzen dute.

## Probak exekutatzea

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` komandoak 0 itzultzen du emaitza edozein dela ere: irakurri laburpen-lerroa.

## Navigator bat pantailarik gabe

Eraiki `Navigator` [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) batekin eta eman [`run_app()`](../../reference/navigator/testing.md#run_app) funtzioari ekintza-zerrenda batekin. `run_app` funtzioak begizta abiarazten du, ekintzak ordenan aplikatzen ditu, gero aplikaziotik irteten da eta itzultzen da.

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

Navigatorren beraren proba-multzoaren barruan, `tests/conftest.py` fitxategiko autouse fixture-ek `Sandbox` klaseak egiten duena egiten dute jada (`:memory:` datu-base huts bat, ezarpen lehenetsiak, XDG karpetak `tmp_path` azpian, amuetako harpidedunik ez), beraz han proba batek aplikazioa eraikitzea besterik ez du egiten:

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

## Ekintzak

Ekintza bakoitza hauetako bat da:

| Ekintza | Zer egiten duen `run_app` funtzioak |
|---|---|
| `Event` bat (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | bidaltzen du, eta gero itxaroten du kudeatu eta margotu arte |
| aplikazioa hartzen duen deigarri bat | begiztan deitzen du, eta gero era berean itxaroten du |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` bat | `predicate(app)` bete arte itxaroten du; proba huts eginarazten du denbora-muga igarotakoan |

Teklak tekla-tauletan bezala izendatzen dira: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Idatzitako karaktere batek bere testua behar du: `KeyEvent("n", "n")`.

Deigarri batetik bidalitako gertaerak sorta bakarrean iristen dira, eta horrela probatzen da «fotograma bat sortako». Ekintza bateko salbuespen batek proba huts eginarazten du salbuespen horrekin. `run_app` funtzioak `app.exit(result)` metodoari emandakoa itzultzen du.

## Hari bateko lanaren zain egotea

`run_app` funtzioak bidalitako gertaeren zain itxaroten du, ez gertaera batek abiarazi besterik egin ez duen lanaren zain: fitxategi-irakurketa bat, kopia bat, kudeatzaile batek abiarazitako elkarrizketa-koadro bat. Itxaron emaitzari `Until` erabiliz, inoiz ez asmatutako urrats huts kopuru batekin.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` metodoak abiarazitako ataza guztiak amaitu dira. Ez da zabalik utzitako elkarrizketa-koadro baterako, hura ez baita inoiz berez amaitzen.
- [`LISTED`](../../reference/navigator/testing.md#listed): panel guztien zerrendak iritsi dira. Erabili panel bat mugitu, berriro ordenatu edo bilaketa batekin bete ondoren.
- `app.modal` goiko elkarrizketa-koadroa da, edo None.

## Begizta zuk zeuk gidatzea

Aplikazioarekin elkarrizketa luzeago baterako, exekutatu `run_async()` zure korrutina batean eta itxaron [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) eta [`handled()`](../../reference/navigator/testing.md#handled) funtzioekin:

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

`handled(app)` funtzioak bidalitako gertaera guztiak kudeatu eta margotu arte itxaroten du: hori da itxaron beharrekoa tekla batek ikus daitekeen ezer aldatu behar ez duenean.

## Widget bat edo eredu bat zuzenean probatzea

Begizta exekutatzen ari ez bada, ezerk ez du efektu erreaktiboen ilara husten. Widget baten eredua zuzenean aldatzen duen proba batek [`settle()`](../../reference/navigator/testing.md#settle) deitzen du ekin eta baieztatu bitartean, begiztak sorten artean egingo lukeen bezala:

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

Widget baten efektuak `mounted()` metodoan hasten dira, beraz lehenik zuhaitz bizi batean egon behar du: egin ezazu `Application` baten erro terminal faltsu batean.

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

`run_app` bidez doazen probek ez dute inoiz `settle()` behar. Kudeatzaile asinkrono bat zuzenean deitzeko, `awaited(coro)` funtzioak amaierara arte exekutatzen du.

## Fotogramak ala errendatzeak

`FakeTerminal.frames` zerrendak sarrera bat jasotzen du zerbait idatzi duen hustuketa (flush) bakoitzeko; `FakeTerminal.painted` guztiak elkartuta da. Widget baten errendatze-kontagailua margotze-pasaldien kopurua da. Gelaxkarik aldatzen ez duen pasaldi batek ez du ezer idazten, beraz biak desberdinak dira: baieztatu esan nahi duzunaren gainean.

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

`FakeTerminal` klaseak aplikazio batek terminalari eskatzen diona ere erregistratzen du: `bells`, `clipboard`, `notifications`, `title`.

## Datu-basea probetan

Proba bakoitzak `:memory:` datu-base huts bat jasotzen du (`_fresh_database` fixture-a; `Sandbox` klaseak gauza bera egiten du). Ereduak aplikazioan bezala erabiltzen dira, haien klasearen bidez:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Proba batek idazten duen ezer ez da `~/.local/state/navigator/navigator.db` fitxategira iristen; `main()` funtzioak bakarrik irekitzen du fitxategi bat.

## Lasterketa-baldintzak azaleratzea

Bi ingurune-aldagaik harien denbora-neurketa etsai bihurtzen dute, eta horrela zorteaz baliatzen den proba batek beti huts egiten du, ehun exekuziotik behin egin beharrean:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` aldagaiak atzeratu egiten ditu hari-multzo batera bidalitako guztia (`asyncio.to_thread`, `Background`) eta navkit-en, navml-en edo Navigatorren hari guztiak. Exekutatu edozer irekitzen, irakurtzen, gordetzen edo zerrendatzen duen proba bat idatzi ondoren.
- `NAVIGATOR_SLOW_SCANS=1` aldagaiak panelen karpeta-eskaneatzeak gehitzen ditu. Harekin bakarrik huts egiten duen proba batek `LISTED` bat behar du.

## Benetako terminal batean

Terminal faltsu batek erakutsi ezin duena (modu gordina, benetan bidalitako ihes-kodeak, `SIGWINCH`) `python -m navigator` pty batean exekutatuz probatzen da. `tests/test_pty_end_to_end.py` fitxategiak hori egiten du, eta saltatu egiten da eskatzen ez bada:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Eredua: sortu prozesu umea pty batean, ezarri haren tamaina, idatzi teklen byteak, irakurri itzultzen dena eta eman `pyte`-ri.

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

Eman prozesu umeari bere `--database` eta `--config`, eta `HOME` eta `XDG_*` aldagaiak aldi baterako karpeta batera seinalatzen dituen ingurune bat, zure ezer ukitu ez dezan.
