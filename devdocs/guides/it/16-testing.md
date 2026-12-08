<!-- source: f02053352a6d -->
# Test

I test di Navigator eseguono la vera applicazione senza schermo (headless): un terminale finto registra ciò che
verrebbe disegnato, e gli eventi vengono inviati al ciclo degli eventi anziché digitati. Tutto ciò che segue sta in
[`navigator.testing`](../../reference/navigator/testing.md), che `tests/conftest.py` riesporta e che i plugin
importano direttamente.

## Eseguire i test

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` esce con 0 qualunque sia il risultato: leggi la riga di riepilogo.

## Un Navigator senza schermo

Costruisci `Navigator` con un [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) e passalo a
[`run_app()`](../../reference/navigator/testing.md#run_app) con un elenco di azioni. `run_app` avvia il ciclo degli
eventi, applica le azioni in ordine, poi chiude l'applicazione e ritorna.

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

Nella suite di Navigator stessa le fixture autouse di `tests/conftest.py` fanno già ciò che fa `Sandbox` (un database
`:memory:` vuoto, le impostazioni predefinite, le directory XDG sotto `tmp_path`, nessun iscritto agli hook), quindi
un test lì costruisce solo l'applicazione:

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

## Azioni

Ogni azione è una di queste:

| Azione | Che cosa fa `run_app` |
|---|---|
| un `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | lo invia, poi aspetta che sia gestito e disegnato |
| un callable che riceve l'applicazione | lo chiama sul ciclo degli eventi, poi aspetta allo stesso modo |
| un [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | aspetta finché `predicate(app)` è vero; fa fallire il test dopo il timeout |

I tasti hanno i nomi delle tabelle dei tasti: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Un carattere digitato richiede il suo testo: `KeyEvent("n", "n")`.

Gli eventi inviati da un solo callable finiscono in un solo lotto, ed è così che si testa "un frame per lotto".
Un'eccezione in un'azione fa fallire il test con quell'eccezione. `run_app` restituisce ciò che è stato passato ad
`app.exit(result)`.

## Aspettare il lavoro su un thread

`run_app` aspetta gli eventi inviati, non il lavoro che un evento ha solo avviato: la lettura di un file, una copia,
una finestra di dialogo avviata da un gestore. Aspetta il risultato con `Until`, mai con un numero di passi vuoti
tirato a indovinare.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): ogni task avviato da `spawn` è terminato. Non per una
  finestra di dialogo lasciata aperta, che non termina mai da sola.
- [`LISTED`](../../reference/navigator/testing.md#listed): l'elenco di ogni pannello è arrivato. Usalo dopo aver
  spostato un pannello, averlo riordinato o averlo riempito con una ricerca.
- `app.modal` è la finestra di dialogo in primo piano, oppure None.

## Guidare il ciclo degli eventi da solo

Per una conversazione più lunga con l'applicazione, esegui `run_async()` in una tua coroutine e aspetta con
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) e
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

`handled(app)` aspetta finché ogni evento inviato è gestito e disegnato: è ciò che va aspettato quando un tasto non
deve cambiare nulla di visibile.

## Testare direttamente un widget o un modello

Senza un ciclo degli eventi in esecuzione, nulla svuota la coda degli effetti reattivi. Un test che modifica
direttamente il modello di un widget chiama [`settle()`](../../reference/navigator/testing.md#settle) tra l'azione e
la verifica, come farebbe il ciclo tra un lotto e l'altro:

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

Gli effetti di un widget partono in `mounted()`, quindi deve prima trovarsi in un albero attivo: rendilo la radice di
una `Application` su un terminale finto.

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

I test che passano da `run_app` non hanno mai bisogno di `settle()`. Per chiamare direttamente un gestore async,
`awaited(coro)` lo esegue fino al completamento.

## Frame o render

`FakeTerminal.frames` riceve una voce per ogni flush che ha scritto qualcosa; `FakeTerminal.painted` è l'unione di
tutte. Il conteggio dei render di un widget è il numero di passate di disegno. Una passata che non cambia nessuna
cella non scrive nulla, quindi i due numeri differiscono: verifica quello che intendi.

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

`FakeTerminal` registra anche ciò che un'applicazione chiede a un terminale: `bells`, `clipboard`, `notifications`,
`title`.

## Il database nei test

Ogni test riceve un database `:memory:` vuoto (la fixture `_fresh_database`; `Sandbox` fa lo stesso). I modelli si
usano come nell'applicazione, tramite la loro classe:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nulla di ciò che un test scrive arriva a `~/.local/state/navigator/navigator.db`; solo `main()` apre un file.

## Stanare le race condition

Due variabili d'ambiente rendono ostili i tempi dei thread, così un test che conta sulla fortuna fallisce ogni volta
anziché una volta su cento:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` ritarda tutto ciò che viene inviato a un pool di thread (`asyncio.to_thread`,
  `Background`) e ogni thread di navkit, di navml o di Navigator. Eseguilo dopo aver scritto un test che apre, legge,
  salva o elenca qualcosa.
- `NAVIGATOR_SLOW_SCANS=1` aggiunge le scansioni delle directory dei pannelli. Un test che fallisce solo con questa
  variabile ha bisogno di un `LISTED`.

## Su un terminale reale

Ciò che un terminale finto non può mostrare (la modalità raw, i codici di escape effettivamente inviati, `SIGWINCH`)
si testa eseguendo `python -m navigator` su un pty. `tests/test_pty_end_to_end.py` lo fa ed è saltato a meno che non
venga richiesto:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Lo schema: fork su un pty, impostane la dimensione, scrivi i byte dei tasti, leggi ciò che torna indietro e passalo a
`pyte`.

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

Dai al processo figlio un `--database` e un `--config` propri, e un ambiente in cui `HOME` e `XDG_*` puntino a una
directory temporanea, così non tocca nulla di tuo.
