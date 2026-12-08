<!-- source: c908dedc028d -->
# Navigator zvnútra

Správca súborov je aplikácia navkit, ktorej koreňovým widgetom je komponent navml. Táto stránka ukazuje, kde čo
nájdete, a prechádza zmenami, ktoré sa robia najčastejšie: príkaz, nastavenie, operácia so súbormi.

## Kde čo je

| Cesta | Čo |
|---|---|
| `navigator/__main__.py` | `main()`, príkazový riadok a [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikácia |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), koreňový widget: konzola, pracovná plocha, lišta ponúk, príkazový riadok, lišta klávesov |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), dvojpanelové okno, rozdelené do mixinov podľa funkcií |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), jeden zoznam súborov |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | príkazy, zoskupené s widgetmi, ktoré ich obsluhujú |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), každá sekcia `navigator.ini` |
| `navigator/lib/` | modely: jednotky, operácie so súbormi, prehliadač, editor, konfigurácia |
| `navigator/models/` | databázové tabuľky, každá jeden dokument modelu |

**Nikdy neimportujte widget z `navigator.__main__`.** Tento modul je už načítaný ako `__main__` a jeho import podľa
názvu vytvorí druhú kópiu každej triedy. Každý widget importujte z jeho vlastného modulu:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Spustenie

`main()` urobí všetko, čo pristupuje na disk, v tomto poradí, potom vytvorí aplikáciu a spustí ju:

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

`Navigator.__init__` na disk nesiahne, a preto ho test môže vytvoriť priamo. Vytvorí `Shell`, ten vytvorí lištu
ponúk, pracovnú plochu a prvý `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
potom obnoví uloženú pracovnú plochu, spustí časovače a ako posledné spustí zásuvné moduly, bez čakania na ne.

Z aplikácie sú hlavné objekty vzdialené jeden atribút:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panely

Panel zobrazuje jeden adresár. Jeho miesto je [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, ktorá funguje pre akúkoľvek jednotku; `Panel.path` je to isté ako lokálna `Path` a na inej jednotke
vyvolá výnimku.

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

Výpis sa číta vo vlákne. Kód, ktorý presunie panel a potom číta `items`, musí na načítanie počkať (v testoch
[`LISTED`](16-testing.md#čakanie-na-prácu-vo-vlákne)).

## Príkazy

Príkaz je malá trieda, podtrieda `Event`, pomenovaná podľa príkazu `cm*` z DN, ak taký existoval. Nenesie žiadny kód;
obsluha je metóda `on_*` pomenovaná podľa neho v snake case, na widgete, ktorý naň odpovedá.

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

Kláves, položka ponuky, lišta klávesov aj paleta príkazov vyšlú príkaz z widgetu s fokusom; spustí ho najbližší
widget s obsluhou. Príkaz, ktorý nikto neobsluhuje, je zašednutý. Mechanizmus opisuje
[Udalosti, príkazy a klávesy](05-events-commands-keys.md).

## Pridanie príkazu od začiatku do konca

Príklad pridáva do správcu súborov *Panel > Veľkosť výberu* na Alt+Z.

**1. Príkaz**, v `navigator/widgets/manager/commands.py` (a v jeho `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Obsluha.** Metóda mixinu spustí prácu a hneď sa vráti; obsluha nikdy nečaká na dialógové okno.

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

