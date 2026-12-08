<!-- source: c908dedc028d -->
# Por dentro de Navigator

El gestor de archivos es una aplicación navkit cuyo widget raíz es un componente navml. Esta página indica dónde está
cada cosa y recorre los cambios que se hacen con más frecuencia: un comando, un ajuste, una operación de archivos.

## Dónde está cada cosa

| Ruta | Qué |
|---|---|
| `navigator/__main__.py` | `main()`, los argumentos de línea de comandos y [`Navigator`](../../reference/navigator/__main__.md#navigator), la aplicación |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), el widget raíz: consola, escritorio, barra de menús, línea de comandos, barra de teclas |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), la ventana de dos paneles, dividida en mixins por funcionalidad |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), una lista de archivos |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | los comandos, agrupados con los widgets que los manejan |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), todas las secciones de `navigator.ini` |
| `navigator/lib/` | los modelos: unidades, operaciones de archivos, visor, editor, configuración |
| `navigator/models/` | las tablas de la base de datos, un documento de modelo cada una |

**Nunca importe un widget de `navigator.__main__`.** Ese módulo ya está cargado como `__main__`, e importarlo por su
nombre construye una segunda copia de cada clase. Importe cada widget de su propio módulo:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Arranque

`main()` hace todo lo que toca el disco, en este orden, y después construye la aplicación y la ejecuta:

```python
load_settings(args.config)              # navigator.ini, written with defaults when missing
errorlog.open_log(...)                  # errors.log beside the database
seed_associations()                     # extensions.ini, viewers.ini, menu.ini...
load_keybindings()                      # keybindings.ini over the code's key tables
open_database(args.database)            # navigator.db
language.install(...)                   # the catalogues
plugins = load_plugins(...)             # found and registered, not started yet
app = Navigator(left, right, scheme, terminal=terminal)
app.plugins = plugins
app.run()
```

`Navigator.__init__` no toca el disco, y por eso una prueba puede construir uno directamente. Crea el `Shell`, que
crea la barra de menús, el escritorio y el primer `Manager`. Después,
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) restaura un escritorio guardado,
arranca los temporizadores y arranca los complementos al final, sin esperarlos.

Desde la aplicación, los objetos principales están a un atributo de distancia:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneles

Un panel muestra un directorio. Su lugar es
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), un `Location`, que sirve
para cualquier unidad; `Panel.path` es lo mismo como `Path` local y lanza una excepción en cualquier otra unidad.

```python
panel = app.manager.active_panel
panel.location             # Location: where the listing is
panel.items                # list of DirEntry, ".." first
panel.selected             # the DirEntry under the cursor
panel.marked               # frozenset of tagged names
panel.marked_entries       # the tagged DirEntry objects
app.manager.selection(panel)   # tagged entries, else the one at the cursor

panel.path = some_directory    # go there (a navigation, not a binding)
panel.reload()                 # read the directory again, keeping the cursor
```

