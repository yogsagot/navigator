<!-- source: c908dedc028d -->
# Navigator od znotraj

Upravitelj datotek je aplikacija navkit, katere korenski gradnik je komponenta navml. Ta stran pokaže, kje je kaj, in
opiše spremembe, ki se delajo najpogosteje: ukaz, nastavitev, datotečna operacija.

## Kje je kaj

| Pot | Kaj |
|---|---|
| `navigator/__main__.py` | `main()`, ukazna vrstica in [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikacija |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), korenski gradnik: konzola, namizje, menijska vrstica, ukazna vrstica, vrstica tipk |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), okno z dvema ploščama, razdeljeno na mešalne razrede po funkcijah |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), en seznam datotek |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | ukazi, združeni z gradniki, ki jih obravnavajo |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), vsi razdelki datoteke `navigator.ini` |
| `navigator/lib/` | modeli: pogoni, datotečne operacije, pregledovalnik, urejevalnik, konfiguracija |
| `navigator/models/` | tabele podatkovne zbirke, vsaka svoj dokument modela |

**Gradnika nikoli ne uvažajte iz `navigator.__main__`.** Ta modul je že naložen kot `__main__`, in uvoz po imenu
zgradi drugo kopijo vsakega razreda. Vsak gradnik uvozite iz njegovega lastnega modula:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Zagon

`main()` opravi vse, kar se dotika diska, v tem vrstnem redu, nato zgradi aplikacijo in jo zažene:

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

`Navigator.__init__` se diska ne dotika, zato ga lahko test zgradi neposredno. Ustvari `Shell`, ki ustvari menijsko
vrstico, namizje in prvi `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
nato obnovi shranjeno namizje, zažene časovnike in nazadnje vtičnike, ne da bi nanje čakal.

Iz aplikacije so glavni objekti oddaljeni en atribut:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Plošče

Plošča prikazuje eno mapo. Njeno mesto je [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, ki deluje za vsak pogon; `Panel.path` je isto kot lokalni `Path` in na vsakem drugem pogonu sproži izjemo.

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

Seznam se bere v niti. Koda, ki premakne ploščo in nato bere `items`, mora počakati na branje (v testih
[`LISTED`](16-testing.md#čakanje-na-delo-v-niti)).

## Ukazi

Ukaz je majhen razred, podrazred `Event`, poimenovan po DN-jevem ukazu `cm*`, kjer je ta obstajal. Kode ne nosi;
obravnavalnik je metoda `on_*`, poimenovana po njem v snake case, na gradniku, ki se nanj odzove.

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

Tipka, menijski ukaz, vrstica tipk in paleta ukazov vsi pošljejo ukaz iz gradnika s fokusom; izvede ga najbližji
gradnik z obravnavalnikom. Ukaz, ki ga nihče ne obravnava, je zatemnjen. Mehanizem opisuje
[Dogodki, ukazi in tipke](05-events-commands-keys.md).

## Dodajanje ukaza od začetka do konca

Primer upravitelju datotek doda *Plošča > Velikost izbora* na Alt+Z.

**1. Ukaz**, v `navigator/widgets/manager/commands.py` (in v njegovem `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Obravnavalnik.** Metoda mešalnega razreda začne delo in takoj vrne; obravnavalnik nikoli ne čaka na pogovorno
okno.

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

