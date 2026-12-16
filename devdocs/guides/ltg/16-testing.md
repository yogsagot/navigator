<!-- source: f02053352a6d -->
# Testēšona

Navigator testi dorbynoj eistū lītuotni bez ekrana: vylteigs terminals pīroksta, kas tyktu nūzeimāts, i nūtykumi
teik syuteiti ciklam, na īraksteiti ar klaviaturu. Vyss, kas ite aprakstāts, atsarūn
[`navigator.testing`](../../reference/navigator/testing.md), kuru `tests/conftest.py` eksportej tuoļuok i spraudni
importej tīši.

## Testu palaišona

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` beidzās ar 0 naatkareigi nu rezultata: izlosi kūpsavylkuma rindu.

## Navigator bez ekrana

Izveidoj `Navigator` ar [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) i nūdūd jū
[`run_app()`](../../reference/navigator/testing.md#run_app) kūpā ar dareibu sarokstu. `run_app` palaiž ciklu,
izpylda dareibys piec kuortys, tod aiztaisa lītuotni i atsagrīž.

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

Navigator poša testu komplektā automatiskuos (autouse) fiksacejis (fixture) failā `tests/conftest.py` jau dora tū,
kū dora `Sandbox` (tukša `:memory:` datubaze, nūklusiejuma īstatejumi, XDG direktorejis zam `tmp_path`, nivīna uoķu
abonenta), tuopec tī tests viņ izveidoj lītuotni:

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

## Dareibys

Kotra dareiba ir vīna nu itūs:

| Dareiba | Kū dora `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | nūsyuta jū, tod gaida, cikom tys ir apstruoduots i nūzeimāts |
| izsaucams objekts, kas pījem lītuotni | izsauc jū ciklā, tod gaida tai pat |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | gaida, cikom `predicate(app)` ir patīss; piec nūyldzis tests naizadūd |

Tausteņus sauc tai pat kai taustenu tabuluos: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Īrakstātai zeimei vajag juos tekstu: `KeyEvent("n", "n")`.

Nūtykumi, kas nūsyuteiti nu vīna izsaucama objekta, nūkļyust vīnā paketē, i tai teik testāts princips „vīns kadrs
iz paketi”. Izjāmums dareibā izraisa testa naveiksmi ar itū izjāmumu. `run_app` atdūd tū, kas tyka nūdūts
`app.exit(result)`.

## Gaidiešona iz dorbu pavadīnī

`run_app` gaida nūsyuteitūs nūtykumus, na dorbu, kuru nūtykums viņ aizsuoce: faila nūlasiešonu, kopiešonu, dialogu,
kuru palaide apstruoduotuojs. Gaidi rezultatu ar `Until`, nikod ar uzminātu tukšu sūļu skaitu.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): kotrs uzdavums, kuru aizsuoce `spawn`, ir beidzīs. Nadar
  vaļā palyktam dialogam, kurs pats nikod nabeidzās.
- [`LISTED`](../../reference/navigator/testing.md#listed): kotra paneļa saroksts ir atguojs. Lītoj jū piec paneļa
  puorvītuošonys, puorkuortuošonys voi aizpyldeišonys ar meklēšonys rezultatim.
- `app.modal` ir augšejais dialogs voi None.

## Cikla vadeišona pošam

Garuokai sarunai ar lītuotni palaid `run_async()` sovā korutinā i gaidi ar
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

`handled(app)` gaida, cikom kotrs nūsyuteitais nūtykums ir apstruoduots i nūzeimāts: tū gaidi, ka tausteņam
nikas radzams nav juomaina.

## Lūgreika voi modeļa testēšona tīši

Bez struoduojūša cikla nivīns naiztukšoj reaktivūs efektu rindu. Tests, kas tīši maina lūgreika (widget) modeli,
sauc [`settle()`](../../reference/navigator/testing.md#settle) storp dareibu i puorbaudi, kai tū dareitu cikls storp
paketem:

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

Lūgreika efekti suocās `mounted()`, tuopec jam vyspyrms juobyun dzeivā kūkā: padori jū par `Application` sakni iz
vylteiga terminaļa.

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

Testim, kas īt cauri `run_app`, `settle()` nikod navajag. Kab tīši izsauktu vīnu asinhronu apstruoduotuoju,
`awaited(coro)` jū izpylda leidz golam.

## Kadri voi renderiešonys

`FakeTerminal.frames` daboj vīnu īrokstu par kotru izvadi (flush), kas kaut kū īraksteja; `FakeTerminal.painted` ir
jī vysi kūpā. Lūgreika poša renderiešonu skaits ir zeimiešonys guojīnu skaits. Guojīns, kas namaina nivīnys šyunys,
nikuo naīroksta, tuopec obi skaitli atsaškir: puorbaudi tū, kuru dūmoj.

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

`FakeTerminal` pīroksta ari tū, kū lītuotne prosa terminalam: `bells`, `clipboard`, `notifications`, `title`.

## Datubaze testūs

Kotrs tests daboj tukšu `:memory:` datubazi (fiksaceja `_fresh_database`; `Sandbox` dora tū pošu). Modeļus lītoj tai
pat kai lītuotnē, cauri jūs klasei:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nikas, kū tests īroksta, nanūkļyust `~/.local/state/navigator/navigator.db`; failu attaisa viņ `main()`.

## Sacīkšu stuovūkļu atkluošona

Divi vidis maineigī padora pavadīnu laiku naideigu, tuopec tests, kas paļaunās iz veiksmi, naizadūd kotru reizi, na
reizi symts palaišonu:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` aizkavej vysu, kas nūsyuteits pavadīnu pyulam (`asyncio.to_thread`,
  `Background`), i kotru navkit, navml voi Navigator pavadīnu. Palaid jū piec tuo, kai esi uzraksteis testu, kas kaut
  kū attaisa, nūlosa, saglobuoj voi uzskaita.
- `NAVIGATOR_SLOW_SCANS=1` pīlīk paneļu direktoreju skenēšonu. Testam, kas naizadūd viņ ar jū, vajag `LISTED`.

## Eistā terminalī

Tū, kū vylteigs terminals navar parūdeit (raw režimu, faktiski nūsyuteituos vadeibys sekvencis, `SIGWINCH`), testej,
palaižūt `python -m navigator` iz pty. `tests/test_pty_end_to_end.py` tū dora, i jū izlaiž, ka viņ tū naprosa:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Paraugs: sazaruot procesu iz pty, īstateit juo lelumu, raksteit tausteņu baitus, nūlaseit atbiļdi i padūt jū `pyte`.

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

Dūd bārnprocesam sovu `--database` i `--config`, i vidi, kuruos `HOME` i `XDG_*` ruoda iz pagaidu direktoreju, kab
jis naaizskartu nikuo nu tovim failim.
