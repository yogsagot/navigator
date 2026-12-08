<!-- source: c908dedc028d -->
# Navigator no iekšpuses

Failu pārvaldnieks ir navkit lietotne, kuras saknes logrīks ir navml komponents. Šī lapa parāda, kur kas atrodas, un
iziet cauri visbiežāk veiktajām izmaiņām: komandai, iestatījumam, failu operācijai.

## Kur kas atrodas

| Ceļš | Kas |
|---|---|
| `navigator/__main__.py` | `main()`, komandrinda un [`Navigator`](../../reference/navigator/__main__.md#navigator), lietotne |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), saknes logrīks: konsole, darbvirsma, izvēlņu josla, komandrinda, taustiņu josla |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), divu paneļu logs, sadalīts piejaukumos pēc funkcijām |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), viens failu saraksts |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | komandas, grupētas kopā ar logrīkiem, kas tās apstrādā |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), katra `navigator.ini` sadaļa |
| `navigator/lib/` | modeļi: diski, failu operācijas, skatītājs, redaktors, konfigurācija |
| `navigator/models/` | datubāzes tabulas, katra savā modeļa dokumentā |

**Nekad neimportējiet logrīku no `navigator.__main__`.** Šis modulis jau ir ielādēts kā `__main__`, un, importējot to
pēc nosaukuma, tiek izveidota otra katras klases kopija. Importējiet katru logrīku no tā paša moduļa:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Palaišana

`main()` izdara visu, kas skar disku, šādā secībā, tad izveido lietotni un palaiž to:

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

`Navigator.__init__` neskar disku, tāpēc tests var to izveidot tieši. Tas izveido `Shell`, kas izveido izvēlņu joslu,
darbvirsmu un pirmo `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) pēc
tam atjauno saglabāto darbvirsmu, palaiž taimerus un pēdējos palaiž spraudņus, tos negaidot.

No lietotnes galvenie objekti ir viena atribūta attālumā:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneļi

Panelis rāda vienu direktoriju. Tā vieta ir [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, kas der jebkuram diskam; `Panel.path` ir tas pats kā lokāls `Path` un izraisa izņēmumu jebkurā citā diskā.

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

Sarakstu nolasa pavedienā. Kodam, kas pārvieto paneli un pēc tam lasa `items`, jāsagaida nolasīšana (testos ar
[`LISTED`](16-testing.md#gaidīšana-uz-darbu-pavedienā)).

## Komandas

Komanda ir neliela klase, `Event` apakšklase, nosaukta pēc DN `cm*` komandas, ja tāda bija. Tā nesatur kodu;
apstrādātājs ir `on_*` metode, kas nosaukta pēc tās čūskas reģistrā (snake case), tajā logrīkā, kas uz to atbild.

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

Taustiņš, izvēlnes vienums, taustiņu josla un komandu palete — visi izsūta komandu no fokusā esošā logrīka; to
izpilda tuvākais logrīks, kam ir apstrādātājs. Komanda, ko neviens neapstrādā, ir pelēkota. Mehānismu skatiet nodaļā
[Notikumi, komandas un taustiņi](05-events-commands-keys.md).

## Komandas pievienošana no sākuma līdz beigām

Piemērs pievieno failu pārvaldniekam *Panelis > Atlases izmērs* uz Alt+Z.

**1. Komanda** failā `navigator/widgets/manager/commands.py` (un tā `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Apstrādātājs.** Piejaukuma metode sāk darbu un uzreiz atgriežas; apstrādātājs nekad negaida dialogu.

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

Vienas rindas kodu var ievietot iezīmēšanas sadaļā `commands:`, kā to dara lielākā daļa `manager.nml` komandu:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kad to drīkst izpildīt.** `refusal()` atgriež iemeslu, kāpēc ne, vai `""`; izvēlnes vienums parāda iemeslu kā
savu rīka padomu.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Taustiņš un izvēlnes vienums** failā `manager.nml`: rinda sadaļā `keys:` un ieraksts izvēlnē *Panelis*.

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

Vienums parāda taustiņu, ko piesaista tabula; `key='Alt-Z'` ir tikai komandai, ko nepiesaista neviena tabula.
Komanda visai lietotnei tā vietā nonāk `Navigator.keys` un `main_menu.nml`.

**5. Pārģenerēšana un pārbaude:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Komandas rinda failā `keybindings.ini` ir tās klases nosaukums čūskas reģistrā, tāpēc, pārdēvējot klasi, tiek
pārdēvēta lietotāja taustiņu piesaiste.

## Iestatījumi

Katrs iestatījums ir [`Section`](../../reference/navigator/settings.md#section) lauks kopīgajā `SETTINGS`. Vērtība ir
reaktīva: kods, kas to nolasa efektā vai piesaistē, seko izmaiņām.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Iezīmēšanā piesaistiet to: `visible: SETTINGS.editor.show_options`.

**Jauna pievienošana** nozīmē [`Setting`](../../reference/navigator/settings.md#setting) sadaļā kopā ar kodu, kas to
nolasa. Noklusējuma vērtības tips nosaka, kā tiek parsēts faila teksts; `doc` ir komentārs failā un rīka padoms
iestatīšanas lapā.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Izvēles rūtiņai pēc tam vajag savu nosaukumu lapas grupas korteža beigās (`BEHAVIOR`, `DISPLAY`) un parakstu šīs
`CheckBoxes` `items` beigās iestatīšanas lapas `.nml` failā. Jaunu sadaļu arī pievieno `SECTIONS` un anotē klasē
`Settings`.

Mainīšana un saglabāšana, kā to dara iestatīšanas dialoga OK:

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

`save(section=...)` nolasa failu no jauna un aizstāj tikai šo sadaļu, tāpēc ar roku veiktie labojumi citur saglabājas.
No loga, kas saglabā bieži, izmantojiet `navigator.settings.save_or_say(section, app)`, kas par kļūmi ziņo vienreiz.

## Diski un `Location`

Faili var atrasties diskā, serverī, arhīvā vai atmiņā. [`Location`](../../reference/navigator/lib/drives/location.md#location)
pasaka, kur; [disks](../../reference/navigator/lib/drives/base.md#drive), ko tam atrod `drive_of()`, tur lasa un raksta.
Kods, kam jādarbojas jebkurā diskā, pieņem `Location` un nekad neizsauc tam `open()` vai `os.*`.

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

Disks paziņo, ko tas spēj; pajautājiet, pirms piedāvājat komandu:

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

## Failu operācijas veikšana

Visam, kas maina failus, ir spēkā divi noteikumi:

- **Ārpus cikla.** Darbs notiek pavedienā ar [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  kas parāda progresa logu tikai tad, ja tas ilgst ilgi. Pavediens un cikls kopīgi izmanto
  [`Job`](../../reference/navigator/lib/system/job.md#job): vienkāršus laukus un apturēšanas karogu, nekad logrīku vai
  reaktīvu stāvokli.
- **Caur `file.*` āķiem.** Pajautājiet `before` (spraudnis var atteikt) un paziņojiet `after`, citādi aizsargspraudnis
  tiek apiets. Āķi ir deklarēti failā `navigator/lib/plugins/hooks.py`.

`Manager` metode, ko palaiž apstrādātājs un kas saīsina atlasītos failus līdz nullei:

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

Operācija ar savu āķi (kopēšana, dzēšana, mkdir, pārdēvēšana...) izmanto `HOOKS.before(name, **payload)` un
`HOOKS.fire(name, **payload)` tieši, kā to dara F7:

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

Darba izpildītājs, kam jājautā no sava pavediena, izmanto `navigator.lib.plugins.hooks.asker(job, origin)`, kas nodod
jautājumu ciklam caur darbu. Ilgstošie kopēšanas un dzēšanas darbi ir pilnīgāki piemēri:
`navigator/lib/file_ops/filecopy.py` un `fileerase.py`.

## Modeļi un datubāze

Navigator tabulas ir modeļu dokumenti zem `navigator/models/`, katrs savā direktorijā, veidoti kā jebkurš komponents:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Izmantojiet tos caur klasi; datubāzi atver `main()`, un katrs tests saņem tukšu `:memory:` datubāzi.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Vaicājumi ir ātri, tomēr tā joprojām ir piekļuve diskam: no apstrādātāja veiciet to maz, bet lielapjoma darbu —
pavedienā. Nodaļa [Datubāze](12-database.md) aptver modeļus, vaicājumus un migrāciju.
