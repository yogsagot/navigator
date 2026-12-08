<!-- source: c908dedc028d -->
# Inne i Navigator

Filbehandleren er et navkit-program der rotwidgeten er en navml-komponent. Denne siden viser hvor ting ligger, og går
gjennom endringene som oftest gjøres: en kommando, en innstilling, en filoperasjon.

## Hvor ting ligger

| Sti | Hva |
|---|---|
| `navigator/__main__.py` | `main()`, kommandolinjen og [`Navigator`](../../reference/navigator/__main__.md#navigator), applikasjonen |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), rotwidgeten: konsoll, skrivebord, menylinje, kommandolinje, tastelinje |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), vinduet med to paneler, delt i mixiner etter funksjon |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), én filliste |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | kommandoene, gruppert sammen med widgetene som behandler dem |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), hver seksjon i `navigator.ini` |
| `navigator/lib/` | modellene: stasjoner, filoperasjoner, visning, redigerer, konfigurasjon |
| `navigator/models/` | databasetabellene, ett modelldokument hver |

**Importer aldri en widget fra `navigator.__main__`.** Den modulen er allerede lastet som `__main__`, og å importere
den ved navn bygger en ny kopi av hver klasse. Importer hver widget fra sin egen modul:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Oppstart

`main()` gjør alt som berører disken, i denne rekkefølgen, og bygger deretter applikasjonen og kjører den:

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

`Navigator.__init__` berører ikke disken, og derfor kan en test bygge en direkte. Den lager `Shell`, som lager
menylinjen, skrivebordet og den første `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
gjenoppretter deretter et lagret skrivebord, starter tidtakerne og starter utvidelsene til sist, uten å vente på dem.

Fra applikasjonen er hovedobjektene ett attributt unna:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneler

Et panel viser én mappe. Stedet er [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
en `Location`, som fungerer for enhver stasjon; `Panel.path` er det samme som en lokal `Path` og kaster et unntak på
enhver annen stasjon.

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

Listingen leses på en tråd. Kode som flytter et panel og deretter leser `items`, må vente på lesingen (i tester
[`LISTED`](16-testing.md#vente-på-arbeid-på-en-tråd)).

## Kommandoer

En kommando er en liten klasse, en underklasse av `Event`, oppkalt etter DNs `cm*`-kommando der det fantes en. Den
inneholder ingen kode; behandleren er en `on_*`-metode oppkalt etter den i snake case, på widgeten som svarer på den.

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

En tast, et menyvalg, tastelinjen og kommandopaletten sender alle kommandoen fra widgeten som har fokus; den nærmeste
widgeten med en behandler kjører den. En kommando som ingen behandler, blir grå. Se
[Hendelser, kommandoer og taster](05-events-commands-keys.md) for mekanismen.

## Legge til en kommando, fra start til slutt

Eksemplet legger til *Panel > Merkingens størrelse* på Alt+Z i filbehandleren.

**1. Kommandoen**, i `navigator/widgets/manager/commands.py` (og dens `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Behandleren.** En mixin-metode starter arbeidet og returnerer med en gang; en behandler venter aldri på en
dialogboks.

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

En enlinjer kan i stedet stå i markeringens `commands:`-seksjon, slik de fleste i `manager.nml` gjør:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Når den kan kjøres.** `refusal()` returnerer hvorfor ikke, eller `""`; et menyvalg viser grunnen som verktøytips.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tasten og menyvalget**, i `manager.nml`: en linje i `keys:` og et valg i Panel-menyen.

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

Valget viser tasten som tabellen binder; `key='Alt-Z'` er bare for en kommando som ingen tabell binder. En kommando
for hele applikasjonen hører i stedet hjemme i `Navigator.keys` og `main_menu.nml`.

**5. Generer på nytt og kontroller:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Kommandoens linje i `keybindings.ini` er klassenavnet i snake case, så å gi klassen nytt navn gir også brukerens
binding nytt navn.

## Innstillinger

Hver innstilling er et felt i en [`Section`](../../reference/navigator/settings.md#section) på den felles `SETTINGS`.
En verdi er reaktiv: kode som leser den i en effekt eller en binding, følger en endring.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

I markering binder du til den: `visible: SETTINGS.editor.show_options`.

**Å legge til en** betyr en [`Setting`](../../reference/navigator/settings.md#setting) på seksjonen, med koden som
leser den. Standardverdiens type avgjør hvordan teksten i filen tolkes; `doc` er kommentaren i filen og verktøytipset
på oppsettsiden.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

En avmerkingsboks trenger da navnet sitt sist i sidens gruppetuppel (`BEHAVIOR`, `DISPLAY`) og en tekst sist i den
`CheckBoxes`-ens `items` i oppsettsidens `.nml`. En ny seksjon legges også til i `SECTIONS` og annoteres på
`Settings`.

Endre og lagre, slik OK i en oppsettsdialogboks gjør:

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

`save(section=...)` leser filen på nytt og erstatter bare den seksjonen, så endringer gjort for hånd andre steder
overlever. Fra et vindu som lagrer ofte, bruk `navigator.settings.save_or_say(section, app)`, som rapporterer en feil
én gang.

## Stasjoner og `Location`

Filer kan ligge på disken, på en server, i et arkiv eller i minnet. En [`Location`](../../reference/navigator/lib/drives/location.md#location)
sier hvor; [stasjonen](../../reference/navigator/lib/drives/base.md#drive) som `drive_of()` finner for den, leser og
skriver der. Kode som skal fungere på enhver stasjon, tar en `Location` og kaller aldri `open()` eller `os.*` på den.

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

En stasjon oppgir hva den kan gjøre; spør før du tilbyr en kommando:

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

## Utføre en filoperasjon

To regler gjelder for alt som endrer filer:

- **Utenfor løkken.** Arbeidet kjører på en tråd gjennom [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  som viser en fremdriftsboks bare hvis det tar lang tid. Tråden og løkken deler en
  [`Job`](../../reference/navigator/lib/system/job.md#job): enkle felt og et stoppflagg, aldri en widget eller reaktiv
  tilstand.
- **Gjennom `file.*`-krokene.** Spør `before` (en utvidelse kan nekte) og fortell `after`, ellers blir en
  vaktutvidelse omgått. Krokene er deklarert i `navigator/lib/plugins/hooks.py`.

En `Manager`-metode startet av en behandler, som avkorter de valgte filene:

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

En operasjon med en egen krok (kopiering, sletting, mkdir, omdøping...) bruker `HOOKS.before(name, **payload)` og
`HOOKS.fire(name, **payload)` direkte, slik F7 gjør:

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

En arbeider som må spørre fra tråden sin, bruker `navigator.lib.plugins.hooks.asker(job, origin)`, som stiller
spørsmålet til løkken gjennom jobben. Langvarige kopierings- og slettejobber er de fyldigere eksemplene:
`navigator/lib/file_ops/filecopy.py` og `fileerase.py`.

## Modeller og databasen

Navigators tabeller er modelldokumenter under `navigator/models/`, én mappe hver, bygd som enhver komponent:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Bruk dem gjennom klassen; databasen åpnes i `main()`, og hver test får en tom `:memory:`-database.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Spørringer er raske, men er likevel disktilgang: fra en behandler bør de være få, og massearbeid gjøres på en tråd.
[Databasen](12-database.md) dekker modeller, spørringer og migrering.
