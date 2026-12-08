<!-- source: c908dedc028d -->
# Navigator por dentro

O xestor de ficheiros é unha aplicación navkit cuxo widget raíz é un compoñente navml. Esta páxina indica onde está
cada cousa e percorre os cambios que se fan con máis frecuencia: unha orde, un axuste, unha operación con ficheiros.

## Onde está cada cousa

| Ruta | Que |
|---|---|
| `navigator/__main__.py` | `main()`, a liña de ordes e [`Navigator`](../../reference/navigator/__main__.md#navigator), a aplicación |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), o widget raíz: consola, escritorio, barra de menú, liña de ordes, barra de teclas |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), a xanela de dous paneis, dividida en mixins (clases de mestura) por funcionalidade |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), unha lista de ficheiros |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | as ordes, agrupadas cos widgets que as manexan |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), todas as seccións de `navigator.ini` |
| `navigator/lib/` | os modelos: unidades, operacións con ficheiros, visor, editor, configuración |
| `navigator/models/` | as táboas da base de datos, un documento de modelo cada unha |

**Non importe nunca un widget desde `navigator.__main__`.** Ese módulo xa está cargado como `__main__`, e importalo
polo seu nome crea unha segunda copia de cada clase. Importe cada widget desde o seu propio módulo:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Inicio

`main()` fai todo o que toca o disco, nesta orde, e despois constrúe a aplicación e execútaa:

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

`Navigator.__init__` non toca o disco, e por iso unha proba pode construír un directamente. Crea o `Shell`, que crea
a barra de menú, o escritorio e o primeiro `Manager`. Despois,
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) restaura un escritorio gardado,
inicia os temporizadores e, por último, inicia os complementos, sen esperar por eles.

Desde a aplicación, os obxectos principais están a un atributo de distancia:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneis

Un panel mostra un directorio. O seu lugar é
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), un `Location`, que
funciona con calquera unidade; `Panel.path` é o mesmo como `Path` local e lanza unha excepción en calquera outra
unidade.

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

A listaxe lese nun fío. O código que move un panel e despois le `items` ten que esperar pola lectura (nas probas,
[`LISTED`](16-testing.md#esperar-polo-traballo-nun-fío)).

## Ordes

Unha orde é unha clase pequena, unha subclase de `Event`, co nome da orde `cm*` do DN cando a había. Non leva código;
o manexador é un método `on_*` co seu nome en snake case, no widget que a responde.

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

Unha tecla, unha entrada do menú, a barra de teclas e a paleta de ordes emiten todas a orde desde o widget que ten o
foco; execútaa o widget máis próximo que teña un manexador. Unha orde que ninguén manexa aparece en gris. Consulte
[Eventos, ordes e teclas](05-events-commands-keys.md) para o mecanismo.

## Engadir unha orde, de principio a fin

O exemplo engade ao xestor de ficheiros *Panel > Tamaño da selección* en Alt+Z.

**1. A orde**, en `navigator/widgets/manager/commands.py` (e no seu `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. O manexador.** Un método dun mixin inicia o traballo e volve de inmediato; un manexador nunca espera por unha
caixa de diálogo.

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

Unha soa liña pode ir na sección `commands:` do marcado, como a maioría das de `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Cando se pode executar.** `refusal()` devolve por que non, ou `""`; unha entrada do menú mostra o motivo como
consello (tooltip).

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. A tecla e a entrada do menú**, en `manager.nml`: unha liña en `keys:` e unha entrada no menú Panel.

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

A entrada mostra a tecla que vincula a táboa; `key='Alt-Z'` só é para unha orde que ningunha táboa vincula. Unha orde
para toda a aplicación vai en `Navigator.keys` e en `main_menu.nml`.

**5. Rexenerar e comprobar:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

A liña da orde en `keybindings.ini` é o nome da súa clase en snake case, así que renomear a clase renomea o atallo de
teclado do usuario.

## Configuración

Cada axuste é un campo dunha [`Section`](../../reference/navigator/settings.md#section) do `SETTINGS` compartido. Un
valor é reactivo: o código que o le nun efecto ou nunha vinculación segue os cambios.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

No marcado, vincúlese a el: `visible: SETTINGS.editor.show_options`.

**Engadir un** significa un [`Setting`](../../reference/navigator/settings.md#setting) na sección, co código que o
le. O tipo do valor predeterminado decide como se analiza o texto do ficheiro; `doc` é o comentario no ficheiro e o
consello (tooltip) na páxina de configuración.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Unha caixa de verificación necesita entón o seu nome ao final da tupla do grupo da páxina (`BEHAVIOR`, `DISPLAY`) e
un título ao final dos `items` dese `CheckBoxes` no `.nml` da páxina de configuración. Unha sección nova engádese
tamén a `SECTIONS` e anótase en `Settings`.

Cambiar e gardar, como fai o botón *OK* dunha caixa de diálogo de configuración:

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

`save(section=...)` volve ler o ficheiro e substitúe só esa sección, así que as edicións feitas a man noutras partes
consérvanse. Desde unha xanela que garda a miúdo, use `navigator.settings.save_or_say(section, app)`, que informa dun
fallo unha soa vez.

## Unidades e `Location`

Os ficheiros poden estar no disco, nun servidor, nun arquivo ou na memoria. Un
[`Location`](../../reference/navigator/lib/drives/location.md#location) di onde; a
[unidade](../../reference/navigator/lib/drives/base.md#drive) que `drive_of()` atopa para el le e escribe alí. O
código pensado para funcionar en calquera unidade recibe un `Location` e nunca chama a `open()` nin a `os.*` sobre el.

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

Unha unidade declara o que pode facer; pregúntelle antes de ofrecer unha orde:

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

## Facer unha operación con ficheiros

Dúas regras valen para todo o que cambia ficheiros:

- **Fóra do bucle.** O traballo execútase nun fío mediante
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), que só mostra unha
  caixa de progreso se tarda. O fío e o bucle comparten un
  [`Job`](../../reference/navigator/lib/system/job.md#job): campos simples e unha marca de parada, nunca un widget nin
  estado reactivo.
- **A través dos hooks `file.*`.** Pregunte en `before` (un complemento pode negarse) e avise en `after`, ou un
  complemento de protección quedará sen efecto. Os hooks decláranse en `navigator/lib/plugins/hooks.py`.

Un método de `Manager` lanzado por un manexador, que trunca os ficheiros seleccionados:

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

Unha operación cun hook propio (copiar, eliminar, crear directorio, renomear...) usa directamente
`HOOKS.before(name, **payload)` e `HOOKS.fire(name, **payload)`, como fai F7:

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

Un traballador que ten que preguntar desde o seu fío usa `navigator.lib.plugins.hooks.asker(job, origin)`, que lle
fai a pregunta ao bucle a través do traballo. Os traballos longos de copia e eliminación son os exemplos máis
completos: `navigator/lib/file_ops/filecopy.py` e `fileerase.py`.

## Modelos e a base de datos

As táboas de Navigator son documentos de modelo en `navigator/models/`, un directorio cada un, construídos coma
calquera compoñente:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Úsense a través da clase; a base de datos ábrese en `main()`, e cada proba recibe unha `:memory:` baleira.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

As consultas son rápidas pero seguen sendo acceso ao disco: desde un manexador, que sexan poucas, e o traballo en
masa nun fío. [A base de datos](12-database.md) trata os modelos, as consultas e a migración.
