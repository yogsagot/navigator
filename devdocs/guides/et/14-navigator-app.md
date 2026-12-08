<!-- source: c908dedc028d -->
# Navigator seestpoolt

Failihaldur on navkiti rakendus, mille juurvidin on navml-i komponent. See leht näitab, kus mis asub, ja käib läbi
kõige sagedamini tehtavad muudatused: käsu, sätte, failitoimingu.

## Kus mis asub

| Tee | Mis |
|---|---|
| `navigator/__main__.py` | `main()`, käsurida ja [`Navigator`](../../reference/navigator/__main__.md#navigator), rakendus |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), juurvidin: konsool, töölaud, menüüriba, käsurida, klahviriba |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), kahe paneeliga aken, mis on funktsioonide kaupa mixiniteks jagatud |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), üks faililoend |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | käsud, rühmitatud koos vidinatega, mis neid käsitlevad |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), faili `navigator.ini` kõik jaotised |
| `navigator/lib/` | mudelid: seadmed, failitoimingud, vaatur, redaktor, konfiguratsioon |
| `navigator/models/` | andmebaasi tabelid, igaüks üks mudeldokument |

**Ärge kunagi importige vidinat moodulist `navigator.__main__`.** See moodul on juba laaditud nime all `__main__`, ja
selle importimine nime järgi ehitab igast klassist teise koopia. Importige iga vidin tema enda moodulist:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Käivitamine

`main()` teeb kõik, mis kettaga kokku puutub, selles järjekorras, seejärel ehitab rakenduse ja käivitab selle:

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

`Navigator.__init__` ei puutu ketast, mistõttu test saab selle otse ehitada. See loob `Shell`-i, mis loob menüüriba,
töölaua ja esimese `Manager`-i. Seejärel taastab [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
salvestatud töölaua, käivitab taimerid ja käivitab viimasena pluginad, neid ootamata.

Rakendusest on peamised objektid ühe atribuudi kaugusel:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneelid

Paneel näitab üht kataloogi. Selle asukoht on [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, mis töötab iga seadme puhul; `Panel.path` on sama kohaliku `Path`-ina ja tõstatab erindi igal teisel
seadmel.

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

Loend loetakse lõimes. Kood, mis paneeli liigutab ja seejärel `items` loeb, peab lugemist ootama (testides
[`LISTED`](16-testing.md#lõimes-tehtava-töö-ootamine)).

## Käsud

Käsk on väike klass, `Event`-i alamklass, nimetatud DN-i `cm*` käsu järgi, kui selline oli. See ei sisalda koodi;
käsitleja on `on_*` meetod, mis on nimetatud selle järgi snake case'is, vidinal, mis sellele vastab.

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

Klahv, menüükäsk, klahviriba ja käsupalett väljastavad kõik käsu fookuses olevast vidinast; selle käivitab lähim vidin,
millel on käsitleja. Käsk, mida keegi ei käsitle, on hall. Mehhanismi kohta vt
[Sündmused, käsud ja klahvid](05-events-commands-keys.md).

## Käsu lisamine algusest lõpuni

Näide lisab failihaldurile käsu *Paneel > Valiku suurus* klahvile Alt+Z.

**1. Käsk** failis `navigator/widgets/manager/commands.py` (ja selle `__all__`-is):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Käsitleja.** Mixini meetod alustab tööd ja naaseb kohe; käsitleja ei oota kunagi dialoogiakent.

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

Üherealise käsitleja võib panna hoopis märgistuse jaotisse `commands:`, nagu enamik `manager.nml`-i omadest:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Millal see tohib käivituda.** `refusal()` tagastab põhjuse, miks mitte, või `""`; menüükäsk näitab põhjust oma
kohtspikrina.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Klahv ja menüükäsk** failis `manager.nml`: rida jaotises `keys:` ja kirje menüüs Paneel.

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

Menüükäsk näitab klahvi, mille tabel seob; `key='Alt-Z'` on ainult käsu jaoks, mida ükski tabel ei seo. Kogu
rakenduse käsk läheb hoopis `Navigator.keys`-i ja faili `main_menu.nml`.

**5. Genereerige uuesti ja kontrollige:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Käsu rida failis `keybindings.ini` on selle klassi nimi snake case'is, nii et klassi ümbernimetamine nimetab ümber
kasutaja klahviseose.

## Seaded

Iga säte on ühise `SETTINGS`-i [`Section`](../../reference/navigator/settings.md#section)-i väli. Väärtus on
reaktiivne: kood, mis loeb seda efektis või sidumises, järgib muutust.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Märgistuses siduge sellega: `visible: SETTINGS.editor.show_options`.

**Sätte lisamine** tähendab jaotisse uut [`Setting`](../../reference/navigator/settings.md#setting) välja koos
koodiga, mis seda loeb. Vaikeväärtuse tüüp määrab, kuidas faili teksti parsitakse; `doc` on kommentaar failis ja kohtspikker
seadistuslehel.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Märkeruut vajab seejärel oma nime lehe rühma ennikus (`BEHAVIOR`, `DISPLAY`) lõpus ja pealkirja selle `CheckBoxes`-i
`items`-i lõpus seadistuslehe `.nml`-is. Uus jaotis lisatakse ka `SECTIONS`-isse ja annoteeritakse klassis
`Settings`.

Muutmine ja salvestamine, nagu teeb seadistusdialoogi OK:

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

`save(section=...)` loeb faili uuesti ja asendab ainult selle jaotise, nii et käsitsi tehtud muudatused mujal jäävad
alles. Aknast, mis salvestab sageli, kasutage `navigator.settings.save_or_say(section, app)`, mis teatab tõrkest ühe
korra.

## Seadmed ja `Location`

Failid võivad olla kettal, serveris, arhiivis või mälus. [`Location`](../../reference/navigator/lib/drives/location.md#location)
ütleb, kus; [seade](../../reference/navigator/lib/drives/base.md#drive), mille `drive_of()` selle jaoks leiab, loeb ja
kirjutab seal. Kood, mis peab töötama igal seadmel, võtab `Location`-i ega kutsu sellel kunagi `open()` ega `os.*`.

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

Seade deklareerib, mida see oskab; küsige enne käsu pakkumist:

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

## Failitoimingu tegemine

Kõige kohta, mis faile muudab, kehtib kaks reeglit:

- **Tsüklist väljas.** Töö jookseb lõimes funktsiooni [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)
  kaudu, mis näitab edenemisakent ainult siis, kui see võtab kaua aega. Lõim ja tsükkel jagavad
  [`Job`](../../reference/navigator/lib/system/job.md#job)-i: lihtsad väljad ja peatamislipp, mitte kunagi vidin ega
  reaktiivne olek.
- **Konksude `file.*` kaudu.** Küsige `before` (plugin võib keelduda) ja teatage `after`, muidu jäetakse kaitseplugin
  vahele. Konksud on deklareeritud failis `navigator/lib/plugins/hooks.py`.

Manageri meetod, mille käsitleja käivitab ja mis kärbib valitud failid:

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

Toiming, millel on oma konks (kopeerimine, kustutamine, mkdir, ümbernimetamine...), kasutab otse
`HOOKS.before(name, **payload)` ja `HOOKS.fire(name, **payload)`, nagu F7:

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

Töötaja, mis peab oma lõimest küsima, kasutab `navigator.lib.plugins.hooks.asker(job, origin)`, mis edastab küsimuse
tsüklile töö kaudu. Kauakestvad kopeerimis- ja kustutamistööd on põhjalikumad näited:
`navigator/lib/file_ops/filecopy.py` ja `fileerase.py`.

## Mudelid ja andmebaas

Navigatori tabelid on mudeldokumendid kataloogis `navigator/models/`, igaüks oma kataloogis, ehitatud nagu iga
komponent:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Kasutage neid klassi kaudu; andmebaas avatakse funktsioonis `main()` ja iga test saab tühja `:memory:` andmebaasi.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Päringud on kiired, kuid siiski kettale juurdepääs: käsitlejast tehke neid vähe ja tehke massilist tööd lõimes.
[Andmebaas](12-database.md) käsitleb mudeleid, päringuid ja migratsiooni.
