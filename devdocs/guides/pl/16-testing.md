<!-- source: f02053352a6d -->
# Testowanie

Testy Navigatora uruchamiają prawdziwą aplikację bez ekranu (headless): udawany terminal zapisuje to, co zostałoby
narysowane, a zdarzenia są wysyłane do pętli zamiast wpisywane. Wszystko opisane tutaj znajduje się w
[`navigator.testing`](../../reference/navigator/testing.md), który `tests/conftest.py` ponownie eksportuje, a wtyczki
importują bezpośrednio.

## Uruchamianie testów

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` kończy się kodem 0 bez względu na wynik: należy przeczytać wiersz podsumowania.

## Navigator bez ekranu

Należy zbudować `Navigator` z [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) i przekazać go do
[`run_app()`](../../reference/navigator/testing.md#run_app) wraz z listą akcji. `run_app` uruchamia pętlę, stosuje
akcje po kolei, po czym kończy aplikację i wraca.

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

W ramach własnego zestawu testów Navigatora fikstury autouse w `tests/conftest.py` robią już to, co `Sandbox` (pusta
baza `:memory:`, domyślne ustawienia, katalogi XDG w `tmp_path`, brak subskrybentów haków), więc test tylko buduje
aplikację:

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

## Akcje

Każda akcja to jedno z poniższych:

| Akcja | Co robi `run_app` |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | wysyła je, a potem czeka, aż zostanie obsłużone i narysowane |
| wywoływalny obiekt przyjmujący aplikację | wywołuje go w pętli, a potem czeka w ten sam sposób |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | czeka, aż `predicate(app)` będzie spełnione; po upływie limitu czasu test kończy się niepowodzeniem |

Klawisze nazywa się tak jak w tablicach klawiszy: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Wpisany znak potrzebuje swojego tekstu: `KeyEvent("n", "n")`.

Zdarzenia wysłane z jednego wywoływalnego obiektu trafiają do jednej partii; tak testuje się zasadę „jedna klatka na
partię”. Wyjątek w akcji powoduje niepowodzenie testu z tym właśnie wyjątkiem. `run_app` zwraca to, co otrzymało
`app.exit(result)`.

## Czekanie na pracę w wątku

`run_app` czeka na wysłane zdarzenia, nie na pracę, którą zdarzenie tylko rozpoczęło: odczyt pliku, kopiowanie, okno
dialogowe uruchomione przez procedurę obsługi. Na wynik należy czekać przez `Until`, nigdy przez zgadniętą liczbę
pustych kroków.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): każde zadanie uruchomione przez `spawn` się zakończyło. Nie
  nadaje się do okna dialogowego pozostawionego otwartym, które samo nigdy się nie kończy.
- [`LISTED`](../../reference/navigator/testing.md#listed): lista każdego panelu dotarła. Używa się go po przeniesieniu
  panelu, zmianie jego sortowania lub wypełnieniu go wynikami wyszukiwania.
- `app.modal` to okno dialogowe na wierzchu albo None.

## Samodzielne sterowanie pętlą

Do dłuższej rozmowy z aplikacją należy uruchomić `run_async()` we własnej korutynie i czekać za pomocą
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

`handled(app)` czeka, aż każde wysłane zdarzenie zostanie obsłużone i narysowane: na to należy czekać, gdy klawisz ma
nie zmienić niczego widocznego.

## Testowanie widżetu lub modelu bezpośrednio

Bez działającej pętli nic nie opróżnia kolejki efektów reaktywnych. Test, który zmienia model widżetu bezpośrednio,
wywołuje [`settle()`](../../reference/navigator/testing.md#settle) między działaniem a sprawdzeniem, tak jak robiłaby to
pętla między partiami:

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

Efekty widżetu startują w `mounted()`, więc musi on najpierw znaleźć się w żywym drzewie: należy uczynić go korzeniem
`Application` na udawanym terminalu.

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

Testy przechodzące przez `run_app` nigdy nie potrzebują `settle()`. Aby bezpośrednio wywołać jedną asynchroniczną
procedurę obsługi, `awaited(coro)` wykonuje ją do końca.

## Klatki czy rysowania

`FakeTerminal.frames` dostaje jeden wpis na każde opróżnienie bufora, które coś zapisało; `FakeTerminal.painted` to
wszystkie połączone. Własny licznik rysowań widżetu to liczba przebiegów rysowania. Przebieg, który nie zmienia żadnej
komórki, niczego nie zapisuje, więc te dwie liczby się różnią: należy sprawdzać tę, o którą chodzi.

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

`FakeTerminal` zapisuje też, o co aplikacja prosi terminal: `bells`, `clipboard`, `notifications`, `title`.

## Baza danych w testach

Każdy test dostaje pustą bazę `:memory:` (fikstura `_fresh_database`; `Sandbox` robi to samo). Modeli używa się jak
w aplikacji, przez ich klasę:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nic, co zapisze test, nie trafia do `~/.local/state/navigator/navigator.db`; plik otwiera tylko `main()`.

## Wykrywanie wyścigów

Dwie zmienne środowiskowe czynią czasy wątków nieprzyjaznymi, dzięki czemu test liczący na szczęście zawodzi za
każdym razem, a nie raz na sto uruchomień:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` opóźnia wszystko, co trafia do puli wątków (`asyncio.to_thread`, `Background`),
  i każdy wątek navkit, navml lub Navigatora. Należy go użyć po napisaniu testu, który cokolwiek otwiera, czyta,
  zapisuje lub listuje.
- `NAVIGATOR_SLOW_SCANS=1` dokłada skanowanie katalogów przez panele. Test, który zawodzi tylko z nim, potrzebuje
  `LISTED`.

## Na prawdziwym terminalu

To, czego udawany terminal nie pokaże (tryb surowy, faktycznie wysyłane sekwencje sterujące, `SIGWINCH`), testuje się,
uruchamiając `python -m navigator` na pty. Robi to `tests/test_pty_end_to_end.py`, który jest pomijany, dopóki się
o niego nie poprosi:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Schemat: fork na pty, ustawienie jego rozmiaru, zapisanie bajtów klawiszy, odczytanie tego, co wraca, i przekazanie
tego do `pyte`.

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

Proces potomny powinien dostać własne `--database` i `--config` oraz środowisko, w którym `HOME` i `XDG_*` wskazują
do katalogu tymczasowego, aby nie dotknął niczego Twojego.
