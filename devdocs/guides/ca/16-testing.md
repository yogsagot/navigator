<!-- source: f02053352a6d -->
# Proves

Les proves de Navigator executen l'aplicació real sense pantalla: un terminal fals enregistra el que es pintaria, i els esdeveniments es publiquen al bucle en lloc de teclejar-se. Tot el que hi ha aquí és a [`navigator.testing`](../../reference/navigator/testing.md), que `tests/conftest.py` reexporta i que els connectors importen directament.

## Executar les proves

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` surt amb 0 sigui quin sigui el resultat: llegiu la línia de resum.

## Un Navigator sense pantalla

Construïu `Navigator` amb un [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) i passeu-lo a [`run_app()`](../../reference/navigator/testing.md#run_app) amb una llista d'accions. `run_app` engega el bucle, aplica les accions en ordre, i després surt de l'aplicació i torna.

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

Dins de la bateria de proves de Navigator mateix, les fixtures autouse de `tests/conftest.py` ja fan el que fa `Sandbox` (una base de dades `:memory:` buida, la configuració per defecte, els directoris XDG sota `tmp_path`, cap subscriptor dels ganxos), de manera que una prova d'allà només construeix l'aplicació:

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

## Accions

Cada acció és una d'aquestes:

| Acció | Què fa `run_app` |
|---|---|
| un `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | el publica i després espera fins que s'ha gestionat i pintat |
| un invocable que pren l'aplicació | el crida al bucle i després espera de la mateixa manera |
| un [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | espera fins que `predicate(app)` es compleix; fa fallar la prova després del temps límit |

Les tecles s'anomenen com a les taules de tecles: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Un caràcter teclejat necessita el seu text: `KeyEvent("n", "n")`.

Els esdeveniments publicats des d'un mateix invocable arriben en un sol lot, que és com es prova «un fotograma per lot». Una excepció en una acció fa fallar la prova amb aquella excepció. `run_app` retorna el que s'ha passat a `app.exit(result)`.

## Esperar la feina d'un fil

`run_app` espera els esdeveniments publicats, no la feina que un esdeveniment només ha engegat: la lectura d'un fitxer, una còpia, un quadre de diàleg que un gestor ha engegat. Espereu el resultat amb `Until`, mai amb un nombre endevinat de passos buits.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): ha acabat cada tasca que ha engegat `spawn`. No serveix per a un quadre de diàleg que es deixa obert, que no acaba mai tot sol.
- [`LISTED`](../../reference/navigator/testing.md#listed): ha arribat el llistat de cada plafó. Feu-lo servir després de moure un plafó, reordenar-lo o omplir-lo amb una cerca.
- `app.modal` és el quadre de diàleg de més amunt, o None.

## Conduir el bucle vós mateix

Per a una conversa més llarga amb l'aplicació, executeu `run_async()` dins la vostra pròpia corutina i espereu amb [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) i [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` espera fins que cada esdeveniment publicat s'ha gestionat i pintat: el que cal esperar quan una tecla no ha de canviar res que es vegi.

## Provar directament un giny o un model

Sense un bucle en marxa, res no buida la cua d'efectes reactius. Una prova que canvia directament el model d'un giny crida [`settle()`](../../reference/navigator/testing.md#settle) entre l'acció i la comprovació, com faria el bucle entre lots:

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

Els efectes d'un giny comencen a `mounted()`, de manera que primer ha de ser en un arbre viu: feu-lo l'arrel d'una `Application` sobre un terminal fals.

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

Les proves que passen per `run_app` no necessiten mai `settle()`. Per cridar directament un gestor asíncron, `awaited(coro)` l'executa fins al final.

## Fotogrames o renderitzacions

`FakeTerminal.frames` rep una entrada per cada buidatge que ha escrit alguna cosa; `FakeTerminal.painted` és el conjunt de totes, unides. El recompte de renderitzacions propi d'un giny és el nombre de passades de pintat. Una passada que no canvia cap cel·la no escriu res, de manera que tots dos difereixen: comproveu el que vulgueu dir.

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

`FakeTerminal` també enregistra el que una aplicació demana a un terminal: `bells`, `clipboard`, `notifications`, `title`.

## La base de dades a les proves

Cada prova rep una base de dades `:memory:` buida (la fixture `_fresh_database`; `Sandbox` fa el mateix). Els models es fan servir com a l'aplicació, a través de la seva classe:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Res del que escriu una prova arriba a `~/.local/state/navigator/navigator.db`; només `main()` obre un fitxer.

## Fer aflorar les curses

Dues variables d'entorn fan hostil la temporització dels fils, de manera que una prova que compta amb la sort falla cada vegada en lloc d'una de cada cent execucions:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` endarrereix tot el que s'envia a un grup de fils (`asyncio.to_thread`, `Background`) i cada fil de navkit, de navml o de Navigator. Executeu-lo després d'escriure una prova que obri, llegeixi, desi o llisti qualsevol cosa.
- `NAVIGATOR_SLOW_SCANS=1` hi afegeix les lectures de directori dels plafons. Una prova que només falla amb aquesta variable necessita un `LISTED`.

## En un terminal real

El que un terminal fals no pot mostrar (el mode raw, els codis d'escapament que realment s'envien, `SIGWINCH`) es prova executant `python -m navigator` en un pty. `tests/test_pty_end_to_end.py` ho fa i s'omet si no es demana:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

El patró: fer un fork en un pty, establir-ne la mida, escriure els bytes de les tecles, llegir el que torna i passar-ho a `pyte`.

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

Doneu al procés fill el seu propi `--database` i `--config`, i un entorn on `HOME` i `XDG_*` apuntin dins d'un directori temporal, de manera que no toqui res vostre.