El listado se lee en un hilo. El código que mueve un panel y después lee `items` tiene que esperar a la lectura (en
las pruebas, [`LISTED`](16-testing.md#esperar-un-trabajo-en-un-hilo)).

## Comandos

Un comando es una clase pequeña, subclase de `Event`, que lleva el nombre del comando `cm*` de DN cuando lo había. No
contiene código; el manejador es un método `on_*` con su nombre en snake case, en el widget que lo atiende.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):           # handled by on_make_directory
    title = "MkDir"                     # its caption on the key bar


@dataclass(frozen=True, slots=True)
class Delete(Command):                  # fields make variants: Delete(by_key=True)
    title = "Del"
    by_key: bool = False
```

Una tecla, un elemento de menú, la barra de teclas y la paleta de comandos emiten el comando desde el widget con el
foco; lo ejecuta el widget más cercano que tenga un manejador. Un comando que nadie maneja aparece en gris. El
mecanismo se explica en [Eventos, comandos y teclas](05-events-commands-keys.md).

## Añadir un comando, de principio a fin

El ejemplo añade al gestor de archivos *Panel > Tamaño de la selección* en Alt+Z.

**1. El comando**, en `navigator/widgets/manager/commands.py` (y en su `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. El manejador.** Un método de mixin inicia el trabajo y vuelve enseguida; un manejador nunca espera a un cuadro
de diálogo.

```python
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog


class Totals(_Base):                    # a Manager mixin, beside manager.py
    async def on_show_selection_size(self, event: ShowSelectionSize) -> bool:
        self.spawn(self.show_selection_size(self.active_panel))
        return True

    async def show_selection_size(self, panel) -> None:
        entries = self.selection(panel)
        size = sum(entry.size for entry in entries if not entry.is_dir)
        text = tr_n("{n} file, {size} bytes", "{n} files, {size} bytes", len(entries), size=size)
        await Dialog(title=tr("Selection"), prompt=text, buttons="ok").execute(self.application)
```

Una sola línea puede ir en cambio en la sección `commands:` del marcado, como la mayoría de las de `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Cuándo puede ejecutarse.** `refusal()` devuelve el motivo por el que no, o `""`; un elemento de menú muestra el
motivo como su ayuda emergente.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. La tecla y el elemento de menú**, en `manager.nml`: una línea en `keys:` y una entrada en el menú Panel.

```nml
from navigator.widgets.manager.commands import ShowSelectionSize
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

Manager(Window):
    keys:
        alt+z: ShowSelectionSize

    SubMenu: text='~P~anel', after='Utilities'
        id: panel_menu
        MenuItem: text='Selection si~z~e', command=ShowSelectionSize
            tooltip: "How many bytes the tagged files hold"
```

El elemento muestra la tecla que asigna la tabla; `key='Alt-Z'` es solo para un comando que ninguna tabla asigna. Un
comando para toda la aplicación va en cambio en `Navigator.keys` y en `main_menu.nml`.

**5. Regenerar y comprobar:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

La línea del comando en `keybindings.ini` es el nombre de su clase en snake case, así que renombrar la clase renombra
la asignación de teclas del usuario.

## Ajustes

Cada ajuste es un campo de una [`Section`](../../reference/navigator/settings.md#section) del `SETTINGS` compartido.
Un valor es reactivo: el código que lo lee en un efecto o en un enlace sigue sus cambios.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

En el marcado, se enlaza a él: `visible: SETTINGS.editor.show_options`.

**Añadir uno** significa un [`Setting`](../../reference/navigator/settings.md#setting) en la sección, junto con el
código que lo lee. El tipo del valor predeterminado decide cómo se analiza el texto del archivo; `doc` es el
comentario en el archivo y la ayuda emergente en la página de configuración.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Una casilla necesita entonces su nombre al final de la tupla de grupo de la página (`BEHAVIOR`, `DISPLAY`) y un texto
al final de los `items` de ese `CheckBoxes` en el `.nml` de la página de configuración. Una sección nueva se añade
además a `SECTIONS` y se anota en `Settings`.

Cambiar y guardar, como hace el Aceptar de un cuadro de configuración:

<!-- test -->
```python
from pathlib import Path

from navkit.reactive import effect
from navigator.settings import SETTINGS
from navigator.testing import settle


class Watcher:
    """The effect's owner: it lives as long as this object does."""


fm = SETTINGS.file_manager
seen = []
owner = Watcher()
follow = effect(owner, lambda _: seen.append(fm.beep_after_copy))

fm.beep_after_copy = True
settle()                                   # effects run between batches
assert seen == [False, True]

saved = SETTINGS.save(Path("navigator.ini").resolve(), section="file_manager")
assert "beep_after_copy = yes" in saved.read_text()

follow.dispose()
SETTINGS.reset()
```

`save(section=...)` vuelve a leer el archivo y sustituye solo esa sección, de modo que las ediciones a mano en otras
partes se conservan. Desde una ventana que guarda a menudo, use `navigator.settings.save_or_say(section, app)`, que
informa de un fallo una sola vez.

## Unidades y `Location`

Los archivos pueden estar en el disco, en un servidor, en un archivo comprimido o en memoria. Un
[`Location`](../../reference/navigator/lib/drives/location.md#location) dice dónde; la
[unidad](../../reference/navigator/lib/drives/base.md#drive) que `drive_of()` encuentra para él lee y escribe allí. El
código pensado para funcionar en cualquier unidad recibe un `Location` y nunca llama a `open()` ni a `os.*` sobre él.

<!-- test -->
```python
from pathlib import Path

from navigator.lib.drives import Location, RemoteLocation, drive_of, mount, unmount
from navigator.lib.drives.memory import MemoryDrive

drive = mount(MemoryDrive("demo"))         # the in-memory drive the tests use
try:
    readme = drive.make("/docs/readme.txt", "hello")
    assert str(readme) == "mem://demo/docs/readme.txt"
    assert Location.parse(str(readme)) == readme
    assert not readme.is_local

    folder = readme.parent
    assert drive_of(folder).names(folder) == ["readme.txt"]
    with drive_of(readme).open_read(readme) as file:
        assert file.read() == b"hello"

    try:
        readme.local                      # a local Path only on the disk
    except RemoteLocation:
        pass

    here = Location.of(Path("/tmp"))
    assert here.is_local and here.local == Path("/tmp")
finally:
    unmount(drive.site)
```

Una unidad declara lo que puede hacer; pregúntele antes de ofrecer un comando:

```python
from navigator.lib.drives import DriveGone


def why_not_writable(panel) -> str:
    try:
        if not panel.drive.can("write"):
            return tr("The drive is read-only")
    except DriveGone:
        return tr("The connection is closed")
    return ""
```

## Hacer una operación de archivos

Dos reglas valen para todo lo que modifica archivos:

- **Fuera del bucle.** El trabajo se ejecuta en un hilo mediante
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), que muestra un cuadro
  de progreso solo si tarda. El hilo y el bucle comparten un
  [`Job`](../../reference/navigator/lib/system/job.md#job): campos simples y un indicador de parada, nunca un widget
  ni estado reactivo.
- **A través de los hooks `file.*`.** Se pregunta en `before` (un complemento puede negarse) y se avisa en `after`, o
  un complemento de protección queda puenteado. Los hooks se declaran en `navigator/lib/plugins/hooks.py`.

Un método de `Manager` lanzado por un manejador, que trunca los archivos seleccionados:

```python
import os

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins.hooks import ask_writes, told_writes
from navigator.lib.system.job import Job
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def truncate_files(self, panel) -> None:
    paths = [panel.entry_location(entry).local for entry in self.selection(panel)]
    refused = await ask_writes([(path, True) for path in paths], "truncate")
    if refused:
        self.application.root.toast(refused, title=tr("Truncate"))
        return

    job = Job()
    job.position, job.total, job.cancellable = 0, len(paths), True

    def work() -> list:                    # on a thread: no widgets here
        done = []
        for path in paths:
            if job.stopped:
                break
            os.truncate(path, 0)
            done.append(path)
            job.position += 1
        return done

    done = await run_with_progress(self.application, work, job, lambda: progress_box(job, tr("Truncating")))
    told_writes(done, "truncate")
    panel.reload()
```

Una operación con un hook propio (copiar, eliminar, mkdir, renombrar...) usa `HOOKS.before(name, **payload)` y
`HOOKS.fire(name, **payload)` directamente, como hace F7:

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.hooks import HOOKS
from navigator.lib.drives import Location
from navigator.widgets.file_ops.make_directory import make_directory_in

base = Path(".").resolve()
told = []


def no_tmp(call):
    if call["name"].startswith("tmp"):
        call.veto("No tmp directories here")


guard = HOOKS.on("file.mkdir", no_tmp, phase="before")
watch = HOOKS.on("file.mkdir", lambda call: told.append(call["made"]))
try:
    assert asyncio.run(make_directory_in(None, base, "tmp1")) is None    # refused
    made = asyncio.run(make_directory_in(None, base, "docs/2026"))
finally:
    guard.cancel()
    watch.cancel()

assert not (base / "tmp1").exists()
assert made.made == [Location.of(base / "docs"), Location.of(base / "docs" / "2026")]
assert told == [made.made]
```

Un proceso de trabajo que tiene que preguntar desde su hilo usa `navigator.lib.plugins.hooks.asker(job, origin)`,
que plantea la pregunta al bucle a través del job. Los trabajos largos de copia y eliminación son los ejemplos más
completos: `navigator/lib/file_ops/filecopy.py` y `fileerase.py`.

## Modelos y base de datos

Las tablas de Navigator son documentos de modelo bajo `navigator/models/`, un directorio cada uno, construidos como
cualquier componente:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Se usan a través de la clase; la base de datos se abre en `main()`, y cada prueba recibe una `:memory:` vacía.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Las consultas son rápidas pero siguen siendo acceso al disco: desde un manejador, que sean pocas, y el trabajo masivo
se hace en un hilo. [La base de datos](12-database.md) trata los modelos, las consultas y la migración.
