<!-- source: f02053352a6d -->
# Pruebas

Las pruebas de Navigator ejecutan la aplicación real sin pantalla (headless): un terminal falso registra lo que se
pintaría, y los eventos se publican en el bucle en vez de teclearse. Todo lo de esta página está en
[`navigator.testing`](../../reference/navigator/testing.md), que `tests/conftest.py` reexporta y que los complementos
importan directamente.

## Ejecutar las pruebas

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` sale con 0 sea cual sea el resultado: lea la línea de resumen.

## Un Navigator sin pantalla

Construya `Navigator` con un [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) y páselo a
[`run_app()`](../../reference/navigator/testing.md#run_app) con una lista de acciones. `run_app` arranca el bucle,
aplica las acciones en orden, después cierra la aplicación y vuelve.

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

Dentro de la batería de pruebas de Navigator, las fixtures autouse de `tests/conftest.py` ya hacen lo que hace
`Sandbox` (una base de datos `:memory:` vacía, ajustes predeterminados, directorios XDG bajo `tmp_path`, ningún
suscriptor de hooks), así que una prueba allí solo construye la aplicación:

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

## Acciones

Cada acción es una de estas:

| Acción | Qué hace `run_app` |
|---|---|
| un `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | lo publica y espera hasta que se haya manejado y pintado |
| un invocable que recibe la aplicación | lo llama en el bucle y espera de la misma manera |
| un [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | espera hasta que `predicate(app)` se cumpla; la prueba falla tras el tiempo límite |

Las teclas se nombran como en las tablas de teclas: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Un carácter tecleado necesita su texto: `KeyEvent("n", "n")`.

Los eventos publicados desde un mismo invocable caen en un solo lote, y así se prueba lo de «un fotograma por lote».
Una excepción en una acción hace fallar la prueba con esa excepción. `run_app` devuelve lo que se pasó a
`app.exit(result)`.

## Esperar un trabajo en un hilo

`run_app` espera a los eventos publicados, no al trabajo que un evento solo ha iniciado: la lectura de un archivo, una
copia, un cuadro de diálogo que un manejador ha lanzado. Espere al resultado con `Until`, nunca con un número supuesto
de pasos vacíos.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): han terminado todas las tareas que inició `spawn`. No sirve
  para un cuadro de diálogo que se deja abierto, que nunca termina por sí solo.
- [`LISTED`](../../reference/navigator/testing.md#listed): ha llegado el listado de cada panel. Úselo después de mover
  un panel, reordenarlo o llenarlo con una búsqueda.
- `app.modal` es el cuadro de diálogo de encima, o None.

## Manejar el bucle uno mismo

Para una conversación más larga con la aplicación, ejecute `run_async()` en su propia corrutina y espere con
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) y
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

`handled(app)` espera hasta que todos los eventos publicados se hayan manejado y pintado: lo que hay que esperar
cuando una tecla no debe cambiar nada visible.

## Probar un widget o un modelo directamente

Sin un bucle en marcha, nada vacía la cola de efectos reactivos. Una prueba que cambia directamente el modelo de un
widget llama a [`settle()`](../../reference/navigator/testing.md#settle) entre actuar y comprobar, como haría el bucle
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

Los efectos de un widget empiezan en `mounted()`, así que primero tiene que estar en un árbol vivo: hágalo raíz de una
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

Las pruebas que pasan por `run_app` nunca necesitan `settle()`. Para llamar directamente a un manejador asíncrono,
`awaited(coro)` lo ejecuta hasta el final.

## Fotogramas o renderizados

`FakeTerminal.frames` recibe una entrada por cada volcado que escribió algo; `FakeTerminal.painted` es todos ellos
unidos. El recuento de renderizados propio de un widget es el número de pasadas de pintado. Una pasada que no cambia
ninguna celda no escribe nada, así que los dos difieren: compruebe el que de verdad quiere decir.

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

`FakeTerminal` también registra lo que una aplicación pide a un terminal: `bells`, `clipboard`, `notifications`,
`title`.

## La base de datos en las pruebas

Cada prueba recibe una base de datos `:memory:` vacía (la fixture `_fresh_database`; `Sandbox` hace lo mismo). Los
modelos se usan como en la aplicación, a través de su clase:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nada de lo que escribe una prueba llega a `~/.local/state/navigator/navigator.db`; solo `main()` abre un archivo.

## Sacar a la luz las condiciones de carrera

Dos variables de entorno vuelven hostil la temporización de los hilos, de modo que una prueba que cuenta con la suerte
falle siempre en vez de una vez de cada cien:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` retrasa todo lo que se envía a un pool de hilos (`asyncio.to_thread`,
  `Background`) y cada hilo de navkit, navml o Navigator. Ejecútelo después de escribir una prueba que abra, lea,
  guarde o liste cualquier cosa.
- `NAVIGATOR_SLOW_SCANS=1` añade las lecturas de directorio de los paneles. Una prueba que falla solo con ella
  necesita un `LISTED`.

## En un terminal real

Lo que un terminal falso no puede mostrar (el modo raw, los códigos de escape que realmente se envían, `SIGWINCH`) se
prueba ejecutando `python -m navigator` en un pty. `tests/test_pty_end_to_end.py` lo hace y se omite salvo que se
pida:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

El patrón: hacer fork en un pty, fijar su tamaño, escribir los bytes de las teclas, leer lo que vuelve y pasárselo a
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

Dé al proceso hijo su propio `--database` y `--config`, y un entorno cuyos `HOME` y `XDG_*` apunten a un directorio
temporal, para que no toque nada suyo.