Enovrstičnica lahko gre namesto tega v razdelek `commands:` v oznakah, kot večina tistih v `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kdaj se sme izvesti.** `refusal()` vrne razlog, zakaj ne, ali `""`; menijski ukaz razlog prikaže kot svoj
opis orodja (tooltip).

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tipka in menijski ukaz**, v `manager.nml`: vrstica v `keys:` in vnos v meniju Plošča.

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

Menijski ukaz prikaže tipko, ki jo veže tabela; `key='Alt-Z'` je le za ukaz, ki ga ne veže nobena tabela. Ukaz za
vso aplikacijo gre namesto tega v `Navigator.keys` in `main_menu.nml`.

**5. Ponovno generirajte in preverite:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Vrstica ukaza v `keybindings.ini` je ime njegovega razreda v snake case, zato preimenovanje razreda preimenuje
uporabnikovo bližnjico tipkovnice.

## Nastavitve

Vsaka nastavitev je polje [`Section`](../../reference/navigator/settings.md#section) na skupnem `SETTINGS`. Vrednost
je reaktivna: koda, ki jo bere v učinku ali vezavi, sledi spremembi.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

V oznakah se vežite nanjo: `visible: SETTINGS.editor.show_options`.

**Dodajanje nove** pomeni [`Setting`](../../reference/navigator/settings.md#setting) na razdelku, s kodo, ki jo bere.
Tip privzete vrednosti določa, kako se razčleni besedilo v datoteki; `doc` je komentar v datoteki in opis orodja na
strani nastavitev.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Potrditveno polje nato potrebuje svoje ime na koncu skupinske terke strani (`BEHAVIOR`, `DISPLAY`) in napis na koncu
`items` tistega `CheckBoxes` v `.nml` strani nastavitev. Nov razdelek se doda tudi v `SECTIONS` in označi s tipom na
`Settings`.

Spreminjanje in shranjevanje, kot to naredi OK pogovornega okna nastavitev:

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

`save(section=...)` ponovno prebere datoteko in zamenja le ta razdelek, zato ročni popravki drugje ostanejo. Iz okna,
ki pogosto shranjuje, uporabite `navigator.settings.save_or_say(section, app)`, ki o neuspehu poroča enkrat.

## Pogoni in `Location`

Datoteke so lahko na disku, na strežniku, v arhivu ali v pomnilniku. [`Location`](../../reference/navigator/lib/drives/location.md#location)
pove, kje; [pogon](../../reference/navigator/lib/drives/base.md#drive), ki ga zanjo najde `drive_of()`, tam bere in
piše. Koda, ki naj deluje na vsakem pogonu, sprejme `Location` in na njem nikoli ne kliče `open()` ali `os.*`.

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

Pogon pove, kaj zmore; vprašajte ga, preden ponudite ukaz:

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

## Izvajanje datotečne operacije

Za vse, kar spreminja datoteke, veljata dve pravili:

- **Zunaj zanke.** Delo teče v niti prek [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  ki pokaže okno z napredkom le, če traja dolgo. Nit in zanka si delita
  [`Job`](../../reference/navigator/lib/system/job.md#job): navadna polja in zastavico za ustavitev, nikoli gradnika ali
  reaktivnega stanja.
- **Skozi kavlje `file.*`.** Vprašajte `before` (vtičnik lahko zavrne) in sporočite `after`, sicer je zaščitni vtičnik
  obiden. Kavlji so deklarirani v `navigator/lib/plugins/hooks.py`.

Metoda razreda Manager, ki jo zažene obravnavalnik, in skrajša izbrane datoteke na nič:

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

Operacija z lastnim kavljem (kopiranje, brisanje, mkdir, preimenovanje ...) uporabi neposredno
`HOOKS.before(name, **payload)` in `HOOKS.fire(name, **payload)`, kot to naredi F7:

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

Delavec, ki mora vprašati iz svoje niti, uporabi `navigator.lib.plugins.hooks.asker(job, origin)`, ki vprašanje
prek opravila (job) preda zanki. Dolgotrajni opravili kopiranja in brisanja sta popolnejša primera:
`navigator/lib/file_ops/filecopy.py` in `fileerase.py`.

## Modeli in podatkovna zbirka

Navigatorjeve tabele so dokumenti modelov v `navigator/models/`, vsak v svoji mapi, zgrajeni kot katera koli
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

Uporabljajte jih prek razreda; podatkovna zbirka se odpre v `main()`, vsak test pa dobi prazno zbirko `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Poizvedbe so hitre, a so še vedno dostop do diska: iz obravnavalnika naj jih bo malo, množično delo pa opravite v
niti. [Podatkovna zbirka](12-database.md) opisuje modele, poizvedbe in migracijo.
