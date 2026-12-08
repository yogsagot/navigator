<!-- source: c908dedc028d -->
# Navigator nga brenda

Menaxheri i skedarëve është një aplikacion navkit, widget-i rrënjë i të cilit është një komponent navml. Kjo faqe tregon ku ndodhen gjërat dhe kalon nëpër ndryshimet që bëhen më shpesh: një komandë, një cilësim, një veprim me skedarë.

## Ku ndodhen gjërat

| Shtegu | Çfarë |
|---|---|
| `navigator/__main__.py` | `main()`, rreshti i komandave dhe [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikacioni |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widget-i rrënjë: konsola, desktopi, shiriti i menysë, rreshti i komandave, shiriti i tasteve |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), dritarja me dy panele, e ndarë në mixin-e sipas veçorive |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), një listë skedarësh |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | komandat, të grupuara bashkë me widget-et që i trajtojnë |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), çdo seksion i `navigator.ini` |
| `navigator/lib/` | modelet: disqet, veprimet me skedarë, shikuesi, redaktuesi, konfigurimi |
| `navigator/models/` | tabelat e bazës së të dhënave, secila një dokument modeli |

**Mos importoni kurrë një widget nga `navigator.__main__`.** Ai modul është ngarkuar tashmë si `__main__`, dhe importimi i tij me emër ndërton një kopje të dytë të çdo klase. Importojeni çdo widget nga moduli i vet:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Nisja

`main()` bën gjithçka që prek diskun, në këtë rend, pastaj ndërton aplikacionin dhe e nis:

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

`Navigator.__init__` nuk prek diskun, prandaj një test mund ta ndërtojë drejtpërdrejt. Ai krijon `Shell`, i cili krijon shiritin e menysë, desktopin dhe `Manager`-in e parë. Pastaj [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) rikthen një desktop të ruajtur, nis kohëmatësit dhe, të fundit, nis shtojcat, pa i pritur.

Nga aplikacioni, objektet kryesore janë një atribut larg:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panelet

Një panel shfaq një dosje. Vendi i tij është [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), një `Location`, që funksionon për çdo disk; `Panel.path` është i njëjti vend si një `Path` lokal dhe ngre një përjashtim në çdo disk tjetër.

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

