<!-- source: c908dedc028d -->
# Unutar Navigatora

Upravitelj datoteka je navkit aplikacija čiji je korijenski widget navml komponenta. Ova stranica pokazuje gdje se
što nalazi i prolazi kroz promjene koje se najčešće rade: naredbu, postavku, operaciju nad datotekama.

## Gdje se što nalazi

| Putanja | Što |
|---|---|
| `navigator/__main__.py` | `main()`, naredbeni redak i [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikacija |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), korijenski widget: konzola, radna površina, traka izbornika, naredbeni redak, traka tipki |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), prozor s dvije ploče, podijeljen u mixine po značajkama |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), jedan popis datoteka |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | naredbe, grupirane uz widgete koji ih obrađuju |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), svaki odjeljak datoteke `navigator.ini` |
| `navigator/lib/` | modeli: pogoni, operacije nad datotekama, preglednik, uređivač, konfiguracija |
| `navigator/models/` | tablice baze podataka, svaka jedan dokument modela |

**Nikad ne uvozite widget iz `navigator.__main__`.** Taj je modul već učitan kao `__main__`, a uvoz po imenu stvara
drugu kopiju svake klase. Svaki widget uvezite iz njegova vlastitog modula:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Pokretanje

`main()` obavlja sve što dira disk, ovim redoslijedom, a zatim stvara aplikaciju i pokreće je:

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

`Navigator.__init__` ne dira disk, i zato ga test može stvoriti izravno. On stvara `Shell`, koji stvara traku
izbornika, radnu površinu i prvi `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
zatim vraća spremljenu radnu površinu, pokreće mjerače vremena i na kraju pokreće dodatke, ne čekajući ih.

Iz aplikacije su glavni objekti udaljeni jedan atribut:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Ploče

Ploča prikazuje jednu mapu. Njezino je mjesto [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location` koji radi za svaki pogon; `Panel.path` je isto kao lokalni `Path` i baca iznimku na svakom drugom pogonu.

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

