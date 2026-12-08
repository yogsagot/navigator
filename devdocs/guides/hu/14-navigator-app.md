<!-- source: c908dedc028d -->
# A Navigator belülről

A fájlkezelő egy navkit-alkalmazás, amelynek gyökérwidgetje egy navml-komponens. Ez az oldal megmutatja, mi hol található, és végigveszi a leggyakoribb változtatásokat: egy parancsot, egy beállítást, egy fájlműveletet.

## Mi hol található

| Út | Mi |
|---|---|
| `navigator/__main__.py` | a `main()`, a parancssor és a [`Navigator`](../../reference/navigator/__main__.md#navigator), az alkalmazás |
| `navigator/widgets/shell/shell/` | a [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), a gyökérwidget: konzol, asztal, menüsor, parancssor, billentyűsor |
| `navigator/widgets/manager/manager/` | a [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), a kétpaneles ablak, funkciók szerint mixinekre bontva |
| `navigator/widgets/manager/panel/` | a [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), egy fájllista |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | a parancsok, az őket kezelő widgetek mellé csoportosítva |
| `navigator/settings.py` | a [`SETTINGS`](../../reference/navigator/settings.md), a `navigator.ini` minden szakasza |
| `navigator/lib/` | a modellek: meghajtók, fájlműveletek, megjelenítő, szerkesztő, konfiguráció |
| `navigator/models/` | az adatbázis táblái, mindegyik egy modelldokumentum |

**Soha ne importáljon widgetet a `navigator.__main__` modulból.** Ez a modul már `__main__` néven be van töltve, és a néven keresztüli importálása minden osztályból egy második példányt hoz létre. Minden widgetet a saját moduljából importáljon:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Indulás

A `main()` mindent elvégez, ami a lemezhez nyúl, ebben a sorrendben, majd felépíti az alkalmazást és elindítja:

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

A `Navigator.__init__` nem nyúl a lemezhez, ezért egy teszt közvetlenül is létrehozhat egyet. Létrehozza a `Shell` példányt, amely létrehozza a menüsort, az asztalt és az első `Manager` ablakot. A [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) ezután visszaállítja a mentett asztalt, elindítja az időzítőket, és utolsóként elindítja a bővítményeket, anélkül hogy megvárná őket.

Az alkalmazásból a fő objektumok egyetlen attribútumnyira vannak:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panelek

Egy panel egy könyvtárat mutat. A helye a [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), egy `Location`, amely bármely meghajtón működik; a `Panel.path` ugyanez helyi `Path` formájában, és bármely más meghajtón kivételt dob.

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

A lista egy szálon olvasódik be. Az a kód, amely áthelyez egy panelt, majd kiolvassa az `items` értékét, köteles megvárni a beolvasást (tesztekben a [`LISTED`](16-testing.md#várakozás-egy-szálon-futó-munkára) segítségével).

## Parancsok

A parancs egy kis osztály, egy `Event` alosztály, amelyet a DN `cm*` parancsáról neveznek el, ahol volt ilyen. Nem tartalmaz kódot; a kezelő egy róla snake case formában elnevezett `on_*` metódus azon a widgeten, amely válaszol rá.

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

Egy billentyű, egy menüpont, a billentyűsor és a parancspaletta egyaránt a fókuszban lévő widgettől bocsátja ki a parancsot; a legközelebbi widget, amelynek van kezelője, futtatja. Az a parancs, amelyet senki sem kezel, szürkén jelenik meg. A mechanizmust az [Események, parancsok és billentyűk](05-events-commands-keys.md) írja le.

## Parancs hozzáadása az elejétől a végéig

A példa a *Panel > Kijelölés mérete* parancsot adja hozzá a fájlkezelőhöz az Alt+Z billentyűre.

**1. A parancs**, a `navigator/widgets/manager/commands.py` fájlban (és annak `__all__` listájában):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. A kezelő.** Egy mixinmetódus elindítja a munkát, és azonnal visszatér; a kezelő sosem vár párbeszédablakra.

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

Egy egysoros a jelölés `commands:` szakaszába is kerülhet, ahogy a `manager.nml` legtöbb parancsa: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Mikor futhat.** A `refusal()` visszaadja, miért nem, vagy `""` értéket; egy menüpont az okot tippként mutatja.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. A billentyű és a menüpont**, a `manager.nml` fájlban: egy sor a `keys:` szakaszban és egy bejegyzés a *Panel* menüben.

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

A menüpont azt a billentyűt mutatja, amelyet a tábla hozzárendel; a `key='Alt-Z'` csak olyan parancshoz kell, amelyet egyetlen tábla sem köt billentyűhöz. Az egész alkalmazásra vonatkozó parancs ehelyett a `Navigator.keys` és a `main_menu.nml` helyére kerül.

**5. Újragenerálás és ellenőrzés:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

A parancs sora a `keybindings.ini` fájlban az osztálynév snake case formában, így az osztály átnevezése a felhasználó billentyű-hozzárendelését is átnevezi.

## Beállítások

Minden beállítás egy [`Section`](../../reference/navigator/settings.md#section) mezője a közös `SETTINGS` objektumon. Az érték reaktív: az a kód, amely effektben vagy kötésben olvassa, követi a változását.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

A jelölésben kösse hozzá: `visible: SETTINGS.editor.show_options`.

**Új beállítás hozzáadása** egy [`Setting`](../../reference/navigator/settings.md#setting) a szakaszon, az azt olvasó kóddal együtt. Az alapértelmezés típusa dönti el, hogyan értelmeződik a fájl szövege; a `doc` a megjegyzés a fájlban és a tipp a beállítási oldalon.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Egy jelölőnégyzethez ezután a neve kell az oldal csoport-tuple-jének végére (`BEHAVIOR`, `DISPLAY`), és egy felirat az adott `CheckBoxes` `items` listájának végére a beállítási oldal `.nml` fájljában. Egy új szakaszt a `SECTIONS` listához is hozzá kell adni, és annotálni kell a `Settings` osztályon.

Módosítás és mentés, ahogy egy beállító párbeszédablak OK gombja teszi:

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

A `save(section=...)` újraolvassa a fájlt, és csak az adott szakaszt cseréli le, így a máshol kézzel végzett módosítások megmaradnak. Egy gyakran mentő ablakból használja a `navigator.settings.save_or_say(section, app)` függvényt, amely egy hibát egyszer jelent.

## Meghajtók és a `Location`

A fájlok lehetnek a lemezen, egy kiszolgálón, egy archívumban vagy a memóriában. Egy [`Location`](../../reference/navigator/lib/drives/location.md#location) mondja meg, hol; az a [meghajtó](../../reference/navigator/lib/drives/base.md#drive), amelyet a `drive_of()` talál hozzá, ott olvas és ír. A bármely meghajtón működni szánt kód `Location` értéket kap, és soha nem hív rá `open()` vagy `os.*` függvényt.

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

Egy meghajtó kijelenti, mire képes; kérdezze meg, mielőtt egy parancsot felkínálna:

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

## Fájlművelet végrehajtása

Mindenre, ami fájlokat módosít, két szabály vonatkozik:

- **Az eseményhurkon kívül.** A munka egy szálon fut a [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) segítségével, amely csak akkor mutat folyamatjelző ablakot, ha sokáig tart. A szál és az eseményhurok egy [`Job`](../../reference/navigator/lib/system/job.md#job) objektumon osztozik: egyszerű mezőkön és egy leállítási jelzőn, soha nem widgeten vagy reaktív állapoton.
- **A `file.*` hookokon keresztül.** Kérdezze meg a `before` fázist (egy bővítmény elutasíthatja), és értesítse az `after` fázist, különben egy védő bővítmény kimarad. A hookok a `navigator/lib/plugins/hooks.py` fájlban vannak deklarálva.

Egy kezelő által elindított Manager-metódus, amely a kijelölt fájlokat csonkolja:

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

Egy saját hookkal rendelkező művelet (másolás, törlés, könyvtár létrehozása, átnevezés...) közvetlenül a `HOOKS.before(name, **payload)` és a `HOOKS.fire(name, **payload)` hívást használja, ahogy az F7 is:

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

Az a feldolgozó, amelynek a saját szálából kell kérdeznie, a `navigator.lib.plugins.hooks.asker(job, origin)` függvényt használja, amely a kérdést a jobon keresztül juttatja el az eseményhurokhoz. A hosszan futó másolási és törlési jobok a teljesebb példák: `navigator/lib/file_ops/filecopy.py` és `fileerase.py`.

## Modellek és az adatbázis

A Navigator táblái modelldokumentumok a `navigator/models/` alatt, mindegyik egy könyvtárban, és úgy épülnek fel, mint bármely komponens:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Az osztályon keresztül használja őket; az adatbázist a `main()` nyitja meg, és minden teszt egy üres `:memory:` adatbázist kap.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

A lekérdezések gyorsak, de mégis lemezhozzáférést jelentenek: egy kezelőből kevés legyen belőlük, a tömeges munkát pedig végezze szálon. [Az adatbázis](12-database.md) a modelleket, a lekérdezéseket és a migrációt tárgyalja.
