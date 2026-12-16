<!-- source: c908dedc028d -->
# Navigator vydā

Failu puorvaldnīks ir navkit lītuotne, kuruos saknis lūgreiks (widget) ir navml komponents. Itei lopa ruoda, kur kas
atsarūn, i īt cauri vysbīžuok taisamuos izmaiņuos: komandai, īstatejumam, failu operacejai.

## Kur kas atsarūn

| Ceļš | Kas |
|---|---|
| `navigator/__main__.py` | `main()`, komandrinda i [`Navigator`](../../reference/navigator/__main__.md#navigator), lītuotne |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), saknis lūgreiks: konsule, dorbavērsma, izvieļnis josla, komandrinda, taustenu josla |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), divu paneļu lūgs, sadaleits pīmaisejumūs (mixin) piec funkcejom |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), vīns failu saroksts |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | komandys, grupātys kūpā ar lūgreikim, kas juos apstruodoj |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), kotra `navigator.ini` sadaļa |
| `navigator/lib/` | modeli: diski, failu operacejis, skotuojs, redaktors, konfiguraceja |
| `navigator/models/` | datubazis tabulys, kotra sovā modeļa dokumentā |

**Nikod naimportej lūgreiku nu `navigator.__main__`.** Itys moduls jau ir īluodāts kai `__main__`, i, importejūt jū
piec nūsaukuma, teik izveidota ūtra kotrys klasis kopeja. Importej kotru lūgreiku nu juo poša moduļa:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Palaišona

`main()` izdora vysu, kas aizskar disku, itaidā kuortā, tod izveidoj lītuotni i palaiž jū:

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

`Navigator.__init__` naaizskar diska, tuopec tests var jū izveiduot tīši. Tys izveidoj `Shell`, kas izveidoj
izvieļnis joslu, dorbavērsmu i pyrmū `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
piec tam atjaunoj saglobuotū dorbavērsmu, palaiž taimerus i pādejūs palaiž spraudņus, jūs nagaidūt.

Nu lītuotnis golvonī objekti ir vīna atributa attuolumā:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneli

Paneļs ruoda vīnu direktoreju. Juo vīta ir [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, kas der jebkuram diskam; `Panel.path` ir tys pats kai lokals `Path` i izraisa izjāmumu jebkurā cytā
diskā.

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

Sarokstu nūlosa pavadīnī. Kodam, kas puorvīto paneli i piec tam lasa `items`, juosagaida nūlasiešona (testūs ar
[`LISTED`](16-testing.md#gaidiešona-iz-dorbu-pavadīnī)).

## Komandys

Komanda ir nalela klase, `Event` apakšklase, nūsaukta piec DN `cm*` komandys, ka taida beja. Jei nasatur koda;
apstruoduotuojs ir `on_*` metode, nūsaukta piec juos snake case pīrokstā, tymā lūgreikā, kas iz jū atbiļd.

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

Tausteņs, izvieļnis īraksts, taustenu josla i komandu palete -- vysi izsyuta komandu nu lūgreika, kurs ir fokusā;
jū izpylda tyvuokais lūgreiks, kuram ir apstruoduotuojs. Komanda, kuru nivīns naapstruodoj, ir palākuota. Mehanismu
verīs nūdaļā [Nūtykumi, komandys i tausteni](05-events-commands-keys.md).

## Komandys pīlikšona nu suokuma leidz golam

Pīmārs pīlīk failu puorvaldnīkam *Paneļs > Atlasis lelums* iz Alt+Z.

**1. Komanda** failā `navigator/widgets/manager/commands.py` (i juo `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Apstruoduotuojs.** Pīmaisejuma metode suoc dorbu i tyuleņ atsagrīž; apstruoduotuojs nikod nagaida dialoga.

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

Vīnys rindys kodu var īlikt īzeimēšonys sadaļā `commands:`, kai tū dora leluokuo daļa `manager.nml` komandu:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kod jū dreikst izpyldeit.** `refusal()` atdūd īmeslu, kuopec nā, voi `""`; izvieļnis īraksts ruoda īmeslu kai
sovu padūmu.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tausteņs i izvieļnis īraksts** failā `manager.nml`: rinda sadaļā `keys:` i īraksts izvieļnē *Paneļs*.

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

Īraksts ruoda tausteni, kuru pīsaista tabula; `key='Alt-Z'` ir viņ komandai, kuru napīsaista nivīna tabula.
Komanda vysai lītuotnei tuo vītā īt iz `Navigator.keys` i `main_menu.nml`.

**5. Puorģenerēšona i puorbaude:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Komandys rinda failā `keybindings.ini` ir juos klasis nūsaukums snake case pīrokstā, tuopec, puorsaucūt klasi, teik
puorsaukta lītuotuoja taustenu pīsaiste.

## Īstatejumi

Kotrs īstatejums ir [`Section`](../../reference/navigator/settings.md#section) lauks kūpejā `SETTINGS`. Vierteiba ir
reaktiva: kods, kas jū nūlosa efektā voi pīsaistē, sekoj izmaiņom.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Īzeimēšonā pīsaisti jū: `visible: SETTINGS.editor.show_options`.

**Jauna pīlikšona** nūzeimoj [`Setting`](../../reference/navigator/settings.md#setting) sadaļā kūpā ar kodu, kas jū
nūlosa. Nūklusiejuma vierteibys tips nūsoka, kai teik parsēts faila teksts; `doc` ir komentars failā i padūms
īstatejumu lopā.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Atzeimes laukam piec tam vajag sovu nūsaukumu lopys grupys korteža golā (`BEHAVIOR`, `DISPLAY`) i parakstu itūs
`CheckBoxes` `items` golā īstatejumu lopys `.nml` failā. Jaunu sadaļu ari pīlīk `SECTIONS` i anotej klasē
`Settings`.

Maiņa i saglobuošona, kai tū dora īstatejumu dialoga OK:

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

`save(section=...)` nūlosa failu nu jauna i aizstoj viņ itū sadaļu, tuopec ar rūku taiseitī lobuojumi cytur
saglobuojās. Nu lūga, kas saglobuoj bīži, lītoj `navigator.settings.save_or_say(section, app)`, kas par klaidu ziņoj
vīnreiz.

## Diski i `Location`

Faili var byut diskā, serverī, arhivā voi atmiņā. [`Location`](../../reference/navigator/lib/drives/location.md#location)
pasoka, kur; [disks](../../reference/navigator/lib/drives/base.md#drive), kuru jam atrūn `drive_of()`, tī lasa i
roksta. Kods, kuram juostruodoj jebkurā diskā, pījem `Location` i nikod nasauc jam `open()` voi `os.*`.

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

Disks pasoka, kū jis spiej; pavaicoj, pyrma pīduovoj komandu:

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

## Failu operacejis izpylde

Vysam, kas maina failus, ir spākā divi nūteikumi:

- **Uorpus cikla.** Dorbs nūteik pavadīnī ar [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  kas ruoda progresa lūgu viņ tod, ka tys īt ilgi. Pavadīns i cikls kūpeigi lītoj
  [`Job`](../../reference/navigator/lib/system/job.md#job): vīnkuoršus laukus i apturiešonys karūgu, nikod lūgreiku
  voi reaktivu stuovūkli.
- **Cauri `file.*` uoķim.** Pavaicoj `before` (spraudņs var atsaceit) i pasoki `after`, cytaiž apsardzis spraudņs
  teik apīts. Uoķi ir deklarāti failā `navigator/lib/plugins/hooks.py`.

`Manager` metode, kuru palaiž apstruoduotuojs i kas saeisynoj atlaseitūs failus leidz nullei:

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

Operaceja ar sovu uoķi (kopiešona, dziešona, mkdir, puorsaukšona...) lītoj `HOOKS.before(name, **payload)` i
`HOOKS.fire(name, **payload)` tīši, kai tū dora F7:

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

Dorba izpyldeituojs, kuram juovaicoj nu sova pavadīna, lītoj `navigator.lib.plugins.hooks.asker(job, origin)`, kas
nūdūd vaicuojumu ciklam cauri dorbam. Ilgstūšī kopiešonys i dziešonys dorbi ir pylneiguoki pīmāri:
`navigator/lib/file_ops/filecopy.py` i `fileerase.py`.

## Modeli i datubaze

Navigator tabulys ir modeļu dokumenti zam `navigator/models/`, kotrs sovā direktorejā, taiseiti kai jebkurs
komponents:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Lītoj jūs cauri klasei; datubazi attaisa `main()`, i kotrs tests daboj tukšu `:memory:` datubazi.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Vaicuojumi ir ātri, tok tei vys tik ir pīkļuve diskam: nu apstruoduotuoja taisi jūs moz, a lelu dorbu -- pavadīnī.
Nūdaļa [Datubaze](12-database.md) apskota modeļus, vaicuojumus i migraceju.
