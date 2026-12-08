<!-- source: c908dedc028d -->
# Inuti Navigator

Filhanteraren är ett navkit-program vars rotwidget är en navml-komponent. Den här sidan visar var saker finns och går
igenom de ändringar som görs oftast: ett kommando, en inställning, en filåtgärd.

## Var saker finns

| Sökväg | Vad |
|---|---|
| `navigator/__main__.py` | `main()`, kommandoraden och [`Navigator`](../../reference/navigator/__main__.md#navigator), programmet |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), rotwidgeten: konsol, skrivbord, menyrad, kommandorad, tangentrad |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), fönstret med två paneler, uppdelat i mixiner efter funktion |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), en fillista |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | kommandona, grupperade med de widgetar som hanterar dem |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), varje sektion i `navigator.ini` |
| `navigator/lib/` | modellerna: enheter, filåtgärder, visare, redigerare, konfiguration |
| `navigator/models/` | databastabellerna, ett modelldokument var |

**Importera aldrig en widget från `navigator.__main__`.** Den modulen är redan inläst som `__main__`, och att importera
den med namn bygger en andra kopia av varje klass. Importera varje widget från dess egen modul:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Uppstart

`main()` gör allt som rör disken, i den här ordningen, och bygger sedan programmet och kör det:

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

`Navigator.__init__` rör inte disken, och därför kan ett test bygga en direkt. Den skapar `Shell`, som skapar
menyraden, skrivbordet och den första `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
återställer sedan ett sparat skrivbord, startar timrarna och startar insticksprogrammen sist, utan att vänta på dem.

Från programmet är huvudobjekten ett attribut bort:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneler

En panel visar en katalog. Dess plats är [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
en `Location`, som fungerar för alla enheter; `Panel.path` är samma sak som en lokal `Path` och kastar ett undantag på
alla andra enheter.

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

Listningen läses på en tråd. Kod som flyttar en panel och sedan läser `items` måste vänta på läsningen (i tester,
[`LISTED`](16-testing.md#vänta-på-arbete-på-en-tråd)).

## Kommandon

Ett kommando är en liten klass, en underklass till `Event`, uppkallad efter DN:s `cm*`-kommando där det fanns ett. Det
bär ingen kod; hanteraren är en `on_*`-metod som heter som kommandot i snake case, på den widget som besvarar det.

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

En tangent, ett menyalternativ, tangentraden och kommandopaletten sänder alla kommandot från den widget som har fokus;
den närmaste widgeten med en hanterare kör det. Ett kommando som ingen hanterar visas nedtonat. Se
[Händelser, kommandon och tangenter](05-events-commands-keys.md) för mekanismen.

## Lägga till ett kommando, från början till slut

Exemplet lägger till *Panel > Markeringens storlek* på Alt+Z i filhanteraren.

**1. Kommandot**, i `navigator/widgets/manager/commands.py` (och dess `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Hanteraren.** En mixinmetod startar arbetet och återvänder genast; en hanterare väntar aldrig på en dialogruta.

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

En enradare kan i stället ligga i markupens `commands:`-sektion, som de flesta i `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. När det får köras.** `refusal()` returnerar varför inte, eller `""`; ett menyalternativ visar orsaken som sitt
verktygstips.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tangenten och menyalternativet**, i `manager.nml`: en rad i `keys:` och ett alternativ i menyn Panel.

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

Alternativet visar den tangent som tabellen binder; `key='Alt-Z'` är bara för ett kommando som ingen tabell binder. Ett
kommando för hela programmet hör i stället hemma i `Navigator.keys` och `main_menu.nml`.

**5. Generera om och kontrollera:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Kommandots rad i `keybindings.ini` är dess klassnamn i snake case, så att byta namn på klassen byter namn på
användarens bindning.

## Inställningar

Varje inställning är ett fält i en [`Section`](../../reference/navigator/settings.md#section) på den delade
`SETTINGS`. Ett värde är reaktivt: kod som läser det i en effekt eller en bindning följer en ändring.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

I markup binder du till det: `visible: SETTINGS.editor.show_options`.

**Att lägga till en** innebär en [`Setting`](../../reference/navigator/settings.md#setting) på sektionen, med koden
som läser den. Standardvärdets typ avgör hur filens text tolkas; `doc` är kommentaren i filen och verktygstipset på
inställningssidan.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

En kryssruta behöver då sitt namn sist i sidans grupptupel (`BEHAVIOR`, `DISPLAY`) och en bildtext sist i den
`CheckBoxes`:s `items` i inställningssidans `.nml`. En ny sektion läggs också till i `SECTIONS` och annoteras på
`Settings`.

Ändra och spara, som en inställningsdialogrutas OK gör:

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

`save(section=...)` läser om filen och ersätter bara den sektionen, så att handgjorda ändringar på andra ställen
överlever. Från ett fönster som sparar ofta använder du `navigator.settings.save_or_say(section, app)`, som rapporterar
ett fel en gång.

## Enheter och `Location`

Filer kan ligga på disken, på en server, i ett arkiv eller i minnet. En [`Location`](../../reference/navigator/lib/drives/location.md#location)
säger var; den [enhet](../../reference/navigator/lib/drives/base.md#drive) som `drive_of()` hittar för den läser och
skriver där. Kod som ska fungera på alla enheter tar en `Location` och anropar aldrig `open()` eller `os.*` på den.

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

En enhet deklarerar vad den kan göra; fråga innan du erbjuder ett kommando:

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

## Utföra en filåtgärd

Två regler gäller för allt som ändrar filer:

- **Utanför loopen.** Arbetet körs på en tråd genom [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  som visar en förloppsruta bara om det tar lång tid. Tråden och loopen delar ett
  [`Job`](../../reference/navigator/lib/system/job.md#job): vanliga fält och en stoppflagga, aldrig en widget eller
  reaktivt tillstånd.
- **Genom `file.*`-krokarna.** Fråga `before` (ett insticksprogram kan vägra) och meddela `after`, annars kringgås ett
  vaktande insticksprogram. Krokarna deklareras i `navigator/lib/plugins/hooks.py`.

En `Manager`-metod som startas av en hanterare och trunkerar de markerade filerna:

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

En åtgärd med en egen krok (kopiering, borttagning, mkdir, namnbyte...) använder `HOOKS.before(name, **payload)` och
`HOOKS.fire(name, **payload)` direkt, som F7 gör:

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

En arbetare som måste fråga från sin tråd använder `navigator.lib.plugins.hooks.asker(job, origin)`, som ställer
frågan till loopen genom jobbet. Långvariga kopierings- och borttagningsjobb är de fylligare exemplen:
`navigator/lib/file_ops/filecopy.py` och `fileerase.py`.

## Modeller och databasen

Navigators tabeller är modelldokument under `navigator/models/`, en katalog var, byggda som vilken komponent som helst:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Använd dem genom klassen; databasen öppnas i `main()`, och varje test får en tom `:memory:`-databas.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Frågor är snabba men är ändå diskåtkomst: från en hanterare, håll dem få och gör massarbete på en tråd.
[Databasen](12-database.md) går igenom modeller, frågor och migrering.
