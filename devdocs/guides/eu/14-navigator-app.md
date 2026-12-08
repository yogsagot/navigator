<!-- source: c908dedc028d -->
# Navigator barrutik

Fitxategi-kudeatzailea navkit aplikazio bat da, eta haren erro-widgeta navml osagai bat da. Orri honek gauzak non dauden erakusten du, eta gehien egiten diren aldaketak urratsez urrats azaltzen ditu: komando bat, ezarpen bat, fitxategi-eragiketa bat.

## Non dagoen zer

| Bide-izena | Zer |
|---|---|
| `navigator/__main__.py` | `main()`, komando-lerroa eta [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikazioa |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), erro-widgeta: kontsola, mahaigaina, menu-barra, komando-lerroa, tekla-barra |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), bi paneleko leihoa, eginbideka mixinetan zatitua |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), fitxategi-zerrenda bat |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | komandoak, kudeatzen dituzten widgetekin batera multzokatuta |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini`-ren atal guztiak |
| `navigator/lib/` | ereduak: unitateak, fitxategi-eragiketak, ikustailea, editorea, konfigurazioa |
| `navigator/models/` | datu-baseko taulak, bakoitza bere eredu-dokumentuan |

**Ez inportatu inoiz widgetik `navigator.__main__` modulutik.** Modulu hori `__main__` gisa kargatuta dago jada, eta izenez inportatzeak klase bakoitzaren bigarren kopia bat sortzen du. Inportatu widget bakoitza bere modulutik:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Abiaraztea

`main()` funtzioak diskoa ukitzen duen guztia egiten du, ordena honetan, eta gero aplikazioa eraiki eta exekutatzen du:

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

`Navigator.__init__` metodoak ez du diskoa ukitzen, eta horregatik proba batek zuzenean eraiki dezake bat. `Shell` sortzen du, eta hark menu-barra, mahaigaina eta lehen `Manager` sortzen ditu. Gero, [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) metodoak gordetako mahaigain bat leheneratzen du, tenporizadoreak abiarazten ditu, eta azkenik osagarriak abiarazten ditu, haien zain egon gabe.

Aplikaziotik, objektu nagusiak atributu bakar baten distantziara daude:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panelak

Panel batek karpeta bat erakusten du. Haren lekua [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) da, `Location` bat, edozein unitatetan balio duena; `Panel.path` gauza bera da `Path` lokal gisa, eta salbuespena jaurtitzen du beste edozein unitatetan.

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

Zerrenda hari batean irakurtzen da. Panel bat mugitu eta gero `items` irakurtzen duen kodeak irakurketaren zain egon behar du (probetan, [`LISTED`](16-testing.md#hari-bateko-lanaren-zain-egotea)).

## Komandoak

Komando bat klase txiki bat da, `Event`-en azpiklase bat, DNren `cm*` komandoaren izena daramana, halakorik izan zenean. Ez du koderik; kudeatzailea haren izena snake case-n daraman `on_*` metodo bat da, komandoari erantzuten dion widgetean.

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

Tekla batek, menu-sarrera batek, tekla-barrak eta komando-paletak fokua duen widgetetik igortzen dute komandoa; kudeatzailea duen widget hurbilenak exekutatzen du. Inork kudeatzen ez duen komando bat grisez agertzen da. Mekanismoa ikusteko, ikus [Gertaerak, komandoak eta teklak](05-events-commands-keys.md).

## Komando bat gehitzea, hasieratik amaierara

Adibideak *Panela > Hautapenaren tamaina* gehitzen dio fitxategi-kudeatzaileari, Alt+Z teklan.

**1. Komandoa**, `navigator/widgets/manager/commands.py` fitxategian (eta haren `__all__` zerrendan):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Kudeatzailea.** Mixin-metodo batek lana abiarazten du eta berehala itzultzen da; kudeatzaile batek ez du inoiz elkarrizketa-koadro baten zain itxaroten (`await`).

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

Lerro bakarreko bat markaketaren `commands:` atalean jar daiteke horren ordez, `manager.nml`-ren gehienak bezala: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Noiz exekuta daitekeen.** `refusal()` metodoak zergatik ez itzultzen du, edo `""`; menu-sarrera batek arrazoia aholku gisa erakusten du.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tekla eta menu-sarrera**, `manager.nml` fitxategian: lerro bat `keys:` atalean eta sarrera bat *Panela* menuan.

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

Sarrerak taulak lotzen duen tekla erakusten du; `key='Alt-Z'` inongo taulak lotzen ez duen komando baterako bakarrik da. Aplikazio osoko komando bat `Navigator.keys` eta `main_menu.nml` fitxategietan jartzen da horren ordez.

**5. Birsortu eta egiaztatu:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Komandoaren lerroa `keybindings.ini` fitxategian haren klase-izena da snake case-n, beraz klasearen izena aldatzeak erabiltzailearen laster-teklaren izena aldatzen du.

## Ezarpenak

Ezarpen bakoitza partekatutako `SETTINGS` objektuko [`Section`](../../reference/navigator/settings.md#section) baten eremu bat da. Balioa erreaktiboa da: efektu batean edo lotura batean irakurtzen duen kodeak aldaketa bati jarraitzen dio.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Markaketan, lotu hari: `visible: SETTINGS.editor.show_options`.

**Bat gehitzeak** atalean [`Setting`](../../reference/navigator/settings.md#setting) bat esan nahi du, hura irakurtzen duen kodearekin batera. Balio lehenetsiaren motak erabakitzen du fitxategiko testua nola analizatzen den; `doc` fitxategiko iruzkina eta konfigurazio-orriko aholkua da.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Kontrol-lauki batek, gainera, bere izena behar du orriaren talde-tuplaren amaieran (`BEHAVIOR`, `DISPLAY`) eta epigrafe bat `CheckBoxes` horren `items` zerrendaren amaieran, konfigurazio-orriaren `.nml` fitxategian. Atal berri bat `SECTIONS` zerrendara ere gehitzen da eta `Settings` klasean anotatzen da.

Aldatzea eta gordetzea, konfigurazio-elkarrizketa baten OK botoiak egiten duen bezala:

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

`save(section=...)` metodoak fitxategia berriro irakurtzen du eta atal hori bakarrik ordezten du, beraz beste lekuetako eskuzko edizioek bizirik irauten dute. Maiz gordetzen duen leiho batetik, erabili `navigator.settings.save_or_say(section, app)`, huts egitea behin bakarrik jakinarazten duena.

## Unitateak eta `Location`

Fitxategiak diskoan, zerbitzari batean, artxibo batean edo memorian egon daitezke. [`Location`](../../reference/navigator/lib/drives/location.md#location) batek non dagoen dio; `drive_of()` funtzioak harentzat aurkitzen duen [unitateak](../../reference/navigator/lib/drives/base.md#drive) han irakurri eta idazten du. Edozein unitatetan ibiltzeko den kodeak `Location` bat hartzen du, eta ez du inoiz `open()` edo `os.*` deitzen haren gainean.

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

Unitate batek zer egin dezakeen adierazten du; galdetu komando bat eskaini aurretik:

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

## Fitxategi-eragiketa bat egitea

Bi arau betetzen dira fitxategiak aldatzen dituen edozertarako:

- **Begiztatik kanpo.** Lana hari batean exekutatzen da [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) bidez, eta horrek aurrerapen-koadro bat erakusten du luze jotzen badu bakarrik. Hariak eta begiztak [`Job`](../../reference/navigator/lib/system/job.md#job) bat partekatzen dute: eremu arruntak eta gelditzeko bandera bat, inoiz ez widget bat edo egoera erreaktiboa.
- **`file.*` amuetatik pasatuta.** Galdetu `before` (osagarri batek uko egin dezake) eta jakinarazi `after`, bestela babes-osagarri bat saihestu egiten da. Amuak `navigator/lib/plugins/hooks.py` fitxategian daude deklaratuta.

Kudeatzaile batek abiarazitako `Manager` metodo bat, hautatutako fitxategiak hutsean uzten dituena (truncate):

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

Bere amua duen eragiketa batek (kopiatu, ezabatu, karpeta sortu, izena aldatu...) `HOOKS.before(name, **payload)` eta `HOOKS.fire(name, **payload)` zuzenean erabiltzen ditu, F7-k egiten duen bezala:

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

Bere haritik galdetu behar duen langile batek `navigator.lib.plugins.hooks.asker(job, origin)` erabiltzen du, galdera begiztari lanaren bidez helarazten diona. Iraupen luzeko kopiatze- eta ezabatze-lanak dira adibide osatuagoak: `navigator/lib/file_ops/filecopy.py` eta `fileerase.py`.

## Ereduak eta datu-basea

Navigatorren taulak `navigator/models/` azpiko eredu-dokumentuak dira, bakoitza bere karpetan, edozein osagai bezala eraikiak:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Erabili klasearen bidez; datu-basea `main()` funtzioan irekitzen da, eta proba bakoitzak `:memory:` datu-base huts bat jasotzen du.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Kontsultak azkarrak dira, baina diskoa atzitzen dute hala ere: kudeatzaile batetik, gutxi egin, eta lan handiak hari batean egin. [Datu-basea](12-database.md) orriak ereduak, kontsultak eta migrazioa azaltzen ditu.
