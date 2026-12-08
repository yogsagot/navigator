<!-- source: c908dedc028d -->
# Navigator pe dinăuntru

Managerul de fișiere este o aplicație navkit al cărei widget rădăcină este o componentă navml. Această pagină arată
unde se află lucrurile și parcurge schimbările făcute cel mai des: o comandă, o setare, o operație cu fișiere.

## Unde se află lucrurile

| Cale | Ce conține |
|---|---|
| `navigator/__main__.py` | `main()`, linia de comandă și [`Navigator`](../../reference/navigator/__main__.md#navigator), aplicația |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widgetul rădăcină: consola, desktopul, bara de meniu, linia de comandă, bara de taste |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), fereastra cu două panouri, împărțită în mixinuri după funcționalitate |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), o listă de fișiere |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | comenzile, grupate cu widgeturile care le tratează |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), fiecare secțiune din `navigator.ini` |
| `navigator/lib/` | modelele: unități, operații cu fișiere, vizualizator, editor, configurare |
| `navigator/models/` | tabelele bazei de date, câte un document de model fiecare |

**Nu importați niciodată un widget din `navigator.__main__`.** Acel modul este deja încărcat ca `__main__`, iar
importarea lui după nume construiește o a doua copie a fiecărei clase. Importați fiecare widget din propriul său modul:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Pornirea

`main()` face tot ce atinge discul, în această ordine, apoi construiește aplicația și o rulează:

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

`Navigator.__init__` nu atinge discul, de aceea un test poate construi una direct. Creează `Shell`, care creează bara
de meniu, desktopul și primul `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
restaurează apoi un desktop salvat, pornește temporizatoarele și pornește pluginurile la urmă, fără să le aștepte.

Din aplicație, obiectele principale sunt la un atribut distanță:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panouri

Un panou arată un director. Locul său este [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
un `Location`, care funcționează pe orice unitate; `Panel.path` este același lucru ca `Path` local și ridică o excepție
pe orice altă unitate.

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

Listarea se citește pe un fir de execuție (thread). Codul care mută un panou și apoi citește `items` trebuie să
aștepte citirea (în teste, [`LISTED`](16-testing.md#așteptarea-lucrului-de-pe-un-fir)).

## Comenzi

O comandă este o clasă mică, o subclasă a lui `Event`, numită după comanda `cm*` a lui DN acolo unde a existat una. Nu
conține cod; handlerul este o metodă `on_*` numită după ea în snake case, pe widgetul care îi răspunde.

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

O tastă, un element de meniu, bara de taste și paleta de comenzi emit toate comanda din widgetul cu focus; cel mai
apropiat widget cu un handler o execută. O comandă pe care nu o tratează nimeni este afișată în gri. Vedeți
[Evenimente, comenzi și taste](05-events-commands-keys.md) pentru mecanism.

## Adăugarea unei comenzi, de la cap la coadă

Exemplul adaugă managerului de fișiere *Panou > Mărime selecție* pe Alt+Z.

**1. Comanda**, în `navigator/widgets/manager/commands.py` (și în `__all__` al său):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Handlerul.** O metodă de mixin pornește lucrul și revine imediat; un handler nu așteaptă niciodată o casetă de
dialog.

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

O comandă de o linie poate merge în schimb în secțiunea `commands:` a marcajului, ca majoritatea celor din
`manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Când poate rula.** `refusal()` întoarce motivul pentru care nu poate, sau `""`; un element de meniu arată motivul
ca indiciu.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tasta și elementul de meniu**, în `manager.nml`: o linie în `keys:` și o intrare în meniul Panou.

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

Elementul arată tasta pe care o leagă tabelul; `key='Alt-Z'` este doar pentru o comandă pe care niciun tabel nu o
leagă. O comandă pentru întreaga aplicație merge în schimb în `Navigator.keys` și `main_menu.nml`.

**5. Regenerare și verificare:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Linia comenzii în `keybindings.ini` este numele clasei sale în snake case, așa că redenumirea clasei redenumește
atribuirea de taste a utilizatorului.

## Setări

Fiecare setare este un câmp al unei [`Section`](../../reference/navigator/settings.md#section) din `SETTINGS`-ul comun.
O valoare este reactivă: codul care o citește într-un efect sau într-o legare urmează o schimbare.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

În marcaj, legați-vă de ea: `visible: SETTINGS.editor.show_options`.

**Adăugarea uneia** înseamnă un [`Setting`](../../reference/navigator/settings.md#setting) în secțiune, împreună cu
codul care îl citește. Tipul valorii implicite decide cum se interpretează textul din fișier; `doc` este comentariul
din fișier și indiciul din pagina de configurare.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

O casetă de bifare are apoi nevoie de numele ei la sfârșitul tuplului de grup al paginii (`BEHAVIOR`, `DISPLAY`) și de
o etichetă la sfârșitul lui `items` al acelui `CheckBoxes` în `.nml`-ul paginii de configurare. O secțiune nouă se
adaugă și în `SECTIONS` și se adnotează în `Settings`.

Schimbarea și salvarea, așa cum face butonul OK al unei casete de configurare:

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

`save(section=...)` recitește fișierul și înlocuiește doar acea secțiune, astfel încât modificările făcute de mână în
altă parte se păstrează. Dintr-o fereastră care salvează des, folosiți `navigator.settings.save_or_say(section, app)`,
care raportează un eșec o singură dată.

## Unități și `Location`

Fișierele pot fi pe disc, pe un server, într-o arhivă sau în memorie. Un [`Location`](../../reference/navigator/lib/drives/location.md#location)
spune unde; [unitatea](../../reference/navigator/lib/drives/base.md#drive) pe care `drive_of()` o găsește pentru el
citește și scrie acolo. Codul menit să funcționeze pe orice unitate primește un `Location` și nu apelează niciodată
`open()` sau `os.*` pe el.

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

O unitate declară ce poate face; întrebați înainte de a oferi o comandă:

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

## Efectuarea unei operații cu fișiere

Două reguli sunt valabile pentru orice schimbă fișiere:

- **În afara buclei.** Lucrul rulează pe un fir prin [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  care arată o casetă de progres doar dacă durează mult. Firul și bucla împart un
  [`Job`](../../reference/navigator/lib/system/job.md#job): câmpuri simple și un indicator de oprire, niciodată un
  widget sau stare reactivă.
- **Prin hook-urile `file.*`.** Întrebați `before` (un plugin poate refuza) și anunțați `after`, altfel un plugin de
  protecție este ocolit. Hook-urile sunt declarate în `navigator/lib/plugins/hooks.py`.

O metodă a lui Manager lansată de un handler, care trunchiază fișierele selectate:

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

O operație cu un hook propriu (copiere, ștergere, mkdir, redenumire...) folosește direct
`HOOKS.before(name, **payload)` și `HOOKS.fire(name, **payload)`, cum face F7:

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

Un worker care trebuie să pună o întrebare din firul său folosește `navigator.lib.plugins.hooks.asker(job, origin)`,
care trimite întrebarea buclei prin job. Joburile de copiere și ștergere, de lungă durată, sunt exemplele mai complete:
`navigator/lib/file_ops/filecopy.py` și `fileerase.py`.

## Modelele și baza de date

Tabelele lui Navigator sunt documente de model sub `navigator/models/`, câte un director fiecare, construite ca orice
componentă:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Folosiți-le prin clasă; baza de date este deschisă în `main()`, iar fiecare test primește una goală, `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Interogările sunt rapide, dar sunt totuși acces la disc: dintr-un handler, faceți-le puține, iar lucrul în masă
faceți-l pe un fir. [Baza de date](12-database.md) tratează modelele, interogările și migrarea.
