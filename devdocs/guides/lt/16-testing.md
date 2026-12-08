<!-- source: f02053352a6d -->
# Testavimas

Navigator testai paleidžia tikrą programą be ekrano (headless): netikras terminalas įrašo, kas būtų nupiešta, o įvykiai
ne įvedami, bet siunčiami į įvykių ciklą. Visa, kas čia aprašyta, yra [`navigator.testing`](../../reference/navigator/testing.md),
kurį `tests/conftest.py` eksportuoja toliau, o papildiniai importuoja tiesiogiai.

## Testų paleidimas

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` grąžina 0, kad ir koks būtų rezultatas: perskaitykite suvestinės eilutę.

## Navigator be ekrano

Sukurkite `Navigator` su [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) ir perduokite jį
[`run_app()`](../../reference/navigator/testing.md#run_app) kartu su veiksmų sąrašu. `run_app` paleidžia ciklą, iš eilės
pritaiko veiksmus, tada užbaigia programą ir grįžta.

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

Paties Navigator testų rinkinyje automatiškai naudojamos (autouse) fiktūros faile `tests/conftest.py` jau daro tai,
ką daro `Sandbox` (tuščia `:memory:` duomenų bazė, numatytieji nustatymai, XDG katalogai po `tmp_path`, jokių kabliukų
prenumeratorių), todėl testas ten tik sukuria programą:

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

## Veiksmai

Kiekvienas veiksmas yra vienas iš šių:

| Veiksmas | Ką daro `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | jį išsiunčia, tada laukia, kol jis bus apdorotas ir nupieštas |
| iškviečiamas objektas, priimantis programą | jį iškviečia cikle, tada laukia taip pat |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | laukia, kol `predicate(app)` bus teisingas; pasibaigus laikui testas nepavyksta |

Klavišai vadinami kaip klavišų lentelėse: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Įvedamam simboliui reikia jo teksto: `KeyEvent("n", "n")`.

Įvykiai, išsiųsti iš vieno iškviečiamo objekto, patenka į vieną paketą; taip testuojamas principas „vienas kadras
vienam paketui“. Veiksmo išimtis sužlugdo testą su ta išimtimi. `run_app` grąžina tai, kas buvo perduota
`app.exit(result)`.

## Darbo gijoje laukimas

`run_app` laukia išsiųstų įvykių, o ne darbo, kurį įvykis tik pradėjo: failo skaitymo, kopijavimo, apdorojimo
funkcijos paleisto dialogo lango. Rezultato laukite su `Until`, niekada ne su atspėtu tuščių žingsnių skaičiumi.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): kiekviena `spawn` paleista užduotis baigėsi. Netinka atviram
  dialogo langui, kuris pats niekada nesibaigia.
- [`LISTED`](../../reference/navigator/testing.md#listed): kiekvieno skydelio sąrašas yra gautas. Naudokite jį
  perkėlę skydelį, jį perrikiavę ar užpildę paieškos rezultatais.
- `app.modal` yra viršutinis dialogo langas arba None.

## Ciklo valdymas patiems

Ilgesniam pokalbiui su programa paleiskite `run_async()` savo korutinoje ir laukite su
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
ir [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` laukia, kol kiekvienas išsiųstas įvykis bus apdorotas ir nupieštas: to verta laukti, kai klavišas
neturėtų pakeisti nieko, kas matoma.

## Valdiklio ar modelio testavimas tiesiogiai

Be veikiančio ciklo niekas neištuština reaktyviųjų efektų eilės. Testas, kuris tiesiogiai keičia valdiklio modelį,
tarp veiksmo ir tikrinimo kviečia [`settle()`](../../reference/navigator/testing.md#settle), kaip tai darytų ciklas
tarp paketų:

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

Valdiklio efektai prasideda `mounted()`, todėl pirmiausia jis turi būti gyvame medyje: padarykite jį `Application`
šakniniu valdikliu ant netikro terminalo.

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

Testams, einantiems per `run_app`, `settle()` niekada nereikia. Norint tiesiogiai iškviesti vieną asinchroninę
apdorojimo funkciją, `awaited(coro)` ją įvykdo iki galo.

## Kadrai ar atvaizdavimai

`FakeTerminal.frames` gauna po vieną įrašą kiekvienam išvedimui (flush), kuris ką nors įrašė; `FakeTerminal.painted`
yra jie visi kartu. Valdiklio paties atvaizdavimų skaičius yra piešimo praėjimų skaičius. Praėjimas, nepakeitęs nė
vieno langelio, nieko neįrašo, todėl šie du skiriasi: tikrinkite tą, kurį turite omenyje.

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

`FakeTerminal` taip pat įrašo, ko programa prašo iš terminalo: `bells`, `clipboard`, `notifications`, `title`.

## Duomenų bazė testuose

Kiekvienas testas gauna tuščią `:memory:` duomenų bazę (fiktūra `_fresh_database`; `Sandbox` daro tą patį). Modeliai
naudojami kaip ir programoje, per jų klasę:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Niekas, ką įrašo testas, nepasiekia `~/.local/state/navigator/navigator.db`; failą atveria tik `main()`.

## Lenktynių sąlygų išaiškinimas

Du aplinkos kintamieji padaro gijų laiką priešišką, todėl testas, kuris pasikliauja sėkme, nepavyksta kiekvieną kartą,
o ne kartą per šimtą paleidimų:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` uždelsia viską, kas siunčiama į gijų telkinį (`asyncio.to_thread`, `Background`), ir
  kiekvieną navkit, navml ar Navigator giją. Paleiskite jį parašę testą, kuris ką nors atveria, skaito, išsaugo ar
  išvardija.
- `NAVIGATOR_SLOW_SCANS=1` prideda skydelių katalogų nuskaitymus. Testui, kuris nepavyksta tik su juo, reikia `LISTED`.

## Tikrame terminale

Tai, ko netikras terminalas negali parodyti (raw režimas, iš tikrųjų siunčiami valdymo kodai, `SIGWINCH`), testuojama
paleidžiant `python -m navigator` pty įrenginyje. `tests/test_pty_end_to_end.py` tai daro ir praleidžiamas, nebent to
paprašoma:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Šablonas: atšakokite procesą pty įrenginyje, nustatykite jo dydį, įrašykite klavišų baitus, perskaitykite, kas grįžta,
ir perduokite tai `pyte`.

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

Vaikiniam procesui duokite atskirus `--database` ir `--config` bei aplinką, kurios `HOME` ir `XDG_*` rodo į laikiną
katalogą, kad jis nepaliestų nieko jūsų.