Jednoriadkový kód môže namiesto toho ísť do sekcie `commands:` v značkovaní, ako väčšina príkazov v `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kedy sa smie spustiť.** `refusal()` vráti dôvod, prečo nie, alebo `""`; položka ponuky zobrazí dôvod ako svoju
bublinovú nápovedu.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Kláves a položka ponuky**, v `manager.nml`: riadok v `keys:` a položka v ponuke Panel.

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

Položka zobrazí kláves, ktorý viaže tabuľka; `key='Alt-Z'` je len pre príkaz, ktorý žiadna tabuľka neviaže. Príkaz
pre celú aplikáciu patrí namiesto toho do `Navigator.keys` a `main_menu.nml`.

**5. Pregenerovanie a kontrola:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Riadok príkazu v `keybindings.ini` je názov jeho triedy v snake case, takže premenovanie triedy premenuje aj
používateľovu klávesovú skratku.

## Nastavenia

Každé nastavenie je pole [`Section`](../../reference/navigator/settings.md#section) v zdieľanom `SETTINGS`. Hodnota
je reaktívna: kód, ktorý ju číta v efekte alebo vo väzbe, sleduje jej zmenu.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

V značkovaní sa na ňu naviažte: `visible: SETTINGS.editor.show_options`.

**Pridanie nového** znamená [`Setting`](../../reference/navigator/settings.md#setting) v sekcii spolu s kódom, ktorý
ho číta. Typ predvolenej hodnoty určuje, ako sa parsuje text zo súboru; `doc` je komentár v súbore a bublinová nápoveda na
stránke nastavení.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Začiarkavacie políčko potom potrebuje svoj názov na konci n-tice skupiny stránky (`BEHAVIOR`, `DISPLAY`) a popis na konci
`items` príslušného `CheckBoxes` v súbore `.nml` stránky nastavení. Nová sekcia sa navyše pridá do `SECTIONS`
a anotuje v `Settings`.

Zmena a uloženie, ako to robí OK v dialógovom okne nastavení:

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

`save(section=...)` súbor znova načíta a nahradí len danú sekciu, takže ručné úpravy inde prežijú. Z okna, ktoré
ukladá často, použite `navigator.settings.save_or_say(section, app)`, ktorá zlyhanie nahlási raz.

## Jednotky a `Location`

Súbory môžu byť na disku, na serveri, v archíve alebo v pamäti. [`Location`](../../reference/navigator/lib/drives/location.md#location)
hovorí kde; [jednotka](../../reference/navigator/lib/drives/base.md#drive), ktorú preň nájde `drive_of()`, tam číta
a zapisuje. Kód, ktorý má fungovať na akejkoľvek jednotke, berie `Location` a nikdy na ňu nevolá `open()` ani `os.*`.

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

Jednotka deklaruje, čo dokáže; pred ponúknutím príkazu sa spýtajte:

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

## Vykonanie operácie so súbormi

Pre všetko, čo mení súbory, platia dve pravidlá:

- **Mimo slučky.** Práca beží vo vlákne cez [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  ktorá zobrazí okno priebehu, len ak to trvá dlho. Vlákno a slučka zdieľajú
  [`Job`](../../reference/navigator/lib/system/job.md#job): obyčajné polia a príznak zastavenia, nikdy nie widget ani
  reaktívny stav.
- **Cez hooky `file.*`.** Spýtajte sa `before` (zásuvný modul môže odmietnuť) a oznámte `after`, inak sa strážny
  zásuvný modul obíde. Hooky sú deklarované v `navigator/lib/plugins/hooks.py`.

Metóda triedy Manager spustená obsluhou, ktorá skráti vybrané súbory na nulu:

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

Operácia s vlastným hookom (kopírovanie, mazanie, mkdir, premenovanie...) používa priamo
`HOOKS.before(name, **payload)` a `HOOKS.fire(name, **payload)`, ako to robí F7:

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

Pracovník, ktorý sa musí pýtať zo svojho vlákna, použije `navigator.lib.plugins.hooks.asker(job, origin)`, ktorá
otázku odovzdá slučke cez úlohu. Úplnejšími príkladmi sú dlho bežiace úlohy kopírovania a mazania:
`navigator/lib/file_ops/filecopy.py` a `fileerase.py`.

## Modely a databáza

Tabuľky Navigatora sú dokumenty modelov v `navigator/models/`, každý vo vlastnom adresári, zostavené ako akýkoľvek
komponent:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Používajte ich cez triedu; databáza sa otvára v `main()` a každý test dostane prázdnu databázu `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Dopyty sú rýchle, no stále sú to prístupy na disk: z obsluhy ich robte málo a hromadnú prácu presuňte do vlákna.
Modely, dopyty a migráciu opisuje [Databáza](12-database.md).
