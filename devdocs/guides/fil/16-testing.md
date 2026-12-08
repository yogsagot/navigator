<!-- source: f02053352a6d -->
# Pagte-test

Pinapatakbo ng mga test ng Navigator ang totoong application nang headless: nire-record ng isang pekeng terminal ang
iguguhit sana, at ipinapadala sa loop ang mga event sa halip na i-type. Ang lahat ng narito ay nasa
[`navigator.testing`](../../reference/navigator/testing.md), na ini-re-export ng `tests/conftest.py` at direktang
ini-import ng mga plugin.

## Pagpapatakbo ng mga test

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

Lumalabas nang 0 ang `pytest | tail` anuman ang resulta: basahin ang linya ng buod.

## Headless na Navigator

Buuin ang `Navigator` na may [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) at ibigay ito sa
[`run_app()`](../../reference/navigator/testing.md#run_app) kasama ang listahan ng mga action. Sinisimulan ng `run_app`
ang loop, ina-apply ang mga action ayon sa pagkakasunod, saka isinasara ang application at bumabalik.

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

Sa loob ng sariling suite ng Navigator, ginagawa na ng mga autouse fixture sa `tests/conftest.py` ang ginagawa ng
`Sandbox` (isang walang lamang `:memory:` na database, mga default na setting, mga XDG directory sa ilalim ng
`tmp_path`, walang subscriber ng hook), kaya ang test doon ay bumubuo lang ng app:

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

## Mga action

Ang bawat action ay isa sa:

| Action | Ang ginagawa ng `run_app` |
|---|---|
| isang `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | ipinapadala ito, saka naghihintay hanggang mahawakan at maiguhit ito |
| isang callable na tumatanggap ng app | tinatawag ito sa loop, saka naghihintay sa parehong paraan |
| isang [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | naghihintay hanggang maging totoo ang `predicate(app)`; pinapabagsak ang test pagkatapos ng timeout |

Pinapangalanan ang mga key gaya sa mga key table: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Kailangan ng tinipang character ang teksto nito: `KeyEvent("n", "n")`.

Ang mga event na ipinadala mula sa iisang callable ay napupunta sa iisang batch, at ganito tine-test ang "isang frame
bawat batch". Ang exception sa isang action ay nagpapabagsak sa test sa exception na iyon. Ibinabalik ng `run_app` ang
ibinigay sa `app.exit(result)`.

## Paghihintay sa gawain sa isang thread

Naghihintay ang `run_app` sa mga ipinadalang event, hindi sa gawaing sinimulan lang ng isang event: pagbasa ng file,
pagkopya, dialog na sini-spawn ng handler. Hintayin ang resulta gamit ang `Until`, hindi kailanman sa hinulaang bilang
ng mga walang lamang hakbang.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): natapos na ang bawat task na sinimulan ng `spawn`. Hindi para sa
  dialog na naiwang bukas, na hindi kailanman natatapos nang kusa.
- [`LISTED`](../../reference/navigator/testing.md#listed): dumating na ang listahan ng bawat panel. Gamitin ito
  pagkatapos ilipat ang panel, muling ayusin ito o punuin ito ng isang paghahanap.
- Ang `app.modal` ang dialog na nasa ibabaw, o None.

## Ikaw mismo ang nagpapatakbo ng loop

Para sa mas mahabang pakikipag-usap sa app, patakbuhin ang `run_async()` sa sarili mong coroutine at maghintay gamit ang
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) at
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

Naghihintay ang `handled(app)` hanggang mahawakan at maiguhit ang bawat ipinadalang event: ito ang hinihintay kapag ang
isang key ay hindi dapat magbago ng anumang nakikita.

## Direktang pag-test ng widget o model

Kapag walang tumatakbong loop, walang umuubos sa queue ng mga reactive effect. Ang test na direktang nagbabago ng model
ng widget ay tumatawag ng [`settle()`](../../reference/navigator/testing.md#settle) sa pagitan ng pagkilos at pag-assert,
gaya ng gagawin ng loop sa pagitan ng mga batch:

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

Nagsisimula ang mga effect ng widget sa `mounted()`, kaya kailangang nasa buhay na tree muna ito: gawin itong root ng
isang `Application` sa pekeng terminal.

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

Hindi kailanman kailangan ng `settle()` ng mga test na dumadaan sa `run_app`. Para direktang tawagin ang isang async
handler, pinapatakbo ito ng `awaited(coro)` hanggang matapos.

## Mga frame o mga render

Nakakakuha ang `FakeTerminal.frames` ng isang entry bawat flush na may isinulat; ang `FakeTerminal.painted` ay ang
lahat ng ito na pinagdugtong. Ang sariling bilang ng render ng widget ay ang bilang ng mga paint pass. Walang isinusulat
ang pass na walang binabagong cell, kaya magkaiba ang dalawa: i-assert ang talagang tinutukoy mo.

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

Nire-record din ng `FakeTerminal` ang hinihingi ng application sa terminal: `bells`, `clipboard`, `notifications`,
`title`.

## Ang database sa mga test

Bawat test ay may walang lamang `:memory:` na database (ang fixture na `_fresh_database`; ganoon din ang ginagawa ng
`Sandbox`). Ginagamit ang mga model gaya sa application, sa pamamagitan ng class nila:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Walang isinusulat ang test na umaabot sa `~/.local/state/navigator/navigator.db`; ang `main()` lang ang nagbubukas ng
file.

## Paglalantad ng mga race

Dalawang environment variable ang ginagawang mahirap ang timing ng mga thread, kaya ang test na umaasa sa suwerte ay
pumapalya sa bawat pagkakataon sa halip na minsan sa isang daang takbo:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- Inaantala ng `NAVIGATOR_SLOW_THREADS=SECONDS` ang lahat ng ipinapadala sa thread pool (`asyncio.to_thread`,
  `Background`) at bawat thread ng navkit, navml o Navigator. Patakbuhin ito pagkatapos magsulat ng test na nagbubukas,
  nagbabasa, nagse-save o naglilista ng anuman.
- Idinadagdag ng `NAVIGATOR_SLOW_SCANS=1` ang mga pag-scan ng direktoryo ng mga panel. Ang test na pumapalya lang kapag
  naka-on ito ay nangangailangan ng `LISTED`.

## Sa totoong terminal

Ang hindi kayang ipakita ng pekeng terminal (raw mode, ang mga escape code na talagang ipinapadala, `SIGWINCH`) ay
tine-test sa pagpapatakbo ng `python -m navigator` sa isang pty. Ginagawa ito ng `tests/test_pty_end_to_end.py` at
nilalaktawan maliban kung hilingin:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Ang pattern: mag-fork sa isang pty, itakda ang laki nito, magsulat ng mga byte ng key, basahin ang ibinabalik at ipasa
ito sa `pyte`.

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

Bigyan ang child ng sarili nitong `--database` at `--config`, at ng environment na ang `HOME` at `XDG_*` ay nakaturo sa
isang pansamantalang direktoryo, para wala itong mahawakang sa iyo.
