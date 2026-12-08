<!-- source: c908dedc028d -->
# Navigator van binnen

De bestandsbeheerder is een navkit-applicatie waarvan de rootwidget een navml-component is. Deze pagina laat zien waar
alles staat en loopt de wijzigingen door die het vaakst worden gemaakt: een opdracht, een instelling, een
bestandsbewerking.

## Waar alles staat

| Pad | Wat |
|---|---|
| `navigator/__main__.py` | `main()`, de opdrachtregel en [`Navigator`](../../reference/navigator/__main__.md#navigator), de applicatie |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), de rootwidget: console, bureaublad, menubalk, opdrachtregel, toetsenbalk |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), het venster met twee panelen, per functie opgesplitst in mixins |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), één bestandslijst |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | de opdrachten, gegroepeerd bij de widgets die ze afhandelen |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), elke sectie van `navigator.ini` |
| `navigator/lib/` | de modellen: stations, bestandsbewerkingen, viewer, editor, configuratie |
| `navigator/models/` | de databasetabellen, elk een modeldocument |

**Importeer nooit een widget uit `navigator.__main__`.** Die module is al geladen als `__main__`, en hem bij naam
importeren maakt een tweede kopie van elke klasse. Importeer elke widget uit zijn eigen module:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Opstarten

`main()` doet alles wat de schijf raakt, in deze volgorde, en bouwt en start daarna de applicatie:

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

`Navigator.__init__` raakt de schijf niet, en daarom kan een test er direct een bouwen. Het maakt de `Shell`, die de
menubalk, het bureaublad en de eerste `Manager` maakt. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
herstelt daarna een opgeslagen bureaublad, start de timers en start als laatste de plugins, zonder erop te wachten.

Vanuit de applicatie liggen de belangrijkste objecten één attribuut verder:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panelen

Een paneel toont één map. Zijn plaats is [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
een `Location`, die voor elk station werkt; `Panel.path` is hetzelfde als lokaal `Path` en werpt op elk ander station
een exceptie op.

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

De lijst wordt op een thread gelezen. Code die een paneel verplaatst en daarna `items` leest, moet op het lezen
wachten (in tests met [`LISTED`](16-testing.md#wachten-op-werk-op-een-thread)).

## Opdrachten

Een opdracht is een kleine klasse, een subklasse van `Event`, genoemd naar de `cm*`-opdracht van DN als die er was.
Hij bevat geen code; de handler is een `on_*`-methode met zijn naam in snake case, op de widget die erop antwoordt.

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

Een toets, een menu-item, de toetsenbalk en het opdrachtenpalet sturen de opdracht allemaal uit vanaf de widget met
de focus; de dichtstbijzijnde widget met een handler voert hem uit. Een opdracht die niemand afhandelt, wordt grijs
weergegeven. Zie [Events, opdrachten en toetsen](05-events-commands-keys.md) voor het mechanisme.

## Een opdracht toevoegen, van begin tot eind

Het voorbeeld voegt *Paneel > Selectiegrootte* op Alt+Z toe aan de bestandsbeheerder.

**1. De opdracht**, in `navigator/widgets/manager/commands.py` (en zijn `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. De handler.** Een mixinmethode start het werk en keert meteen terug; een handler wacht nooit op een
dialoogvenster.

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

Een one-liner kan in plaats daarvan in de sectie `commands:` van de opmaak, zoals de meeste van `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Wanneer hij mag draaien.** `refusal()` geeft de reden waarom niet, of `""`; een menu-item toont de reden als
tooltip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. De toets en het menu-item**, in `manager.nml`: een regel in `keys:` en een item in het menu Paneel.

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

Het item toont de toets die de tabel bindt; `key='Alt-Z'` is alleen voor een opdracht die geen tabel bindt. Een
opdracht voor de hele applicatie hoort in plaats daarvan in `Navigator.keys` en `main_menu.nml`.

**5. Opnieuw genereren en controleren:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

De regel van de opdracht in `keybindings.ini` is de klassenaam in snake case, dus de klasse hernoemen hernoemt de
binding van de gebruiker.

## Instellingen

Elke instelling is een veld van een [`Section`](../../reference/navigator/settings.md#section) op de gedeelde
`SETTINGS`. Een waarde is reactief: code die haar in een effect of een binding leest, volgt een wijziging.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Bind er in opmaak aan: `visible: SETTINGS.editor.show_options`.

**Er een toevoegen** betekent een [`Setting`](../../reference/navigator/settings.md#setting) op de sectie, met de code
die hem leest. Het type van de standaardwaarde bepaalt hoe de tekst van het bestand wordt geparset; `doc` is het
commentaar in het bestand en de tooltip op de instellingenpagina.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Een selectievakje heeft dan zijn naam nodig aan het eind van de groepstuple van de pagina (`BEHAVIOR`, `DISPLAY`) en
een opschrift aan het eind van de `items` van die `CheckBoxes` in de `.nml` van de instellingenpagina. Een nieuwe
sectie wordt ook aan `SECTIONS` toegevoegd en geannoteerd op `Settings`.

Wijzigen en opslaan, zoals OK van een instellingenvenster doet:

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

`save(section=...)` leest het bestand opnieuw en vervangt alleen die sectie, zodat handmatige wijzigingen elders
blijven staan. Gebruik vanuit een venster dat vaak opslaat `navigator.settings.save_or_say(section, app)`, dat een
mislukking één keer meldt.

## Stations en `Location`

Bestanden kunnen op de schijf staan, op een server, in een archief of in het geheugen. Een [`Location`](../../reference/navigator/lib/drives/location.md#location)
zegt waar; het [station](../../reference/navigator/lib/drives/base.md#drive) dat `drive_of()` ervoor vindt, leest en
schrijft daar. Code die op elk station moet werken, neemt een `Location` en roept er nooit `open()` of `os.*` op aan.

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

Een station verklaart wat het kan; vraag het na voordat u een opdracht aanbiedt:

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

## Een bestandsbewerking uitvoeren

Twee regels gelden voor alles wat bestanden wijzigt:

- **Buiten de loop.** Het werk draait op een thread via [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  dat alleen een voortgangsvenster toont als het lang duurt. De thread en de loop delen een
  [`Job`](../../reference/navigator/lib/system/job.md#job): gewone velden en een stopvlag, nooit een widget of reactieve
  toestand.
- **Via de `file.*`-hooks.** Vraag `before` (een plugin mag weigeren) en meld `after`, anders wordt een
  bewakingsplugin omzeild. De hooks worden gedeclareerd in `navigator/lib/plugins/hooks.py`.

Een Manager-methode, gestart door een handler, die de geselecteerde bestanden afkapt:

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

Een bewerking met een eigen hook (kopiëren, verwijderen, map maken, hernoemen...) gebruikt
`HOOKS.before(name, **payload)` en `HOOKS.fire(name, **payload)` rechtstreeks, zoals F7 doet:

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

Een worker die vanuit zijn thread iets moet vragen, gebruikt `navigator.lib.plugins.hooks.asker(job, origin)`, dat de
vraag via de job aan de loop voorlegt. Langlopende kopieer- en verwijderjobs zijn de uitgebreidere voorbeelden:
`navigator/lib/file_ops/filecopy.py` en `fileerase.py`.

## Modellen en de database

De tabellen van Navigator zijn modeldocumenten onder `navigator/models/`, elk in een eigen map, gebouwd zoals elke
component:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Gebruik ze via de klasse; de database wordt geopend in `main()`, en elke test krijgt een lege `:memory:`-database.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Query's zijn snel, maar blijven schijftoegang: houd ze vanuit een handler beperkt en doe massawerk op een thread.
[De database](12-database.md) behandelt modellen, query's en migratie.
