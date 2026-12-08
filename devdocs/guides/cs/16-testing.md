<!-- source: f02053352a6d -->
# Testování

Testy Navigatoru spouštějí skutečnou aplikaci bez obrazovky: falešný terminál zaznamenává, co by se vykreslilo, a
události se místo psaní posílají do smyčky. Vše zde popsané je v [`navigator.testing`](../../reference/navigator/testing.md),
který `tests/conftest.py` znovu exportuje a zásuvné moduly importují přímo.

## Spouštění testů

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` skončí s kódem 0 bez ohledu na výsledek: čtěte souhrnný řádek.

## Navigator bez obrazovky

Sestavte `Navigator` s [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) a předejte ho
[`run_app()`](../../reference/navigator/testing.md#run_app) se seznamem akcí. `run_app` spustí smyčku, postupně
provede akce, pak aplikaci ukončí a vrátí se.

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

Ve vlastní sadě testů Navigatoru už autouse fixtures v `tests/conftest.py` dělají totéž co `Sandbox` (prázdná
databáze `:memory:`, výchozí nastavení, adresáře XDG pod `tmp_path`, žádní odběratelé hooků), takže test tam jen
sestaví aplikaci:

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

## Akce

Každá akce je jedno z:

| Akce | Co udělá `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | pošle ji a pak čeká, dokud není obsloužena a vykreslena |
| callable přijímající aplikaci | zavolá ho na smyčce a pak čeká stejně |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | čeká, dokud neplatí `predicate(app)`; po vypršení času test selže |

Klávesy se jmenují jako v tabulkách kláves: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Napsaný znak potřebuje svůj text: `KeyEvent("n", "n")`.

Události poslané z jednoho callable přistanou v jedné dávce, a tak se testuje „jeden snímek na dávku“. Výjimka v akci
test shodí s touto výjimkou. `run_app` vrací to, co dostalo `app.exit(result)`.

## Čekání na práci ve vlákně

`run_app` čeká na poslané události, ne na práci, kterou událost jen spustila: čtení souboru, kopírování, dialogové
okno, které spustila obsluha. Na výsledek čekejte pomocí `Until`, nikdy odhadnutým počtem prázdných kroků.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): každá úloha, kterou spustil `spawn`, skončila. Ne pro dialogové
  okno ponechané otevřené, které samo nikdy neskončí.
- [`LISTED`](../../reference/navigator/testing.md#listed): výpis každého panelu dorazil. Použijte ho po přesunu panelu,
  po jeho přeřazení nebo naplnění výsledky hledání.
- `app.modal` je dialogové okno navrchu, nebo None.

## Vlastní řízení smyčky

Pro delší rozhovor s aplikací spusťte `run_async()` ve vlastní korutině a čekejte pomocí
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
a [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` čeká, dokud není každá poslaná událost obsloužena a vykreslena: na to čekejte, když klávesa nemá
změnit nic viditelného.

## Přímé testování widgetu nebo modelu

Bez běžící smyčky nic nevyprazdňuje frontu reaktivních efektů. Test, který mění model widgetu přímo, volá mezi akcí a
ověřením [`settle()`](../../reference/navigator/testing.md#settle), jak by to mezi dávkami udělala smyčka:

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

Efekty widgetu začínají v `mounted()`, takže widget musí být nejdřív v živém stromu: udělejte z něj kořen
`Application` na falešném terminálu.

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

Testy, které jdou přes `run_app`, `settle()` nikdy nepotřebují. Jednu asynchronní obsluhu zavoláte přímo pomocí
`awaited(coro)`, která ji doběhne do konce.

## Snímky, nebo vykreslení

`FakeTerminal.frames` dostane jednu položku za každé vyprázdnění, které něco zapsalo; `FakeTerminal.painted` jsou
všechny spojené dohromady. Vlastní počet vykreslení widgetu je počet průchodů vykreslování. Průchod, který nezmění
žádnou buňku, nezapíše nic, takže se ty dva liší: ověřujte ten, který myslíte.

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

`FakeTerminal` zaznamenává i to, co aplikace žádá po terminálu: `bells`, `clipboard`, `notifications`, `title`.

## Databáze v testech

Každý test dostane prázdnou databázi `:memory:` (fixture `_fresh_database`; `Sandbox` dělá totéž). Modely se
používají jako v aplikaci, přes svou třídu:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nic, co test zapíše, se nedostane do `~/.local/state/navigator/navigator.db`; soubor otevírá jen `main()`.

## Odhalování souběhů

Dvě proměnné prostředí udělají časování vláken nepřátelským, takže test, který spoléhá na štěstí, selže pokaždé, a
ne jednou ze sta běhů:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` zpozdí vše, co se posílá do fondu vláken (`asyncio.to_thread`, `Background`), a
  každé vlákno navkitu, navml nebo Navigatoru. Spusťte ho po napsání testu, který cokoli otevírá, čte, ukládá nebo
  vypisuje.
- `NAVIGATOR_SLOW_SCANS=1` přidá čtení adresářů v panelech. Test, který selže jen s ním, potřebuje `LISTED`.

## Na skutečném terminálu

Co falešný terminál ukázat nemůže (raw režim, skutečně odeslané escape sekvence, `SIGWINCH`), se testuje spuštěním
`python -m navigator` na pty. Dělá to `tests/test_pty_end_to_end.py`, který se přeskočí, pokud o něj výslovně
nepožádáte:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Postup: fork na pty, nastavit jeho velikost, zapsat bajty kláves, přečíst, co se vrátí, a předat to `pyte`.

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

Dejte potomkovi vlastní `--database` a `--config` a prostředí, jehož `HOME` a `XDG_*` ukazují do dočasného adresáře,
aby nesáhl na nic vašeho.
