<!-- source: f02053352a6d -->
# Probas

As probas de Navigator executan a aplicación real sen pantalla (headless): un terminal falso rexistra o que se
pintaría, e os eventos publícanse no bucle en vez de teclearse. Todo o que se describe aquí está en
[`navigator.testing`](../../reference/navigator/testing.md), que `tests/conftest.py` reexporta e os complementos
importan directamente.

## Executar as probas

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` sae con 0 sexa cal sexa o resultado: lea a liña do resumo.

## Un Navigator sen pantalla

Constrúa `Navigator` cun [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) e páseo a
[`run_app()`](../../reference/navigator/testing.md#run_app) cunha lista de accións. `run_app` inicia o bucle, aplica
as accións en orde, despois pecha a aplicación e volve.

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

Dentro da batería de probas do propio Navigator, as fixtures autouse de `tests/conftest.py` xa fan o que fai
`Sandbox` (unha base de datos `:memory:` baleira, a configuración predeterminada, os directorios XDG dentro de
`tmp_path`, ningún subscritor de hooks), así que unha proba alí só constrúe a aplicación:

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

## Accións

Cada acción é unha destas:

| Acción | Que fai `run_app` |
|---|---|
| un `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | publícao e despois espera ata que se manexa e se pinta |
| un invocable que recibe a aplicación | chámao no bucle e despois espera do mesmo xeito |
| un [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | espera ata que se cumpra `predicate(app)`; fai fallar a proba despois do tempo límite |

As teclas nómeanse como nas táboas de teclas: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Un carácter tecleado necesita o seu texto: `KeyEvent("n", "n")`.

Os eventos publicados desde un mesmo invocable chegan nun só lote, e así é como se proba «un fotograma por lote».
Unha excepción nunha acción fai fallar a proba con esa excepción. `run_app` devolve o que se lle deu a
`app.exit(result)`.

## Esperar polo traballo nun fío

`run_app` espera polos eventos publicados, non polo traballo que un evento só iniciou: unha lectura de ficheiro, unha
copia, unha caixa de diálogo que lanzou un manexador. Espere polo resultado con `Until`, nunca cun número de pasos
baleiros adiviñado.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): rematou toda tarefa que iniciou `spawn`. Non serve para unha
  caixa de diálogo que queda aberta, que nunca remata por si soa.
- [`LISTED`](../../reference/navigator/testing.md#listed): chegou a listaxe de cada panel. Úseo despois de mover un
  panel, reordenalo ou enchelo cunha busca.
- `app.modal` é a caixa de diálogo de arriba, ou None.

## Conducir o bucle vostede mesmo

Para unha conversa máis longa coa aplicación, execute `run_async()` nunha corrutina propia e espere con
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

`handled(app)` espera ata que todo evento publicado se manexa e se pinta: é o que hai que esperar cando unha tecla non
debe cambiar nada visible.

## Probar un widget ou un modelo directamente

Sen un bucle en marcha, nada baleira a cola de efectos reactivos. Unha proba que cambia directamente o modelo dun
widget chama a [`settle()`](../../reference/navigator/testing.md#settle) entre actuar e comprobar, como faría o bucle
entre lotes:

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

Os efectos dun widget comezan en `mounted()`, así que primeiro ten que estar nunha árbore viva: fágao a raíz dunha
`Application` sobre un terminal falso.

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

As probas que pasan por `run_app` nunca necesitan `settle()`. Para chamar directamente a un manexador async,
`awaited(coro)` execútao ata o final.

## Fotogramas ou renderizados

`FakeTerminal.frames` recibe unha entrada por cada envío que escribiu algo; `FakeTerminal.painted` é todos eles
unidos. O contador de renderizados propio dun widget é o número de pasadas de pintado. Unha pasada que non cambia
ningunha cela non escribe nada, así que os dous difiren: comprobe o que realmente quere dicir.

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

`FakeTerminal` tamén rexistra o que unha aplicación lle pide a un terminal: `bells`, `clipboard`, `notifications`,
`title`.

## A base de datos nas probas

Cada proba recibe unha base de datos `:memory:` baleira (a fixture `_fresh_database`; `Sandbox` fai o mesmo). Os
modelos úsanse como na aplicación, a través da súa clase:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nada do que escribe unha proba chega a `~/.local/state/navigator/navigator.db`; só `main()` abre un ficheiro.

## Facer saír as condicións de carreira

Dúas variables de ambiente fan hostil o tempo dos fíos, para que unha proba que depende da sorte falle sempre en vez
dunha vez de cada cen execucións:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` atrasa todo o que se envía a un pool de fíos (`asyncio.to_thread`, `Background`)
  e cada fío de navkit, navml ou Navigator. Úseo despois de escribir unha proba que abre, le, garda ou lista algo.
- `NAVIGATOR_SLOW_SCANS=1` engade as lecturas de directorio dos paneis. Unha proba que só falla con ela necesita un
  `LISTED`.

## Nun terminal real

O que un terminal falso non pode mostrar (o modo raw, os códigos de escape que realmente se envían, `SIGWINCH`)
próbase executando `python -m navigator` nun pty. `tests/test_pty_end_to_end.py` faino e omítese salvo que se pida:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

O patrón: facer fork nun pty, establecer o seu tamaño, escribir os bytes das teclas, ler o que volve e pasárllelo a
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

Dea ao proceso fillo a súa propia `--database` e `--config`, e un ambiente cuxos `HOME` e `XDG_*` apunten a un
directorio temporal, para que non toque nada seu.
