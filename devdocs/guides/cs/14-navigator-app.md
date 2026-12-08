<!-- source: c908dedc028d -->
# Uvnitř Navigatoru

Správce souborů je aplikace navkitu, jejímž kořenovým widgetem je komponenta navml. Tato stránka ukazuje, kde co
je, a prochází nejčastější změny: příkaz, nastavení, souborovou operaci.

## Kde co je

| Cesta | Co |
|---|---|
| `navigator/__main__.py` | `main()`, příkazový řádek a [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikace |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), kořenový widget: konzole, plocha, lišta nabídek, příkazový řádek, řádek kláves |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), dvoupanelové okno rozdělené do mixinů podle funkcí |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), jeden seznam souborů |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | příkazy, seskupené s widgety, které je obsluhují |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), každá sekce `navigator.ini` |
| `navigator/lib/` | modely: jednotky, souborové operace, prohlížeč, editor, konfigurace |
| `navigator/models/` | databázové tabulky, každá jako jeden modelový dokument |

**Nikdy neimportujte widget z `navigator.__main__`.** Tento modul je už načten jako `__main__` a jeho import podle
jména vytvoří druhou kopii každé třídy. Každý widget importujte z jeho vlastního modulu:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Spuštění

`main()` udělá v tomto pořadí vše, co sahá na disk, a pak sestaví aplikaci a spustí ji:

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

`Navigator.__init__` na disk nesahá, a proto ho test může sestavit přímo. Vytvoří `Shell`, který vytvoří lištu
nabídek, plochu a první `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
pak obnoví uloženou plochu, spustí časovače a jako poslední spustí zásuvné moduly, aniž by na ně čekal.

Z aplikace jsou hlavní objekty vzdáleny jeden atribut:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panely

Panel zobrazuje jeden adresář. Jeho místem je [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, která funguje na každé jednotce; `Panel.path` je totéž jako lokální `Path` a na jakékoli jiné jednotce
vyvolá výjimku.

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

Výpis se čte ve vlákně. Kód, který přesune panel a pak čte `items`, musí na čtení počkat (v testech
[`LISTED`](16-testing.md#čekání-na-práci-ve-vlákně)).

## Příkazy

Příkaz je malá třída, podtřída `Event`, pojmenovaná podle DN příkazu `cm*`, pokud takový existoval. Nenese žádný
kód; obsluhou je metoda `on_*` pojmenovaná podle něj ve snake case, na widgetu, který na něj odpovídá.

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

Klávesa, položka nabídky, řádek kláves i paleta příkazů vysílají příkaz z widgetu s fokusem; spustí ho nejbližší
widget, který má obsluhu. Příkaz, který nikdo neobsluhuje, je zašedlý. Mechanismus popisuje
[Události, příkazy a klávesy](05-events-commands-keys.md).

## Přidání příkazu od začátku do konce

Příklad přidá do správce souborů *Panel > Velikost výběru* na Alt+Z.

**1. Příkaz**, v `navigator/widgets/manager/commands.py` (a v jeho `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Obsluha.** Metoda mixinu práci spustí a hned se vrátí; obsluha na dialogové okno nikdy nečeká.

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

Jednořádkový příkaz může místo toho jít do sekce `commands:` ve značkování, jako většina příkazů v `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kdy smí běžet.** `refusal()` vrací důvod, proč ne, nebo `""`; položka nabídky zobrazí důvod jako svůj tip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Klávesa a položka nabídky**, v `manager.nml`: řádek v `keys:` a položka v nabídce Panel.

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

Položka zobrazuje klávesu, kterou přiřazuje tabulka; `key='Alt-Z'` je jen pro příkaz, který žádná tabulka
nepřiřazuje. Příkaz pro celou aplikaci patří místo toho do `Navigator.keys` a `main_menu.nml`.

**5. Přegenerování a kontrola:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Řádek příkazu v `keybindings.ini` je název jeho třídy ve snake case, takže přejmenování třídy přejmenuje i
uživatelovo přiřazení klávesy.

## Nastavení

Každé nastavení je pole [`Section`](../../reference/navigator/settings.md#section) na sdíleném `SETTINGS`. Hodnota je
reaktivní: kód, který ji čte v efektu nebo ve vazbě, sleduje její změnu.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Ve značkování se na ni navažte: `visible: SETTINGS.editor.show_options`.

**Přidání nového** znamená [`Setting`](../../reference/navigator/settings.md#setting) v sekci spolu s kódem, který ho
čte. Typ výchozí hodnoty určuje, jak se text v souboru rozparsuje; `doc` je komentář v souboru a tip na stránce
nastavení.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Zaškrtávací pole pak potřebuje svůj název na konci n-tice skupiny stránky (`BEHAVIOR`, `DISPLAY`) a popisek na konci
`items` daného `CheckBoxes` v `.nml` stránky nastavení. Nová sekce se navíc přidá do `SECTIONS` a anotuje na
`Settings`.

Změna a uložení, jak to dělá tlačítko OK dialogového okna nastavení:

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

`save(section=...)` soubor znovu načte a nahradí jen danou sekci, takže ruční úpravy jinde přežijí. Z okna, které
ukládá často, použijte `navigator.settings.save_or_say(section, app)`, které selhání ohlásí jednou.

## Jednotky a `Location`

Soubory mohou být na disku, na serveru, v archivu nebo v paměti. [`Location`](../../reference/navigator/lib/drives/location.md#location)
říká kde; [jednotka](../../reference/navigator/lib/drives/base.md#drive), kterou pro ni najde `drive_of()`, tam čte a
zapisuje. Kód, který má fungovat na každé jednotce, přijímá `Location` a nikdy na ni nevolá `open()` ani `os.*`.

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

Jednotka deklaruje, co umí; zeptejte se dřív, než příkaz nabídnete:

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

## Provedení souborové operace

Pro cokoli, co mění soubory, platí dvě pravidla:

- **Mimo smyčku.** Práce běží ve vlákně přes [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  která zobrazí okno s průběhem, jen když práce trvá dlouho. Vlákno a smyčka sdílejí
  [`Job`](../../reference/navigator/lib/system/job.md#job): prostá pole a příznak zastavení, nikdy widget ani
  reaktivní stav.
- **Přes hooky `file.*`.** Zeptejte se `before` (zásuvný modul může odmítnout) a oznamte `after`, jinak se
  ochranný zásuvný modul obejde. Hooky jsou deklarovány v `navigator/lib/plugins/hooks.py`.

Metoda Manageru spuštěná obsluhou, která zkrátí vybrané soubory na nulu:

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

Operace s vlastním hookem (kopírování, mazání, mkdir, přejmenování...) používá přímo `HOOKS.before(name, **payload)`
a `HOOKS.fire(name, **payload)`, jako to dělá F7:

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

Pracovní vlákno, které se potřebuje ze svého vlákna na něco zeptat, použije
`navigator.lib.plugins.hooks.asker(job, origin)`, které otázku předá smyčce přes job. Úplnějšími příklady jsou
dlouho běžící úlohy kopírování a mazání: `navigator/lib/file_ops/filecopy.py` a `fileerase.py`.

## Modely a databáze

Tabulky Navigatoru jsou modelové dokumenty v `navigator/models/`, každý ve vlastním adresáři, sestavené jako každá
jiná komponenta:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Používejte je přes třídu; databáze se otevírá v `main()` a každý test dostane prázdnou databázi `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Dotazy jsou rychlé, ale pořád jde o přístup na disk: z obsluhy jich dělejte málo a hromadnou práci provádějte ve
vlákně. [Databáze](12-database.md) popisuje modely, dotazy a migraci.