Popis se čita u zasebnoj niti. Kod koji premjesti ploču, a zatim čita `items`, mora pričekati čitanje (u testovima
[`LISTED`](16-testing.md#čekanje-na-posao-u-zasebnoj-niti)).

## Naredbe

Naredba je mala klasa, podklasa `Event`, nazvana prema DN-ovoj naredbi `cm*` ako je takva postojala. Ne nosi kod;
rukovatelj (handler) je metoda `on_*` nazvana prema njoj u snake case obliku, na widgetu koji na nju odgovara.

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

Tipka, stavka izbornika, traka tipki i paleta naredbi sve emitiraju naredbu iz widgeta u fokusu; izvršava je
najbliži widget s rukovateljem. Naredba koju nitko ne obrađuje prikazuje se sivo. Mehanizam je opisan u
[Događaji, naredbe i tipke](05-events-commands-keys.md).

## Dodavanje naredbe od početka do kraja

Primjer upravitelju datoteka dodaje *Ploča > Veličina odabira* na Alt+Z.

**1. Naredba**, u `navigator/widgets/manager/commands.py` (i u njegovu `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Rukovatelj.** Metoda mixina pokreće posao i odmah se vraća; rukovatelj nikad ne čeka dijaloški okvir.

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

Jednolinijski kod umjesto toga može ići u odjeljak `commands:` označavanja, kao većina onih u `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kada se smije izvršiti.** `refusal()` vraća razlog zašto ne, ili `""`; stavka izbornika prikazuje razlog kao
savjet.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tipka i stavka izbornika**, u `manager.nml`: redak u `keys:` i stavka u izborniku Ploča.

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

Stavka prikazuje tipku koju veže tablica; `key='Alt-Z'` je samo za naredbu koju ne veže nijedna tablica. Naredba za
cijelu aplikaciju umjesto toga ide u `Navigator.keys` i `main_menu.nml`.

**5. Ponovno generirajte i provjerite:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Redak naredbe u `keybindings.ini` je ime njezine klase u snake case obliku, pa preimenovanje klase preimenuje i
korisnikov prečac.

## Postavke

Svaka je postavka polje nekog [`Section`](../../reference/navigator/settings.md#section) na zajedničkom `SETTINGS`.
Vrijednost je reaktivna: kod koji je čita u efektu ili vezanju prati promjenu.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

U označavanju se vežite na nju: `visible: SETTINGS.editor.show_options`.

**Dodavanje nove** znači [`Setting`](../../reference/navigator/settings.md#setting) u odjeljku, s kodom koji je čita.
Tip zadane vrijednosti određuje kako se raščlanjuje tekst datoteke; `doc` je komentar u datoteci i savjet na stranici
postavki.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Potvrdni okvir tada treba svoje ime na kraju n-torke grupe stranice (`BEHAVIOR`, `DISPLAY`) i naziv na kraju svojstva
`items` tog `CheckBoxes` u `.nml` datoteci stranice postavki. Novi se odjeljak također dodaje u `SECTIONS` i
anotira na `Settings`.

Mijenjanje i spremanje, kao što to radi OK dijaloškog okvira postavki:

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

`save(section=...)` ponovno čita datoteku i zamjenjuje samo taj odjeljak, pa ručne izmjene drugdje ostaju. Iz
prozora koji često sprema koristite `navigator.settings.save_or_say(section, app)`, koji neuspjeh prijavljuje jednom.

## Pogoni i `Location`

Datoteke mogu biti na disku, na poslužitelju, u arhivi ili u memoriji. [`Location`](../../reference/navigator/lib/drives/location.md#location)
kaže gdje; [pogon](../../reference/navigator/lib/drives/base.md#drive) koji za nju pronađe `drive_of()` ondje čita i
piše. Kod koji treba raditi na svakom pogonu prima `Location` i nad njom nikad ne poziva `open()` ni `os.*`.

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

Pogon izjavljuje što može; pitajte prije nego što ponudite naredbu:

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

## Izvođenje operacije nad datotekama

Za sve što mijenja datoteke vrijede dva pravila:

- **Izvan petlje.** Posao se izvodi u zasebnoj niti pomoću [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  koji prikazuje okvir napretka samo ako traje dugo. Nit i petlja dijele
  [`Job`](../../reference/navigator/lib/system/job.md#job): obična polja i zastavicu zaustavljanja, nikad widget ni
  reaktivno stanje.
- **Kroz kuke `file.*`.** Pitajte `before` (dodatak može odbiti) i javite `after`, inače se zaštitni dodatak
  zaobilazi. Kuke su deklarirane u `navigator/lib/plugins/hooks.py`.

Metoda klase Manager koju pokreće rukovatelj, a skraćuje odabrane datoteke:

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

Operacija s vlastitom kukom (kopiranje, brisanje, mkdir, preimenovanje...) izravno koristi `HOOKS.before(name, **payload)`
i `HOOKS.fire(name, **payload)`, kao F7:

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

Radnik koji mora pitati iz svoje niti koristi `navigator.lib.plugins.hooks.asker(job, origin)`, koji pitanje
prosljeđuje petlji kroz posao. Dugotrajni poslovi kopiranja i brisanja potpuniji su primjeri:
`navigator/lib/file_ops/filecopy.py` i `fileerase.py`.

## Modeli i baza podataka

Navigatorove tablice su dokumenti modela u `navigator/models/`, svaki u svojoj mapi, izgrađeni kao i svaka
komponenta:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Koristite ih kroz klasu; baza se otvara u `main()`, a svaki test dobiva praznu bazu `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Upiti su brzi, ali su ipak pristup disku: iz rukovatelja ih neka bude malo, a skupni posao radite u zasebnoj niti.
[Baza podataka](12-database.md) opisuje modele, upite i migraciju.