Lista lexohet në një fill ekzekutimi (thread). Kodi që zhvendos një panel dhe pastaj lexon `items` duhet të presë leximin (në teste, [`LISTED`](16-testing.md#pritja-e-punës-në-një-fill)).

## Komandat

Një komandë është një klasë e vogël, nënklasë e `Event`, e emërtuar sipas komandës `cm*` të DN-së kur ka pasur të tillë. Ajo nuk mban kod; trajtuesi është një metodë `on_*` me emrin e saj në snake case, te widget-i që i përgjigjet.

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

Një tast, një zë menyje, shiriti i tasteve dhe paleta e komandave e lëshojnë të gjithë komandën nga widget-i me fokus; e ekzekuton widget-i më i afërt që ka trajtues. Një komandë që nuk e trajton askush shfaqet gri. Shihni [Ngjarjet, komandat dhe tastet](05-events-commands-keys.md) për mekanizmin.

## Shtimi i një komande nga fillimi në fund

Shembulli i shton menaxherit të skedarëve *Paneli > Madhësia e shënimit* te Alt+Z.

**1. Komanda**, në `navigator/widgets/manager/commands.py` (dhe në `__all__` të tij):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Trajtuesi.** Një metodë mixin-i e nis punën dhe kthehet menjëherë; një trajtues nuk pret kurrë një kuti dialogu.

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

Një komandë njëreshtore mund të shkojë në vend të kësaj në seksionin `commands:` të shënjimit, si shumica e atyre të `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kur mund të ekzekutohet.** `refusal()` kthen arsyen pse jo, ose `""`; një zë menyje e shfaq arsyen si këshillë (tooltip).

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tasti dhe zëri i menysë**, në `manager.nml`: një rresht te `keys:` dhe një zë te menyja *Paneli*.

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

Zëri shfaq tastin që lidh tabela; `key='Alt-Z'` është vetëm për një komandë që nuk e lidh asnjë tabelë. Një komandë për gjithë aplikacionin shkon në vend të kësaj te `Navigator.keys` dhe `main_menu.nml`.

**5. Rigjenerimi dhe kontrolli:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Rreshti i komandës në `keybindings.ini` është emri i klasës së saj në snake case, kështu që riemërtimi i klasës riemërton edhe tastin e shkurtër të përdoruesit.

## Cilësimet

Çdo cilësim është një fushë e një [`Section`](../../reference/navigator/settings.md#section) te `SETTINGS` i përbashkët. Vlera është reaktive: kodi që e lexon në një efekt ose në një lidhje e ndjek ndryshimin.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Në shënjim, lidhuni me të: `visible: SETTINGS.editor.show_options`.

**Shtimi i një cilësimi** do të thotë një [`Setting`](../../reference/navigator/settings.md#setting) në seksion, me kodin që e lexon. Tipi i vlerës së parazgjedhur vendos si analizohet teksti i skedarit; `doc` është komenti në skedar dhe këshilla (tooltip) në faqen e cilësimeve.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Pastaj një kuti zgjedhjeje ka nevojë për emrin e saj në fund të tuple-it të grupit të faqes (`BEHAVIOR`, `DISPLAY`) dhe për një titull në fund të `items` të atij `CheckBoxes` në `.nml` të faqes së cilësimeve. Një seksion i ri shtohet gjithashtu te `SECTIONS` dhe anotohet te `Settings`.

Ndryshimi dhe ruajtja, siç bën butoni OK i një kutie dialogu cilësimesh:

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

`save(section=...)` e rilexon skedarin dhe zëvendëson vetëm atë seksion, kështu që ndryshimet me dorë gjetkë mbijetojnë. Nga një dritare që ruan shpesh, përdorni `navigator.settings.save_or_say(section, app)`, i cili e raporton një dështim vetëm një herë.

## Disqet dhe `Location`

Skedarët mund të jenë në disk, në një server, në një arkiv ose në memorie. Një [`Location`](../../reference/navigator/lib/drives/location.md#location) tregon ku; [disku](../../reference/navigator/lib/drives/base.md#drive) që `drive_of()` gjen për të lexon dhe shkruan atje. Kodi që duhet të punojë në çdo disk merr një `Location` dhe nuk thërret kurrë `open()` ose `os.*` mbi të.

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

Një disk deklaron çfarë mund të bëjë; pyeteni para se të ofroni një komandë:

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

## Kryerja e një veprimi me skedarë

Dy rregulla vlejnë për çdo gjë që ndryshon skedarë:

- **Jashtë ciklit.** Puna kryhet në një fill përmes [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), që shfaq një kuti përparimi vetëm nëse zgjat. Filli dhe cikli ndajnë një [`Job`](../../reference/navigator/lib/system/job.md#job): fusha të thjeshta dhe një flamur ndalimi, kurrë një widget apo gjendje reaktive.
- **Përmes hook-ëve `file.*`.** Pyesni `before` (një shtojcë mund të refuzojë) dhe njoftoni `after`, përndryshe një shtojcë mbrojtëse anashkalohet. Hook-ët deklarohen në `navigator/lib/plugins/hooks.py`.

Një metodë e `Manager` e nisur nga një trajtues, që shkurton skedarët e shënuar:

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

Një veprim me hook-un e vet (kopjim, fshirje, krijim dosjeje, riemërtim...) përdor drejtpërdrejt `HOOKS.before(name, **payload)` dhe `HOOKS.fire(name, **payload)`, siç bën F7:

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

Një punëtor që duhet të pyesë nga filli i vet përdor `navigator.lib.plugins.hooks.asker(job, origin)`, i cili ia çon pyetjen ciklit përmes job-it. Punët e gjata të kopjimit dhe fshirjes janë shembujt më të plotë: `navigator/lib/file_ops/filecopy.py` dhe `fileerase.py`.

## Modelet dhe baza e të dhënave

Tabelat e Navigator-it janë dokumente modelesh nën `navigator/models/`, secila në një dosje, të ndërtuara si çdo komponent:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Përdorini përmes klasës; baza e të dhënave hapet në `main()`, dhe çdo test merr një bazë bosh `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Pyetësorët janë të shpejtë, por prapë janë qasje në disk: nga një trajtues, mbajini të paktë dhe punën masive bëjeni në një fill. [Baza e të dhënave](12-database.md) trajton modelet, pyetësorët dhe migrimin.
