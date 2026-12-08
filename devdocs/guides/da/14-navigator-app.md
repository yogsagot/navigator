<!-- source: c908dedc028d -->
# Navigator indefra

Filhåndteringen er et navkit-program, hvis rodwidget er en navml-komponent. Denne side viser, hvor tingene ligger, og
gennemgår de ændringer, der oftest laves: en kommando, en indstilling, en filoperation.

## Hvor tingene ligger

| Sti | Hvad |
|---|---|
| `navigator/__main__.py` | `main()`, kommandolinjen og [`Navigator`](../../reference/navigator/__main__.md#navigator), selve applikationen |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), rodwidgetten: konsol, skrivebord, menulinje, kommandolinje, tastelinje |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), vinduet med de to paneler, delt op i mixins efter funktion |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), én filliste |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | kommandoerne, grupperet sammen med de widgets, der håndterer dem |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), hver sektion i `navigator.ini` |
| `navigator/lib/` | modellerne: drev, filoperationer, fremviser, editor, konfiguration |
| `navigator/models/` | databasens tabeller, ét modeldokument hver |

**Importér aldrig en widget fra `navigator.__main__`.** Det modul er allerede indlæst som `__main__`, og at importere
det ved navn bygger en ekstra kopi af hver klasse. Importér hver widget fra dens eget modul:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Opstart

`main()` gør alt, hvad der rører disken, i denne rækkefølge, og bygger derefter applikationen og kører den:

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

`Navigator.__init__` rører ikke disken, og derfor kan en test bygge en direkte. Den laver `Shell`, som laver
menulinjen, skrivebordet og den første `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
gendanner derefter et gemt skrivebord, starter timerne og starter til sidst plugins uden at vente på dem.

Fra applikationen er hovedobjekterne én attribut væk:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneler

Et panel viser én mappe. Dets placering er [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
en `Location`, som virker på ethvert drev; `Panel.path` er det samme som en lokal `Path` og rejser en undtagelse på
ethvert andet drev.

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

Listen læses i en tråd. Kode, der flytter et panel og derefter læser `items`, skal vente på læsningen (i tests
[`LISTED`](16-testing.md#ventetid-på-arbejde-i-en-tråd)).

## Kommandoer

En kommando er en lille klasse, en underklasse af `Event`, opkaldt efter DN's `cm*`-kommando, hvor der fandtes en.
Den indeholder ingen kode; handleren er en `on_*`-metode, opkaldt efter den i snake case, på den widget, der besvarer
den.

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

En tast, et menupunkt, tastelinjen og kommandopaletten udsender alle kommandoen fra den widget, der har fokus; den
nærmeste widget med en handler kører den. En kommando, som ingen håndterer, er gråtonet. Se
[Hændelser, kommandoer og taster](05-events-commands-keys.md) for mekanismen.

## Tilføjelse af en kommando fra start til slut

Eksemplet tilføjer *Panel > Markeringens størrelse* på Alt+Z til filhåndteringen.

**1. Kommandoen**, i `navigator/widgets/manager/commands.py` (og dens `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Handleren.** En mixin-metode starter arbejdet og returnerer straks; en handler venter aldrig på en dialogboks.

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

En enkelt linje kan i stedet stå i markuppens `commands:`-sektion, som de fleste af `manager.nml`'s gør:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Hvornår den må køre.** `refusal()` returnerer hvorfor ikke, eller `""`; et menupunkt viser grunden som sit tip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tasten og menupunktet**, i `manager.nml`: en linje i `keys:` og et punkt i menuen Panel.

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

Menupunktet viser den tast, tabellen binder; `key='Alt-Z'` er kun til en kommando, som ingen tabel binder. En
kommando for hele applikationen hører i stedet hjemme i `Navigator.keys` og `main_menu.nml`.

**5. Generér og kontrollér:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Kommandoens linje i `keybindings.ini` er klassens navn i snake case, så at omdøbe klassen omdøber brugerens
tastebinding.

## Indstillinger

Hver indstilling er et felt i en [`Section`](../../reference/navigator/settings.md#section) på det fælles `SETTINGS`.
En værdi er reaktiv: kode, der læser den i en effekt eller en binding, følger med, når den ændres.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

I markup binder du til den: `visible: SETTINGS.editor.show_options`.

**At tilføje en** betyder en [`Setting`](../../reference/navigator/settings.md#setting) i sektionen sammen med den
kode, der læser den. Standardværdiens type afgør, hvordan filens tekst fortolkes; `doc` er kommentaren i filen og
tippet på indstillingssiden.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Et afkrydsningsfelt skal derefter have sit navn sidst i sidens gruppe-tuple (`BEHAVIOR`, `DISPLAY`) og en tekst sidst
i den pågældende `CheckBoxes`' `items` i indstillingssidens `.nml`. En ny sektion tilføjes også til `SECTIONS` og
annoteres på `Settings`.

Ændring og gemning, som en indstillingsdialogs OK gør det:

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

`save(section=...)` læser filen igen og erstatter kun den sektion, så håndrettelser andre steder bevares. Fra et
vindue, der gemmer ofte, bruger du `navigator.settings.save_or_say(section, app)`, som rapporterer en fejl én gang.

## Drev og `Location`

Filer kan ligge på disken, på en server, i et arkiv eller i hukommelsen. En [`Location`](../../reference/navigator/lib/drives/location.md#location)
siger hvor; det [drev](../../reference/navigator/lib/drives/base.md#drive), som `drive_of()` finder til den, læser og
skriver der. Kode, der skal virke på ethvert drev, tager en `Location` og kalder aldrig `open()` eller `os.*` på den.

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

Et drev erklærer, hvad det kan; spørg, før du tilbyder en kommando:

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

## Udførelse af en filoperation

To regler gælder for alt, der ændrer filer:

- **Uden for løkken.** Arbejdet kører i en tråd gennem [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  som kun viser en statusboks, hvis det tager lang tid. Tråden og løkken deler et
  [`Job`](../../reference/navigator/lib/system/job.md#job): almindelige felter og et stopflag, aldrig en widget eller
  reaktiv tilstand.
- **Gennem `file.*`-hooks.** Spørg `before` (et plugin kan afvise) og fortæl `after`, ellers bliver et
  beskyttelsesplugin forbigået. Hooks er erklæret i `navigator/lib/plugins/hooks.py`.

En `Manager`-metode, startet af en handler, der afkorter de markerede filer:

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

En operation med sit eget hook (kopiering, sletning, mkdir, omdøbning...) bruger `HOOKS.before(name, **payload)` og
`HOOKS.fire(name, **payload)` direkte, som F7 gør:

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

En worker, der skal spørge fra sin tråd, bruger `navigator.lib.plugins.hooks.asker(job, origin)`, som stiller
spørgsmålet til løkken gennem jobbet. Langvarige kopierings- og sletningsjob er de fyldigere eksempler:
`navigator/lib/file_ops/filecopy.py` og `fileerase.py`.

## Modeller og databasen

Navigators tabeller er modeldokumenter under `navigator/models/`, én mappe hver, bygget som enhver komponent:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Brug dem gennem klassen; databasen åbnes i `main()`, og hver test får en tom `:memory:`-database.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Forespørgsler er hurtige, men stadig diskadgang: fra en handler skal du holde dem få og lave massearbejde i en tråd.
[Databasen](12-database.md) dækker modeller, forespørgsler og migrering.
