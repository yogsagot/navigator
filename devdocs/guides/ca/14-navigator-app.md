<!-- source: c908dedc028d -->
# Per dins de Navigator

El gestor de fitxers és una aplicació de navkit el giny arrel de la qual és un component de navml. Aquesta pàgina indica on és cada cosa i recorre els canvis que es fan més sovint: una ordre, un paràmetre, una operació de fitxers.

## On és cada cosa

| Camí | Què |
|---|---|
| `navigator/__main__.py` | `main()`, la línia d'ordres i [`Navigator`](../../reference/navigator/__main__.md#navigator), l'aplicació |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), el giny arrel: consola, escriptori, barra de menús, línia d'ordres, barra de tecles |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), la finestra de dos plafons, dividida en mixins per funcionalitat |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), una llista de fitxers |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | les ordres, agrupades amb els ginys que les gestionen |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), cada secció de `navigator.ini` |
| `navigator/lib/` | els models: unitats, operacions de fitxers, visualitzador, editor, configuració |
| `navigator/models/` | les taules de la base de dades, un document de model per a cadascuna |

**No importeu mai un giny de `navigator.__main__`.** Aquest mòdul ja està carregat com a `__main__`, i importar-lo pel seu nom construeix una segona còpia de cada classe. Importeu cada giny del seu propi mòdul:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Inici

`main()` fa tot el que toca el disc, en aquest ordre, i després construeix l'aplicació i l'executa:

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

`Navigator.__init__` no toca el disc, i per això una prova en pot construir un directament. Crea el `Shell`, que crea la barra de menús, l'escriptori i el primer `Manager`. Després [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) restaura un escriptori desat, engega els temporitzadors i, en últim lloc, engega els connectors, sense esperar-los.

Des de l'aplicació, els objectes principals són a un atribut de distància:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Plafons

Un plafó mostra un directori. El seu lloc és [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), una `Location`, que funciona per a qualsevol unitat; `Panel.path` és el mateix com a `Path` local i llança una excepció en qualsevol altra unitat.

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

El llistat es llegeix en un fil. El codi que mou un plafó i després llegeix `items` ha d'esperar la lectura (a les proves, [`LISTED`](16-testing.md#esperar-la-feina-dun-fil)).

## Ordres

Una ordre és una classe petita, una subclasse d'`Event`, amb el nom de l'ordre `cm*` del DN quan n'hi havia una. No porta codi; el gestor és un mètode `on_*` amb el seu nom en snake case, al giny que hi respon.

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

Una tecla, una entrada del menú, la barra de tecles i la paleta d'ordres emeten l'ordre des del giny que té el focus; l'executa el giny més proper que té un gestor. Una ordre que ningú no gestiona es mostra en gris. Vegeu [Esdeveniments, ordres i tecles](05-events-commands-keys.md) per al mecanisme.

## Afegir una ordre, de punta a punta

L'exemple afegeix *Plafó > Mida de la selecció* amb Alt+Z al gestor de fitxers.

**1. L'ordre**, a `navigator/widgets/manager/commands.py` (i al seu `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. El gestor.** Un mètode d'un mixin engega la feina i torna de seguida; un gestor no espera mai un quadre de diàleg.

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

Una ordre d'una sola línia pot anar a la secció `commands:` del marcatge, com la majoria de les de `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Quan es pot executar.** `refusal()` retorna per què no, o `""`; una entrada del menú mostra el motiu com a indicació emergent.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. La tecla i l'entrada del menú**, a `manager.nml`: una línia a `keys:` i una entrada al menú Plafó.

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

L'entrada mostra la tecla que hi assigna la taula; `key='Alt-Z'` només és per a una ordre que cap taula no assigna. Una ordre per a tota l'aplicació va a `Navigator.keys` i a `main_menu.nml`.

**5. Regenereu i comproveu:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

La línia de l'ordre a `keybindings.ini` és el nom de la seva classe en snake case, de manera que reanomenar la classe reanomena l'assignació de tecla de l'usuari.

## Paràmetres

Cada paràmetre és un camp d'una [`Section`](../../reference/navigator/settings.md#section) del `SETTINGS` compartit. Un valor és reactiu: el codi que el llegeix en un efecte o una vinculació segueix els canvis.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Al marcatge, vinculeu-vos-hi: `visible: SETTINGS.editor.show_options`.

**Afegir-ne un** vol dir un [`Setting`](../../reference/navigator/settings.md#setting) a la secció, amb el codi que el llegeix. El tipus del valor per defecte decideix com s'analitza el text del fitxer; `doc` és el comentari al fitxer i la indicació emergent a la pàgina de configuració.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Una casella de selecció necessita aleshores el seu nom al final de la tupla del grup de la pàgina (`BEHAVIOR`, `DISPLAY`) i un rètol al final dels `items` d'aquest `CheckBoxes` al `.nml` de la pàgina de configuració. Una secció nova també s'afegeix a `SECTIONS` i s'anota a `Settings`.

Canviar i desar, com fa el botó *OK* d'un quadre de configuració:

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

`save(section=...)` torna a llegir el fitxer i en substitueix només aquella secció, de manera que les edicions fetes a mà en altres llocs es conserven. Des d'una finestra que desa sovint, feu servir `navigator.settings.save_or_say(section, app)`, que informa d'un error una sola vegada.

## Unitats i `Location`

Els fitxers poden ser al disc, en un servidor, dins d'un arxiu o a la memòria. Una [`Location`](../../reference/navigator/lib/drives/location.md#location) diu on; la [unitat](../../reference/navigator/lib/drives/base.md#drive) que `drive_of()` hi troba hi llegeix i hi escriu. El codi pensat per funcionar en qualsevol unitat pren una `Location` i no hi crida mai `open()` ni `os.*`.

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

Una unitat declara què pot fer; pregunteu-ho abans d'oferir una ordre:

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

## Fer una operació de fitxers

Hi ha dues regles per a tot el que canvia fitxers:

- **Fora del bucle.** La feina s'executa en un fil mitjançant [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), que només mostra un quadre de progrés si triga. El fil i el bucle comparteixen un [`Job`](../../reference/navigator/lib/system/job.md#job): camps simples i un indicador d'aturada, mai un giny ni estat reactiu.
- **A través dels ganxos `file.*`.** Pregunteu a `before` (un connector s'hi pot negar) i informeu `after`, o un connector de protecció queda esquivat. Els ganxos es declaren a `navigator/lib/plugins/hooks.py`.

Un mètode de `Manager` engegat per un gestor, que trunca els fitxers seleccionats:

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

Una operació amb un ganxo propi (copiar, esborrar, mkdir, reanomenar...) fa servir directament `HOOKS.before(name, **payload)` i `HOOKS.fire(name, **payload)`, com fa F7:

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

Un procés de treball que ha de preguntar des del seu fil fa servir `navigator.lib.plugins.hooks.asker(job, origin)`, que passa la pregunta al bucle a través de la tasca. Les tasques de llarga durada de copiar i esborrar són els exemples més complets: `navigator/lib/file_ops/filecopy.py` i `fileerase.py`.

## Models i la base de dades

Les taules de Navigator són documents de model a `navigator/models/`, un directori cadascun, construïts com qualsevol component:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Feu-los servir a través de la classe; la base de dades s'obre a `main()`, i cada prova en rep una `:memory:` buida.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Les consultes són ràpides, però continuen sent accés al disc: des d'un gestor, feu-ne poques, i feu la feina massiva en un fil. [La base de dades](12-database.md) tracta els models, les consultes i la migració.
