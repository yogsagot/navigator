<!-- source: c908dedc028d -->
# Dentro Navigator

Il file manager è un'applicazione navkit il cui widget radice è un componente navml. Questa pagina mostra dove si
trovano le cose e percorre le modifiche fatte più spesso: un comando, un'impostazione, un'operazione sui file.

## Dove stanno le cose

| Percorso | Che cosa |
|---|---|
| `navigator/__main__.py` | `main()`, la riga di comando e [`Navigator`](../../reference/navigator/__main__.md#navigator), l'applicazione |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), il widget radice: console, desktop, barra dei menu, riga di comando, barra dei tasti |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), la finestra a due pannelli, divisa in mixin per funzionalità |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), un elenco di file |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | i comandi, raggruppati con i widget che li gestiscono |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), ogni sezione di `navigator.ini` |
| `navigator/lib/` | i modelli: unità, operazioni sui file, visore, editor, configurazione |
| `navigator/models/` | le tabelle del database, un documento modello ciascuna |

**Non importare mai un widget da `navigator.__main__`.** Quel modulo è già caricato come `__main__`, e importarlo per
nome costruisce una seconda copia di ogni classe. Importa ogni widget dal suo modulo:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Avvio

`main()` fa tutto ciò che tocca il disco, in quest'ordine, poi costruisce l'applicazione e la esegue:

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

`Navigator.__init__` non tocca il disco, ed è per questo che un test può costruirne uno direttamente. Crea la
`Shell`, che crea la barra dei menu, il desktop e il primo `Manager`.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) poi ripristina un desktop salvato,
avvia i timer e per ultimi avvia i plugin, senza aspettarli.

Dall'applicazione, gli oggetti principali sono a un attributo di distanza:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Pannelli

Un pannello mostra una directory. La sua posizione è
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), una `Location`, che
funziona per qualsiasi unità; `Panel.path` è la stessa cosa come `Path` locale e solleva un'eccezione su qualsiasi
altra unità.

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

L'elenco viene letto su un thread. Il codice che sposta un pannello e poi legge `items` deve aspettare la lettura (nei
test, [`LISTED`](16-testing.md#aspettare-il-lavoro-su-un-thread)).

## Comandi

Un comando è una piccola classe, una sottoclasse di `Event`, che prende il nome dal comando `cm*` di DN quando ce n'era
uno. Non contiene codice; il gestore è un metodo `on_*` con il suo nome in snake case, sul widget che gli risponde.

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

Un tasto, una voce di menu, la barra dei tasti e la tavolozza dei comandi emettono tutti il comando dal widget con il
focus; lo esegue il widget più vicino che ha un gestore. Un comando che nessuno gestisce appare in grigio. Vedi
[Eventi, comandi e tasti](05-events-commands-keys.md) per il meccanismo.

## Aggiungere un comando, dall'inizio alla fine

L'esempio aggiunge al file manager *Pannello > Dimensione selezione* su Alt+Z.

**1. Il comando**, in `navigator/widgets/manager/commands.py` (e nel suo `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Il gestore.** Un metodo di un mixin avvia il lavoro e ritorna subito; un gestore non attende mai una finestra di
dialogo.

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

Una riga sola può andare invece nella sezione `commands:` del markup, come fa la maggior parte di quelle di
`manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Quando può essere eseguito.** `refusal()` restituisce il motivo per cui no, oppure `""`; una voce di menu mostra
il motivo come tooltip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Il tasto e la voce di menu**, in `manager.nml`: una riga in `keys:` e una voce nel menu Pannello.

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

La voce mostra il tasto che la tabella le assegna; `key='Alt-Z'` serve solo per un comando a cui nessuna tabella
assegna un tasto. Un comando per l'intera applicazione va invece in `Navigator.keys` e `main_menu.nml`.

**5. Rigenera e verifica:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

La riga del comando in `keybindings.ini` è il nome della sua classe in snake case, quindi rinominare la classe rinomina
l'assegnazione tasti dell'utente.

## Impostazioni

Ogni impostazione è un campo di una [`Section`](../../reference/navigator/settings.md#section) sull'oggetto condiviso
`SETTINGS`. Un valore è reattivo: il codice che lo legge in un effetto o in un binding segue una modifica.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Nel markup, collegati ad essa: `visible: SETTINGS.editor.show_options`.

**Aggiungerne una** significa un [`Setting`](../../reference/navigator/settings.md#setting) nella sezione, con il
codice che lo legge. Il tipo del valore predefinito decide come viene interpretato il testo del file; `doc` è il
commento nel file e il tooltip nella pagina di configurazione.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Una casella di controllo richiede poi il suo nome in fondo alla tupla del gruppo della pagina (`BEHAVIOR`,
`DISPLAY`) e una didascalia in fondo agli `items` di quel `CheckBoxes` nel `.nml` della pagina di configurazione. Una
nuova sezione viene anche aggiunta a `SECTIONS` e annotata su `Settings`.

Modificare e salvare, come fa l'OK di una finestra di configurazione:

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

`save(section=...)` rilegge il file e sostituisce solo quella sezione, così le modifiche a mano altrove sopravvivono.
Da una finestra che salva spesso, usa `navigator.settings.save_or_say(section, app)`, che segnala un errore una volta
sola.

## Unità e `Location`

I file possono stare sul disco, su un server, in un archivio o in memoria. Una
[`Location`](../../reference/navigator/lib/drives/location.md#location) dice dove; l'[unità](../../reference/navigator/lib/drives/base.md#drive)
che `drive_of()` trova per essa legge e scrive lì. Il codice pensato per funzionare su qualsiasi unità riceve una
`Location` e non chiama mai `open()` o `os.*` su di essa.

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

Un'unità dichiara che cosa sa fare; chiediglielo prima di offrire un comando:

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

## Eseguire un'operazione sui file

Due regole valgono per tutto ciò che modifica i file:

- **Fuori dal ciclo degli eventi.** Il lavoro gira su un thread tramite
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), che mostra un
  riquadro di avanzamento solo se dura a lungo. Il thread e il ciclo condividono un
  [`Job`](../../reference/navigator/lib/system/job.md#job): campi semplici e un flag di arresto, mai un widget o uno
  stato reattivo.
- **Attraverso gli hook `file.*`.** Chiedi `before` (un plugin può rifiutare) e comunica `after`, altrimenti un
  plugin di protezione viene aggirato. Gli hook sono dichiarati in `navigator/lib/plugins/hooks.py`.

Un metodo di `Manager` avviato da un gestore, che tronca i file selezionati:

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

Un'operazione con un hook proprio (copia, eliminazione, mkdir, rinomina...) usa direttamente
`HOOKS.before(name, **payload)` e `HOOKS.fire(name, **payload)`, come fa F7:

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

Un worker che deve fare una domanda dal suo thread usa `navigator.lib.plugins.hooks.asker(job, origin)`, che porta la
domanda al ciclo degli eventi attraverso il job. I job di lunga durata di copia ed eliminazione sono gli esempi più
completi: `navigator/lib/file_ops/filecopy.py` e `fileerase.py`.

## Modelli e database

Le tabelle di Navigator sono documenti modello sotto `navigator/models/`, una directory ciascuno, costruiti come
qualsiasi componente:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Usali tramite la classe; il database viene aperto in `main()`, e ogni test ne riceve uno `:memory:` vuoto.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Le query sono veloci ma sono comunque accessi al disco: da un gestore, falle poche, e fai il lavoro in blocco su un
thread. [Il database](12-database.md) tratta modelli, query e migrazione.
