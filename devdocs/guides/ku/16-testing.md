<!-- source: f02053352a6d -->
# Ceribandin

Testên Navigator sepana rastîn bê dîmender (headless) dixebitînin: termînaleke derewîn tiştê ku dê bihata xêz kirin tomar dike, û bûyer li şûna ku bên nivîsandin ji xeleka bûyeran re tên şandin (post). Her tiştê li vir di [`navigator.testing`](../../reference/navigator/testing.md) de ye, ku `tests/conftest.py` dîsa derdixe (re-export) û pêvek rasterast import dikin.

## Xebitandina testan

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` çi encam dibe bila bibe bi 0 derdikeve: rêza kurteyê bixwîne.

## Navigatorek bê dîmender

`Navigator` bi [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal)-ekê ava bike û bi lîsteyeke çalakiyan (actions) bide [`run_app()`](../../reference/navigator/testing.md#run_app). `run_app` xeleka bûyeran dide destpêkirin, çalakiyan bi rêzê bi kar tîne, paşê ji sepanê derdikeve û vedigere.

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

Di nav testên Navigator bi xwe de, fixtureyên autouse yên `tests/conftest.py` jixwe tiştê ku `Sandbox` dike dikin (danegeheke vala ya `:memory:`, mîhengên destpêkê, peldankên XDG di bin `tmp_path` de, bê abonên hookan), ji ber vê testek li wir tenê sepanê ava dike:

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

## Çalakî

Her çalakî yek ji van e:

| Çalakî | Tiştê ku `run_app` dike |
|---|---|
| `Event`-ek (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | wê dişîne, paşê li bendê dimîne heta ku bê bi rê ve birin û xêz kirin |
| fonksiyonek (callable) ku sepanê distîne | wê li ser xeleka bûyeran bang dike, paşê bi heman awayî li bendê dimîne |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | li bendê dimîne heta ku `predicate(app)` rast be; piştî timeoutê testê têk dibe |

Bişkojk wekî di tabloyên bişkojkan de tên navkirin: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Tîpeke ku tê nivîsandin hewceyî nivîsa xwe ye: `KeyEvent("n", "n")`.

Bûyerên ku ji yek fonksiyonê (callable) tên şandin dikevin yek komê (batch), û "ji bo her komê yek çarçove" bi vî awayî tê ceribandin. Îstîsnayek di çalakiyekê de testê bi wê îstîsnayê têk dibe. `run_app` tiştê ku ji `app.exit(result)` re hatibe dayîn vedigerîne.

## Li benda karê li ser threadekê

`run_app` li benda bûyerên şandî dimîne, ne li benda karê ku bûyerek tenê daye destpêkirin: xwendina pelekî, kopîkirinek, diyalogek ku handlerek spawn kiriye. Bi `Until` li benda encamê bimîne, tu caran bi hejmareke texmînkirî ya gavên vala na.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): her erka (task) ku `spawn` daye destpêkirin qediyaye. Ne ji bo diyalogeke vekirî mayî, ku tu caran bi xwe naqede.
- [`LISTED`](../../reference/navigator/testing.md#listed): lîsteya her panelê gihîştiye. Piştî birina panelekê cihekî din, dîsa rêzkirina wê an tijekirina wê bi lêgerînekê bi kar bîne.
- `app.modal` diyaloga herî jor e, an None.

## Xeleka bûyeran bi xwe ajotin

Ji bo axaftineke dirêjtir bi sepanê re, `run_async()` di coroutineya xwe de bixebitîne û bi [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) û [`handled()`](../../reference/navigator/testing.md#handled) li bendê bimîne:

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

`handled(app)` li bendê dimîne heta ku her bûyera şandî bê bi rê ve birin û xêz kirin: ew e tiştê ku divê li bendê bimînî dema bişkojkek tê wateya ku tiştekî xuya neguherîne.

## Ceribandina widgetekê an modelekê rasterast

Bêyî xeleka bûyeran a ku dixebite, tiştek rêza bandorên reaktîf (effects) vala nake. Testek ku modela widgetekê rasterast diguherîne di navbera kirin û piştrastkirinê (assert) de [`settle()`](../../reference/navigator/testing.md#settle) bang dike, wekî ku xeleka bûyeran di navbera koman de dike:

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

Bandorên widgetekê di `mounted()` de dest pê dikin, ji ber vê divê ew pêşî di dareke zindî de be: wê bike widgeta koka `Application`-ekê li ser termînaleke derewîn.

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

Testên ku di `run_app` re derbas dibin tu caran ne hewceyî `settle()` ne. Ji bo bangkirina handlerekî async rasterast, `awaited(coro)` wê heta dawiyê dixebitîne.

## Çarçove an render

`FakeTerminal.frames` ji bo her flush-a ku tiştek nivîsandiye têketinekê distîne; `FakeTerminal.painted` hemû bi hev ve girêdayî ne. Hejmara renderên widgetekê bi xwe hejmara derbasbûnên xêzkirinê (paint passes) ye. Derbasbûnek ku tu şaneyê naguherîne tiştek nanivîse, ji ber vê her du ji hev cuda ne: li ser ya ku mebesta te ye assert bike.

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

`FakeTerminal` tiştê ku sepanek ji termînalê dixwaze jî tomar dike: `bells`, `clipboard`, `notifications`, `title`.

## Danegeh di testan de

Her test danegeheke vala ya `:memory:` distîne (fixtureya `_fresh_database`; `Sandbox` heman tiştî dike). Model wekî di sepanê de, bi rêya class-a xwe tên bikaranîn:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Tiştek ku testek dinivîse nagihîje `~/.local/state/navigator/navigator.db`; tenê `main()` pelekî vedike.

## Derxistina pêşbaziyan (races)

Du guherbarên jîngehê demjimêriya threadan dijwar dikin, da ku testek ku xwe dispêre şansê her car têk biçe, ne carekê di sed xebitandinan de:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` her tiştê ku ji pool-eke threadan re tê şandin (`asyncio.to_thread`, `Background`) û her threada navkit, navml an Navigator dereng dixe. Piştî nivîsandina testekê ku tiştekî vedike, dixwîne, tomar dike an lîste dike, wê bixebitîne.
- `NAVIGATOR_SLOW_SCANS=1` xwendina peldankan a panelan jî lê zêde dike. Testek ku tenê bi vê re têk diçe hewceyî `LISTED`-ekê ye.

## Li ser termînaleke rastîn

Tiştê ku termînaleke derewîn nikare nîşan bide (raw mode, kodên escape yên bi rastî tên şandin, `SIGWINCH`) bi xebitandina `python -m navigator` li ser pty-yekê tê ceribandin. `tests/test_pty_end_to_end.py` vê dike û heta ku neyê xwestin tê derbaskirin (skip):

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Nimûne: li ser pty-yekê fork bike, mezinahiya wê saz bike, baytên bişkojkan binivîse, tiştê ku vedigere bixwîne û bide `pyte`.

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

Ji zarokê (child) re `--database` û `--config`-a wî ya xwe bide, û jîngeheke ku `HOME` û `XDG_*`-a wê nîşanî peldankeke demkî didin, da ku dest nede tu tiştekî te.
