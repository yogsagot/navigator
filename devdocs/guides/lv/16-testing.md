<!-- source: f02053352a6d -->
# Testēšana

Navigator testi darbina īsto lietotni bez ekrāna: viltots terminālis pieraksta, kas tiktu uzzīmēts, un notikumi tiek
nosūtīti ciklam, nevis ierakstīti ar tastatūru. Viss šeit aprakstītais atrodas
[`navigator.testing`](../../reference/navigator/testing.md), ko `tests/conftest.py` eksportē tālāk un spraudņi importē
tieši.

## Testu palaišana

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` beidzas ar 0 neatkarīgi no rezultāta: izlasiet kopsavilkuma rindu.

## Navigator bez ekrāna

Izveidojiet `Navigator` ar [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) un nododiet to
[`run_app()`](../../reference/navigator/testing.md#run_app) kopā ar darbību sarakstu. `run_app` palaiž ciklu, izpilda
darbības pēc kārtas, tad aizver lietotni un atgriežas.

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

Navigator paša testu komplektā automātiskās (autouse) fiksācijas failā `tests/conftest.py` jau dara to, ko dara
`Sandbox` (tukša `:memory:` datubāze, noklusējuma iestatījumi, XDG direktorijas zem `tmp_path`, neviena āķu
abonenta), tāpēc tur tests tikai izveido lietotni:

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

## Darbības

Katra darbība ir viens no šiem:

| Darbība | Ko dara `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | nosūta to, tad gaida, līdz tas ir apstrādāts un uzzīmēts |
| izsaucams objekts, kas pieņem lietotni | izsauc to ciklā, tad gaida tāpat |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | gaida, līdz `predicate(app)` ir patiess; pēc noildzes tests neizdodas |

Taustiņus nosauc tāpat kā taustiņu tabulās: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Ievadītai rakstzīmei vajag tās tekstu: `KeyEvent("n", "n")`.

Notikumi, kas nosūtīti no viena izsaucama objekta, nonāk vienā paketē, un tā tiek testēts princips „viens kadrs uz
paketi”. Izņēmums darbībā izraisa testa neveiksmi ar šo izņēmumu. `run_app` atgriež to, kas tika nodots
`app.exit(result)`.

## Gaidīšana uz darbu pavedienā

`run_app` gaida nosūtītos notikumus, nevis darbu, ko notikums tikai uzsāka: faila nolasīšanu, kopēšanu, dialogu, ko
palaida apstrādātājs. Gaidiet rezultātu ar `Until`, nekad ar uzminētu tukšu soļu skaitu.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): katrs uzdevums, ko uzsāka `spawn`, ir beidzies. Nav
  piemērots atvērtam dialogam, kas pats nekad nebeidzas.
- [`LISTED`](../../reference/navigator/testing.md#listed): katra paneļa saraksts ir pienācis. Izmantojiet to pēc
  paneļa pārvietošanas, pārkārtošanas vai aizpildīšanas ar meklēšanas rezultātiem.
- `app.modal` ir augšējais dialogs vai None.

## Cikla vadīšana pašam

Garākai sarunai ar lietotni palaidiet `run_async()` savā korutīnā un gaidiet ar
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
un [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` gaida, līdz katrs nosūtītais notikums ir apstrādāts un uzzīmēts: to gaidiet, ja taustiņam nav jāmaina
nekas redzams.

## Logrīka vai modeļa testēšana tieši

Bez darbojoša cikla neviens neiztukšo reaktīvo efektu rindu. Tests, kas tieši maina logrīka modeli, izsauc
[`settle()`](../../reference/navigator/testing.md#settle) starp darbību un pārbaudi, kā to darītu cikls starp
paketēm:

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

Logrīka efekti sākas `mounted()`, tāpēc tam vispirms jābūt dzīvā kokā: padariet to par `Application` sakni uz viltota
termināļa.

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

Testiem, kas iet caur `run_app`, `settle()` nekad nav vajadzīgs. Lai tieši izsauktu vienu asinhronu apstrādātāju,
`awaited(coro)` to izpilda līdz galam.

## Kadri vai renderēšanas

`FakeTerminal.frames` saņem vienu ierakstu par katru izvadi (flush), kas kaut ko uzrakstīja; `FakeTerminal.painted`
ir tie visi kopā. Logrīka paša renderēšanas skaits ir zīmēšanas gājienu skaits. Gājiens, kas nemaina nevienu šūnu,
neko neuzraksta, tāpēc abi skaitļi atšķiras: pārbaudiet to, kuru domājat.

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

`FakeTerminal` pieraksta arī to, ko lietotne prasa terminālim: `bells`, `clipboard`, `notifications`, `title`.

## Datubāze testos

Katrs tests saņem tukšu `:memory:` datubāzi (fiksācija `_fresh_database`; `Sandbox` dara to pašu). Modeļus izmanto
tāpat kā lietotnē, caur to klasi:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nekas, ko tests ieraksta, nenonāk `~/.local/state/navigator/navigator.db`; failu atver tikai `main()`.

## Sacensību stāvokļu atklāšana

Divi vides mainīgie padara pavedienu laiku naidīgu, tāpēc tests, kas paļaujas uz veiksmi, neizdodas katru reizi,
nevis reizi simts palaišanās:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` aizkavē visu, kas nosūtīts pavedienu pūlam (`asyncio.to_thread`, `Background`), un
  katru navkit, navml vai Navigator pavedienu. Palaidiet to pēc tam, kad esat uzrakstījis testu, kas kaut ko atver,
  nolasa, saglabā vai uzskaita.
- `NAVIGATOR_SLOW_SCANS=1` pievieno paneļu direktoriju skenēšanu. Testam, kas neizdodas tikai ar to, vajag `LISTED`.

## Īstā terminālī

To, ko viltots terminālis nevar parādīt (raw režīmu, faktiski nosūtītās vadības secības, `SIGWINCH`), testē, palaižot
`python -m navigator` uz pty. `tests/test_pty_end_to_end.py` to dara, un to izlaiž, ja vien to nepieprasa:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Paraugs: sazarot procesu uz pty, iestatīt tā izmēru, rakstīt taustiņu baitus, nolasīt atbildi un padot to `pyte`.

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

Piešķiriet bērnprocesam savu `--database` un `--config`, kā arī vidi, kuras `HOME` un `XDG_*` norāda uz pagaidu
direktoriju, lai tas neskartu neko no jūsu failiem.
