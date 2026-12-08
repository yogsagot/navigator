<!-- source: f02053352a6d -->
# Testaus

Navigatorin testit ajavat oikeaa sovellusta ilman näyttöä (headless): valepääte tallentaa sen, mitä piirrettäisiin, ja
tapahtumat lähetetään silmukalle kirjoittamisen sijaan. Kaikki tässä kuvattu on moduulissa
[`navigator.testing`](../../reference/navigator/testing.md), jonka `tests/conftest.py` vie edelleen ja jonka
laajennukset tuovat suoraan.

## Testien ajaminen

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` palauttaa 0 tuloksesta riippumatta: lue yhteenvetorivi.

## Navigator ilman näyttöä

Rakenna `Navigator` [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal)-päätteellä ja anna se
funktiolle [`run_app()`](../../reference/navigator/testing.md#run_app) toimintoluettelon kanssa. `run_app` käynnistää
silmukan, suorittaa toiminnot järjestyksessä, lopettaa sitten sovelluksen ja palaa.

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

Navigatorin omassa testisarjassa `tests/conftest.py`:n autouse-fixturet tekevät jo sen, minkä `Sandbox` tekee (tyhjä
`:memory:`-tietokanta, oletusasetukset, XDG-hakemistot `tmp_path`-hakemiston alla, ei koukkujen tilaajia), joten
siellä testi vain rakentaa sovelluksen:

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

## Toiminnot

Kukin toiminto on jokin seuraavista:

| Toiminto | Mitä `run_app` tekee |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | lähettää sen ja odottaa sitten, kunnes se on käsitelty ja piirretty |
| kutsuttava, joka ottaa sovelluksen | kutsuu sitä silmukassa ja odottaa sitten samalla tavalla |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | odottaa, kunnes `predicate(app)` pätee; aikakatkaisun jälkeen testi epäonnistuu |

Näppäimet nimetään kuten näppäintaulukoissa: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Kirjoitettu merkki tarvitsee tekstinsä: `KeyEvent("n", "n")`.

Yhdestä kutsuttavasta lähetetyt tapahtumat päätyvät samaan erään, ja näin testataan periaatetta ”yksi ruutu erää
kohden”. Toiminnossa nostettu poikkeus kaataa testin sillä poikkeuksella. `run_app` palauttaa sen, mitä
`app.exit(result)` sai.

## Säikeessä tehtävän työn odottaminen

`run_app` odottaa lähetettyjä tapahtumia, ei työtä, jonka tapahtuma vain käynnisti: tiedoston lukua, kopiointia tai
valintaikkunaa, jonka käsittelijä käynnisti. Odota tulosta `Until`-ehdolla, älä koskaan arvatulla määrällä tyhjiä
askelia.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): jokainen `spawn`-kutsun käynnistämä tehtävä on päättynyt. Ei
  sovellu auki jätetylle valintaikkunalle, joka ei koskaan pääty itsestään.
- [`LISTED`](../../reference/navigator/testing.md#listed): jokaisen paneelin luettelo on valmis. Käytä sitä paneelin
  siirtämisen, uudelleenlajittelun tai haulla täyttämisen jälkeen.
- `app.modal` on päällimmäinen valintaikkuna tai None.

## Silmukan ohjaaminen itse

Pidempää keskustelua varten sovelluksen kanssa aja `run_async()` omassa korutiinissasi ja odota funktioilla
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

`handled(app)` odottaa, kunnes jokainen lähetetty tapahtuma on käsitelty ja piirretty: sitä odotetaan, kun näppäimen ei
ole tarkoitus muuttaa mitään näkyvää.

## Widgetin tai mallin testaaminen suoraan

Ilman käynnissä olevaa silmukkaa mikään ei tyhjennä reaktiivisten efektien jonoa. Testi, joka muuttaa widgetin mallia
suoraan, kutsuu [`settle()`](../../reference/navigator/testing.md#settle)-funktiota toiminnan ja väittämän välissä,
kuten silmukka tekisi erien välissä:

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

Widgetin efektit alkavat `mounted()`-metodissa, joten widgetin on ensin oltava elävässä puussa: tee siitä
`Application`-olion juuri valepäätteellä.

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

`run_app`-funktion kautta kulkevat testit eivät koskaan tarvitse `settle()`-kutsua. Yksittäisen asynkronisen
käsittelijän voi kutsua suoraan: `awaited(coro)` ajaa sen loppuun.

## Ruudut vai piirtokerrat

`FakeTerminal.frames` saa yhden merkinnän jokaisesta tyhjennyksestä (flush), joka kirjoitti jotain;
`FakeTerminal.painted` on ne kaikki yhdistettyinä. Widgetin oma piirtolaskuri on piirtokertojen määrä. Piirtokerta, joka
ei muuta yhtään solua, ei kirjoita mitään, joten nämä kaksi eroavat: tee väittämä siitä, jota tarkoitat.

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

`FakeTerminal` tallentaa myös sen, mitä sovellus pyytää päätteeltä: `bells`, `clipboard`, `notifications`, `title`.

## Tietokanta testeissä

Jokainen testi saa tyhjän `:memory:`-tietokannan (`_fresh_database`-fixture; `Sandbox` tekee saman). Malleja käytetään
kuten sovelluksessa, luokan kautta:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Mikään testin kirjoittama ei päädy tiedostoon `~/.local/state/navigator/navigator.db`; vain `main()` avaa tiedoston.

## Kilpatilanteiden paljastaminen

Kaksi ympäristömuuttujaa tekee säikeiden ajoituksesta vihamielisen, joten onneen luottava testi epäonnistuu joka kerta
eikä kerran sadasta ajosta:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` viivästää kaikkea säiepooliin lähetettyä (`asyncio.to_thread`, `Background`) sekä
  jokaista navkitin, navml:n tai Navigatorin säiettä. Aja se, kun olet kirjoittanut testin, joka avaa, lukee, tallentaa
  tai listaa jotain.
- `NAVIGATOR_SLOW_SCANS=1` lisää paneelien hakemistojen luvut. Testi, joka epäonnistuu vain sen kanssa, tarvitsee
  `LISTED`-odotuksen.

## Oikealla päätteellä

Se, mitä valepääte ei voi näyttää (raw-tila, todella lähetetyt ohjauskoodit, `SIGWINCH`), testataan ajamalla
`python -m navigator` pty:llä. `tests/test_pty_end_to_end.py` tekee sen, ja se ohitetaan, ellei sitä erikseen pyydetä:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Kaava: haaraudu pty:lle, aseta sen koko, kirjoita näppäinten tavut, lue takaisin tuleva ja syötä se `pyte`:lle.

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

Anna lapsiprosessille oma `--database` ja `--config` sekä ympäristö, jonka `HOME` ja `XDG_*` osoittavat väliaikaiseen
hakemistoon, jotta se ei koske mihinkään sinun omaasi.
