<!-- source: f02053352a6d -->
# Testen

Die Tests von Navigator führen die echte Anwendung headless aus: Ein Fake-Terminal zeichnet auf, was gezeichnet würde,
und Ereignisse werden an die Schleife gesendet, statt getippt zu werden. Alles hier steht in
[`navigator.testing`](../../reference/navigator/testing.md), das `tests/conftest.py` re-exportiert und Plugins direkt
importieren.

## Die Tests ausführen

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` endet mit 0, was auch immer das Ergebnis ist: Lesen Sie die Zusammenfassungszeile.

## Ein Navigator ohne Bildschirm

Bauen Sie `Navigator` mit einem [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) und übergeben Sie
ihn mit einer Liste von Aktionen an [`run_app()`](../../reference/navigator/testing.md#run_app). `run_app` startet die
Schleife, wendet die Aktionen der Reihe nach an, beendet dann die Anwendung und kehrt zurück.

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

In der eigenen Testsuite von Navigator erledigen die Autouse-Fixtures in `tests/conftest.py` bereits, was `Sandbox`
tut (eine leere `:memory:`-Datenbank, Standardeinstellungen, XDG-Verzeichnisse unter `tmp_path`, keine
Hook-Abonnenten); ein Test dort baut also nur die Anwendung:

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

## Aktionen

Jede Aktion ist eines von:

| Aktion | Was `run_app` tut |
|---|---|
| ein `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | sendet es und wartet dann, bis es behandelt und gezeichnet ist |
| ein Callable, das die Anwendung entgegennimmt | ruft es auf der Schleife auf und wartet dann ebenso |
| ein [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | wartet, bis `predicate(app)` zutrifft; lässt den Test nach dem Timeout fehlschlagen |

Tasten werden wie in Tastentabellen benannt: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Ein getipptes Zeichen braucht seinen Text: `KeyEvent("n", "n")`.

Ereignisse, die aus einem einzigen Callable gesendet werden, landen in einem Stapel; so wird „ein Frame pro Stapel“
getestet. Eine Ausnahme in einer Aktion lässt den Test mit dieser Ausnahme fehlschlagen. `run_app` gibt zurück, was
`app.exit(result)` erhalten hat.

## Auf Arbeit in einem Thread warten

`run_app` wartet auf gesendete Ereignisse, nicht auf Arbeit, die ein Ereignis nur angestoßen hat: das Lesen einer
Datei, eine Kopie, einen Dialog, den ein Handler gestartet hat. Warten Sie mit `Until` auf das Ergebnis, nie mit einer
geschätzten Anzahl leerer Schritte.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): Jeder Task, den `spawn` gestartet hat, ist beendet. Nicht für
  einen offen gelassenen Dialog, der nie von selbst endet.
- [`LISTED`](../../reference/navigator/testing.md#listed): Die Liste jedes Panels ist angekommen. Verwenden Sie es,
  nachdem ein Panel bewegt, neu sortiert oder mit einer Suche gefüllt wurde.
- `app.modal` ist der oberste Dialog oder None.

## Die Schleife selbst steuern

Für ein längeres Zwiegespräch mit der Anwendung führen Sie `run_async()` in Ihrer eigenen Koroutine aus und warten
mit [`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) und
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

`handled(app)` wartet, bis jedes gesendete Ereignis behandelt und gezeichnet ist: das, worauf zu warten ist, wenn eine
Taste nichts Sichtbares ändern soll.

## Ein Widget oder ein Modell direkt testen

Ohne laufende Schleife leert nichts die Warteschlange der reaktiven Effekte. Ein Test, der das Modell eines Widgets
direkt ändert, ruft zwischen Handeln und Prüfen [`settle()`](../../reference/navigator/testing.md#settle) auf, wie es
die Schleife zwischen den Stapeln täte:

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

Die Effekte eines Widgets starten in `mounted()`, es muss also zuerst in einem lebendigen Baum sein: Machen Sie es zur
Wurzel einer `Application` auf einem Fake-Terminal.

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

Tests, die über `run_app` laufen, brauchen `settle()` nie. Um einen einzelnen asynchronen Handler direkt aufzurufen,
führt `awaited(coro)` ihn bis zum Ende aus.

## Frames oder Renderdurchläufe

`FakeTerminal.frames` erhält einen Eintrag je Flush, der etwas geschrieben hat; `FakeTerminal.painted` ist alles davon
aneinandergehängt. Der eigene Render-Zähler eines Widgets ist die Zahl der Zeichendurchläufe. Ein Durchlauf, der keine
Zelle ändert, schreibt nichts, daher unterscheiden sich die beiden: Prüfen Sie den, den Sie meinen.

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

`FakeTerminal` zeichnet außerdem auf, was eine Anwendung von einem Terminal verlangt: `bells`, `clipboard`,
`notifications`, `title`.

## Die Datenbank in Tests

Jeder Test bekommt eine leere `:memory:`-Datenbank (die Fixture `_fresh_database`; `Sandbox` tut dasselbe). Modelle
werden wie in der Anwendung verwendet, über ihre Klasse:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nichts, was ein Test schreibt, erreicht `~/.local/state/navigator/navigator.db`; nur `main()` öffnet eine Datei.

## Race Conditions aufdecken

Zwei Umgebungsvariablen machen das Thread-Timing feindselig, sodass ein Test, der auf Glück baut, jedes Mal
fehlschlägt statt einmal in hundert Läufen:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` verzögert alles, was an einen Thread-Pool geht (`asyncio.to_thread`,
  `Background`), und jeden Thread von navkit, navml oder Navigator. Führen Sie es aus, nachdem Sie einen Test
  geschrieben haben, der etwas öffnet, liest, speichert oder auflistet.
- `NAVIGATOR_SLOW_SCANS=1` nimmt die Verzeichnisscans der Panels hinzu. Ein Test, der nur damit fehlschlägt, braucht
  ein `LISTED`.

## Auf einem echten Terminal

Was ein Fake-Terminal nicht zeigen kann (Raw-Modus, die tatsächlich gesendeten Escape-Sequenzen, `SIGWINCH`), wird
getestet, indem `python -m navigator` auf einem Pty ausgeführt wird. `tests/test_pty_end_to_end.py` tut das und wird
übersprungen, wenn man es nicht ausdrücklich verlangt:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Das Muster: auf einem Pty forken, seine Größe setzen, Tastenbytes schreiben, lesen, was zurückkommt, und es an `pyte`
übergeben.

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

Geben Sie dem Kindprozess eine eigene `--database` und `--config` sowie eine Umgebung, deren `HOME` und `XDG_*` in ein
temporäres Verzeichnis zeigen, damit er nichts von Ihnen berührt.
