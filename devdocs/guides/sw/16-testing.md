<!-- source: f02053352a6d -->
# Majaribio

Majaribio ya Navigator huendesha programu halisi bila skrini (headless): terminali bandia hurekodi kile ambacho
kingechorwa, na matukio hutumwa kwa kitanzi badala ya kuandikwa kwa kibodi. Kila kitu hapa kimo katika
[`navigator.testing`](../../reference/navigator/testing.md), ambayo `tests/conftest.py` huisafirisha upya na
programu-jalizi huiingiza moja kwa moja.

## Kuendesha majaribio

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` hutoka na 0 matokeo yoyote yawe: soma mstari wa muhtasari.

## Navigator bila skrini

Jenga `Navigator` pamoja na [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) na uikabidhi kwa
[`run_app()`](../../reference/navigator/testing.md#run_app) pamoja na orodha ya vitendo. `run_app` huanzisha kitanzi,
hutekeleza vitendo kwa mpangilio, kisha hufunga programu na kurudi.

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

Ndani ya mkusanyiko wa majaribio wa Navigator yenyewe, fixture za autouse katika `tests/conftest.py` tayari hufanya
kile `Sandbox` hufanya (hifadhidata tupu ya `:memory:`, mipangilio chaguomsingi, folda za XDG chini ya `tmp_path`,
hakuna wasajili wa hook), hivyo jaribio pale hujenga programu tu:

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

## Vitendo

Kila kitendo ni kimojawapo cha:

| Kitendo | Kile `run_app` hufanya |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | hulituma, kisha husubiri hadi lishughulikiwe na kuchorwa |
| kitu kinachoitika (callable) kinachochukua programu | hukiita kwenye kitanzi, kisha husubiri vivyo hivyo |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | husubiri hadi `predicate(app)` iwe kweli; hufelisha jaribio baada ya muda wa kusubiri kuisha |

Vitufe hutajwa kama katika majedwali ya vitufe: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Herufi inayoandikwa inahitaji maandishi yake: `KeyEvent("n", "n")`.

Matukio yanayotumwa kutoka kitu kimoja kinachoitika huingia katika kundi moja, ndivyo "fremu moja kwa kundi"
inavyojaribiwa. Hitilafu (exception) katika kitendo hufelisha jaribio kwa hitilafu hiyo. `run_app` hurudisha kile
`app.exit(result)` ilipewa.

## Kusubiri kazi kwenye uzi

`run_app` husubiri matukio yaliyotumwa, si kazi ambayo tukio liliianzisha tu: usomaji wa faili, unakili, kisanduku
cha mazungumzo ambacho kishughulikiaji kilizindua. Subiri matokeo kwa `Until`, kamwe si kwa idadi ya hatua tupu
iliyokisiwa.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): kila kazi (task) ambayo `spawn` ilianzisha imeisha. Si kwa
  kisanduku cha mazungumzo kilichoachwa wazi, ambacho hakiishi chenyewe kamwe.
- [`LISTED`](../../reference/navigator/testing.md#listed): orodha ya kila paneli imefika. Itumie baada ya kuhamisha
  paneli, kuipanga upya au kuijaza kwa utafutaji.
- `app.modal` ni kisanduku cha mazungumzo kilicho juu, au None.

## Kuendesha kitanzi mwenyewe

Kwa mazungumzo marefu zaidi na programu, endesha `run_async()` katika coroutine yako mwenyewe na usubiri kwa
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) na
[`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` husubiri hadi kila tukio lililotumwa lishughulikiwe na kuchorwa: cha kusubiri wakati kitufe
kinakusudiwa kubadilisha kitu ambacho huwezi kukiona.

## Kujaribu wijeti au modeli moja kwa moja

Bila kitanzi kinachoendeshwa, hakuna kinachomaliza foleni ya athari tendaji. Jaribio linalobadilisha modeli ya
wijeti moja kwa moja huita [`settle()`](../../reference/navigator/testing.md#settle) kati ya kutenda na kuthibitisha,
kama kitanzi kingefanya kati ya makundi:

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

Athari za wijeti huanza katika `mounted()`, hivyo lazima iwe kwanza katika mti hai: ifanye mzizi wa `Application`
kwenye terminali bandia.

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

Majaribio yanayopitia `run_app` hayahitaji `settle()` kamwe. Kuita kishughulikiaji kimoja cha async moja kwa moja,
`awaited(coro)` hukiendesha hadi kikamilike.

## Fremu au uchoraji

`FakeTerminal.frames` hupata kiingizo kimoja kwa kila flush iliyoandika kitu; `FakeTerminal.painted` ni vyote
vimeunganishwa. Hesabu ya uchoraji ya wijeti yenyewe ni idadi ya mizunguko ya uchoraji. Mzunguko usiobadilisha seli
yoyote hauandiki chochote, hivyo hizo mbili hutofautiana: thibitisha ile unayoikusudia.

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

`FakeTerminal` pia hurekodi kile programu inachoomba kwa terminali: `bells`, `clipboard`, `notifications`, `title`.

## Hifadhidata katika majaribio

Kila jaribio hupata hifadhidata tupu ya `:memory:` (fixture ya `_fresh_database`; `Sandbox` hufanya vivyo hivyo).
Modeli hutumiwa kama katika programu, kupitia darasa lake:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Hakuna kitu ambacho jaribio linaandika kinachofika `~/.local/state/navigator/navigator.db`; ni `main()` tu inayofungua
faili.

## Kufichua mashindano (races)

Vigezo viwili vya mazingira hufanya muda wa nyuzi kuwa wa uhasama, hivyo jaribio linalotegemea bahati hushindwa kila
mara badala ya mara moja katika mia moja:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` huchelewesha kila kitu kinachotumwa kwa thread pool (`asyncio.to_thread`,
  `Background`) na kila uzi wa navkit, navml au Navigator. Kiendeshe baada ya kuandika jaribio linalofungua, kusoma,
  kuhifadhi au kuorodhesha chochote.
- `NAVIGATOR_SLOW_SCANS=1` huongeza uchanganuzi wa folda wa paneli. Jaribio linaloshindwa nacho tu linahitaji
  `LISTED`.

## Kwenye terminali halisi

Kile ambacho terminali bandia haiwezi kuonyesha (hali ghafi, misimbo ya escape inayotumwa kweli, `SIGWINCH`)
hujaribiwa kwa kuendesha `python -m navigator` kwenye pty. `tests/test_pty_end_to_end.py` hufanya hivyo na huachwa
isipoombwa:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Mtindo wenyewe: fork kwenye pty, weka ukubwa wake, andika baiti za vitufe, soma kinachorudi na ukilishe kwa `pyte`.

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

Ipe programu mtoto `--database` na `--config` zake yenyewe, na mazingira ambayo `HOME` na `XDG_*` zake zinaelekeza
ndani ya folda ya muda, ili isiguse chochote chako.
